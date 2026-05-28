"""
Data Extractor - Intelligent data extraction from parsed HTML
"""

import re
import json
from typing import Dict, List, Any, Optional, Callable, Union
from html.parser import HTMLParser


class DataExtractor:
    """
    Intelligent data extraction from parsed web page content.
    Supports pattern-based and AI-assisted extraction.
    """
    
    def __init__(self):
        self.extraction_patterns = {
            'email': r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b',
            'phone': r'\b(?:\+?1[-.\s]?)?\(?[0-9]{3}\)?[-.\s]?[0-9]{3}[-.\s]?[0-9]{4}\b',
            'url': r'https?://(?:[-\w.])+(?:[:\d]+)?(?:/(?:[\w/_.])*(?:\?(?:[\w&=%.])*)?(?:#(?:[\w.])*)?)?',
            'price': r'\$[\d,]+(?:\.\d{2})?',
            'date': r'\b(?:\d{1,2}[-/]\d{1,2}[-/]\d{2,4}|\d{4}[-/]\d{1,2}[-/]\d{1,2})\b',
        }
    
    def extract_tables(self, parsed_data: Dict[str, Any]) -> List[Dict[str, Any]]:
        """
        Extract and clean table data from parsed HTML.
        
        Args:
            parsed_data: Output from HTMLStructureParser
            
        Returns:
            List of cleaned table dictionaries
        """
        tables = []
        for table in parsed_data.get('tables', []):
            cleaned_table = self._clean_table(table)
            if cleaned_table['rows']:
                tables.append(cleaned_table)
        return tables
    
    def _clean_table(self, table: Dict[str, Any]) -> Dict[str, Any]:
        """Clean and normalize table data"""
        headers = table.get('headers', [])
        rows = table.get('rows', [])
        
        # If no headers but rows exist, use first row as headers
        if not headers and rows:
            headers = rows[0]
            rows = rows[1:]
        
        # Clean cell data
        cleaned_rows = []
        for row in rows:
            cleaned_row = [self._clean_text(cell) for cell in row]
            if any(cleaned_row):  # Only add non-empty rows
                cleaned_rows.append(cleaned_row)
        
        return {
            'caption': table.get('caption', ''),
            'headers': [self._clean_text(h) for h in headers],
            'rows': cleaned_rows,
            'row_count': len(cleaned_rows),
            'col_count': len(headers) if headers else (len(cleaned_rows[0]) if cleaned_rows else 0)
        }
    
    def extract_lists(self, parsed_data: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Extract list data from parsed HTML"""
        return parsed_data.get('lists', [])
    
    def extract_headings(self, parsed_data: Dict[str, Any], 
                        max_level: Optional[int] = None) -> List[Dict[str, Any]]:
        """
        Extract headings with optional level filtering.
        
        Args:
            parsed_data: Output from HTMLStructureParser
            max_level: Maximum heading level to include (1-6)
            
        Returns:
            List of heading dictionaries
        """
        headings = parsed_data.get('headings', [])
        if max_level:
            headings = [h for h in headings if h['level'] <= max_level]
        return headings
    
    def extract_links(self, parsed_data: Dict[str, Any],
                     filter_external: bool = False,
                     base_url: str = '') -> List[Dict[str, Any]]:
        """
        Extract and filter links.
        
        Args:
            parsed_data: Output from HTMLStructureParser
            filter_external: If True, only return internal links
            base_url: Base URL for determining internal/external
            
        Returns:
            List of link dictionaries
        """
        links = parsed_data.get('links', [])
        
        if filter_external and base_url:
            from urllib.parse import urlparse
            base_domain = urlparse(base_url).netloc
            links = [
                link for link in links
                if not link['href'].startswith('http') or 
                urlparse(link['href']).netloc == base_domain
            ]
        
        # Remove duplicates while preserving order
        seen = set()
        unique_links = []
        for link in links:
            if link['href'] not in seen:
                seen.add(link['href'])
                unique_links.append(link)
        
        return unique_links
    
    def extract_images(self, parsed_data: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Extract image information"""
        return parsed_data.get('images', [])
    
    def extract_by_pattern(self, text: str, pattern_name: str) -> List[str]:
        """
        Extract data using predefined patterns.
        
        Args:
            text: Text to search in
            pattern_name: Name of predefined pattern or custom regex
            
        Returns:
            List of matches
        """
        pattern = self.extraction_patterns.get(pattern_name, pattern_name)
        matches = re.findall(pattern, text)
        return list(set(matches))  # Remove duplicates
    
    def extract_all_patterns(self, parsed_data: Dict[str, Any]) -> Dict[str, List[str]]:
        """Extract all pattern matches from page content"""
        # Combine all text content
        all_text = ' '.join([
            parsed_data.get('title', ''),
            ' '.join(block['text'] for block in parsed_data.get('text_blocks', [])),
            ' '.join(h['text'] for h in parsed_data.get('headings', [])),
            ' '.join(link['text'] for link in parsed_data.get('links', []))
        ])
        
        results = {}
        for pattern_name in self.extraction_patterns.keys():
            matches = self.extract_by_pattern(all_text, pattern_name)
            if matches:
                results[pattern_name] = matches
        
        return results
    
    def extract_structured(self, parsed_data: Dict[str, Any],
                          extraction_type: str = 'auto') -> Dict[str, Any]:
        """
        Automatically extract structured data based on type.
        
        Args:
            parsed_data: Output from HTMLStructureParser
            extraction_type: Type of extraction ('auto', 'table', 'list', 'article', 'product')
            
        Returns:
            Structured data dictionary
        """
        if extraction_type == 'auto':
            # Auto-detect best extraction strategy
            tables = self.extract_tables(parsed_data)
            if tables and tables[0]['row_count'] > 3:
                return {'type': 'table', 'data': tables[0]}
            
            lists = self.extract_lists(parsed_data)
            if lists and len(lists[0].get('items', [])) > 3:
                return {'type': 'list', 'data': lists[0]}
            
            # Default to article extraction
            return self._extract_article(parsed_data)
        
        elif extraction_type == 'table':
            tables = self.extract_tables(parsed_data)
            return {'type': 'table', 'data': tables[0] if tables else None}
        
        elif extraction_type == 'list':
            lists = self.extract_lists(parsed_data)
            return {'type': 'list', 'data': lists[0] if lists else None}
        
        elif extraction_type == 'article':
            return self._extract_article(parsed_data)
        
        elif extraction_type == 'product':
            return self._extract_product(parsed_data)
        
        else:
            return {'type': 'unknown', 'data': None}
    
    def _extract_article(self, parsed_data: Dict[str, Any]) -> Dict[str, Any]:
        """Extract article/blog post structure"""
        return {
            'type': 'article',
            'data': {
                'title': parsed_data.get('title', ''),
                'headings': self.extract_headings(parsed_data, max_level=3),
                'meta': parsed_data.get('meta', {}),
                'text_blocks': parsed_data.get('text_blocks', [])[:10],  # Top 10 blocks
                'images': parsed_data.get('images', [])[:5]  # Top 5 images
            }
        }
    
    def _extract_product(self, parsed_data: Dict[str, Any]) -> Dict[str, Any]:
        """Extract product information"""
        all_text = ' '.join([
            parsed_data.get('title', ''),
            ' '.join(block['text'] for block in parsed_data.get('text_blocks', []))
        ])
        
        prices = self.extract_by_pattern(all_text, 'price')
        
        return {
            'type': 'product',
            'data': {
                'title': parsed_data.get('title', ''),
                'prices': prices,
                'images': parsed_data.get('images', []),
                'description': parsed_data.get('meta', {}).get('description', ''),
                'meta': parsed_data.get('meta', {})
            }
        }
    
    def _clean_text(self, text: str) -> str:
        """Clean and normalize text"""
        if not text:
            return ''
        # Remove extra whitespace
        text = ' '.join(text.split())
        # Remove HTML entities
        text = text.replace('&nbsp;', ' ')
        text = text.replace('&amp;', '&')
        text = text.replace('&lt;', '<')
        text = text.replace('&gt;', '>')
        text = text.replace('&quot;', '"')
        return text.strip()
    
    def smart_extract(self, parsed_data: Dict[str, Any], 
                     query: str,
                     ai_enabled: bool = False) -> Dict[str, Any]:
        """
        Smart extraction based on natural language query.
        
        Args:
            parsed_data: Output from HTMLStructureParser
            query: Natural language description of what to extract
            ai_enabled: Whether to use AI for extraction (placeholder)
            
        Returns:
            Extracted data matching the query
        """
        query_lower = query.lower()
        
        # Keyword-based extraction
        if any(word in query_lower for word in ['table', '表格', '数据表']):
            return self.extract_structured(parsed_data, 'table')
        
        elif any(word in query_lower for word in ['list', '列表', '清单']):
            return self.extract_structured(parsed_data, 'list')
        
        elif any(word in query_lower for word in ['article', '文章', 'blog', '博客']):
            return self.extract_structured(parsed_data, 'article')
        
        elif any(word in query_lower for word in ['product', '商品', '价格', 'price']):
            return self.extract_structured(parsed_data, 'product')
        
        elif any(word in query_lower for word in ['link', '链接', 'url']):
            return {'type': 'links', 'data': self.extract_links(parsed_data)}
        
        elif any(word in query_lower for word in ['image', '图片', '照片']):
            return {'type': 'images', 'data': self.extract_images(parsed_data)}
        
        elif any(word in query_lower for word in ['heading', '标题', 'headline']):
            return {'type': 'headings', 'data': self.extract_headings(parsed_data)}
        
        elif any(word in query_lower for word in ['email', '邮箱', '电话', 'phone']):
            patterns = self.extract_all_patterns(parsed_data)
            return {'type': 'patterns', 'data': patterns}
        
        else:
            # Default auto extraction
            return self.extract_structured(parsed_data, 'auto')
