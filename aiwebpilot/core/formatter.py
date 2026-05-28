"""
Output Formatter - Format extracted data into various output formats
"""

import json
import csv
import os
from typing import Dict, List, Any, Optional
from io import StringIO


class OutputFormatter:
    """
    Format extracted data into various output formats.
    Supports JSON, CSV, Markdown, HTML, and terminal table formats.
    """
    
    FORMATS = ['json', 'csv', 'markdown', 'html', 'txt', 'table']
    
    def format(self, data: Any, format_type: str, 
               output_path: Optional[str] = None,
               options: Optional[Dict[str, Any]] = None) -> str:
        """
        Format data into specified output format.
        
        Args:
            data: Data to format
            format_type: Output format (json, csv, markdown, html, txt, table)
            output_path: Optional file path to save output
            options: Additional formatting options
            
        Returns:
            Formatted string
        """
        options = options or {}
        
        if format_type == 'json':
            result = self._format_json(data, options)
        elif format_type == 'csv':
            result = self._format_csv(data, options)
        elif format_type == 'markdown':
            result = self._format_markdown(data, options)
        elif format_type == 'html':
            result = self._format_html(data, options)
        elif format_type == 'txt':
            result = self._format_txt(data, options)
        elif format_type == 'table':
            result = self._format_table(data, options)
        else:
            raise ValueError(f"Unsupported format: {format_type}")
        
        # Save to file if path provided
        if output_path:
            self._save_to_file(result, output_path)
        
        return result
    
    def _format_json(self, data: Any, options: Dict[str, Any]) -> str:
        """Format data as JSON"""
        indent = options.get('indent', 2)
        ensure_ascii = options.get('ensure_ascii', False)
        sort_keys = options.get('sort_keys', True)
        
        return json.dumps(
            data, 
            indent=indent, 
            ensure_ascii=ensure_ascii,
            sort_keys=sort_keys,
            default=str
        )
    
    def _format_csv(self, data: Any, options: Dict[str, Any]) -> str:
        """Format data as CSV"""
        delimiter = options.get('delimiter', ',')
        
        # Handle table data
        if isinstance(data, dict) and 'data' in data:
            table_data = data['data']
            if isinstance(table_data, dict) and 'headers' in table_data:
                return self._table_to_csv(table_data, delimiter)
        
        # Handle list of dictionaries
        if isinstance(data, list) and data and isinstance(data[0], dict):
            return self._dict_list_to_csv(data, delimiter)
        
        # Handle simple list
        if isinstance(data, list):
            output = StringIO()
            writer = csv.writer(output, delimiter=delimiter)
            for item in data:
                if isinstance(item, (list, tuple)):
                    writer.writerow(item)
                else:
                    writer.writerow([item])
            return output.getvalue()
        
        # Fallback to string representation
        return str(data)
    
    def _table_to_csv(self, table_data: Dict[str, Any], delimiter: str) -> str:
        """Convert table data to CSV"""
        output = StringIO()
        writer = csv.writer(output, delimiter=delimiter)
        
        headers = table_data.get('headers', [])
        rows = table_data.get('rows', [])
        
        if headers:
            writer.writerow(headers)
        
        for row in rows:
            # Ensure row has same length as headers
            if headers and len(row) < len(headers):
                row = row + [''] * (len(headers) - len(row))
            writer.writerow(row)
        
        return output.getvalue()
    
    def _dict_list_to_csv(self, data: List[Dict[str, Any]], delimiter: str) -> str:
        """Convert list of dictionaries to CSV"""
        if not data:
            return ''
        
        output = StringIO()
        headers = list(data[0].keys())
        writer = csv.DictWriter(output, fieldnames=headers, delimiter=delimiter)
        writer.writeheader()
        writer.writerows(data)
        return output.getvalue()
    
    def _format_markdown(self, data: Any, options: Dict[str, Any]) -> str:
        """Format data as Markdown"""
        lines = []
        
        # Handle structured extraction result
        if isinstance(data, dict):
            if 'type' in data and 'data' in data:
                extraction_type = data['type']
                content = data['data']
                
                if extraction_type == 'table':
                    lines.extend(self._table_to_markdown(content))
                elif extraction_type == 'list':
                    lines.extend(self._list_to_markdown(content))
                elif extraction_type == 'article':
                    lines.extend(self._article_to_markdown(content))
                else:
                    lines.append(f"## {extraction_type.title()} Data")
                    lines.append('')
                    lines.append(self._dict_to_markdown(content))
            else:
                lines.append(self._dict_to_markdown(data))
        
        elif isinstance(data, list):
            for i, item in enumerate(data, 1):
                lines.append(f"{i}. {self._item_to_markdown(item)}")
        
        else:
            lines.append(str(data))
        
        return '\n'.join(lines)
    
    def _table_to_markdown(self, table_data: Dict[str, Any]) -> List[str]:
        """Convert table data to Markdown table"""
        lines = []
        
        caption = table_data.get('caption', '')
        if caption:
            lines.append(f"## {caption}")
            lines.append('')
        
        headers = table_data.get('headers', [])
        rows = table_data.get('rows', [])
        
        if headers:
            lines.append('| ' + ' | '.join(headers) + ' |')
            lines.append('|' + '|'.join(['---' for _ in headers]) + '|')
        
        for row in rows:
            # Ensure row has same length as headers
            if headers and len(row) < len(headers):
                row = row + [''] * (len(headers) - len(row))
            lines.append('| ' + ' | '.join(str(cell) for cell in row) + ' |')
        
        return lines
    
    def _list_to_markdown(self, list_data: Dict[str, Any]) -> List[str]:
        """Convert list data to Markdown list"""
        lines = []
        items = list_data.get('items', [])
        
        for item in items:
            lines.append(f"- {item}")
        
        return lines
    
    def _article_to_markdown(self, article_data: Dict[str, Any]) -> List[str]:
        """Convert article data to Markdown"""
        lines = []
        
        title = article_data.get('title', '')
        if title:
            lines.append(f"# {title}")
            lines.append('')
        
        meta = article_data.get('meta', {})
        if meta.get('description'):
            lines.append(f"> {meta['description']}")
            lines.append('')
        
        headings = article_data.get('headings', [])
        for heading in headings:
            level = heading.get('level', 1)
            text = heading.get('text', '')
            lines.append(f"{'#' * level} {text}")
            lines.append('')
        
        text_blocks = article_data.get('text_blocks', [])
        for block in text_blocks:
            text = block.get('text', '')
            if text:
                lines.append(text)
                lines.append('')
        
        return lines
    
    def _dict_to_markdown(self, data: Dict[str, Any], level: int = 2) -> str:
        """Convert dictionary to Markdown"""
        lines = []
        for key, value in data.items():
            if isinstance(value, dict):
                lines.append(f"{'#' * level} {key}")
                lines.append(self._dict_to_markdown(value, level + 1))
            elif isinstance(value, list):
                lines.append(f"{'#' * level} {key}")
                for item in value:
                    lines.append(f"- {self._item_to_markdown(item)}")
            else:
                lines.append(f"- **{key}**: {value}")
        return '\n'.join(lines)
    
    def _item_to_markdown(self, item: Any) -> str:
        """Convert single item to Markdown string"""
        if isinstance(item, dict):
            return ', '.join(f"{k}={v}" for k, v in item.items())
        return str(item)
    
    def _format_html(self, data: Any, options: Dict[str, Any]) -> str:
        """Format data as HTML"""
        lines = [
            '<!DOCTYPE html>',
            '<html>',
            '<head>',
            '  <meta charset="UTF-8">',
            '  <title>AIWebPilot Extraction Result</title>',
            '  <style>',
            '    body { font-family: Arial, sans-serif; margin: 40px; }',
            '    table { border-collapse: collapse; width: 100%; }',
            '    th, td { border: 1px solid #ddd; padding: 8px; text-align: left; }',
            '    th { background-color: #f2f2f2; }',
            '    h1 { color: #333; }',
            '    h2 { color: #666; }',
            '  </style>',
            '</head>',
            '<body>',
            '  <h1>Extraction Result</h1>',
        ]
        
        # Add content based on data type
        if isinstance(data, dict) and 'type' in data:
            content = data.get('data', {})
            if data['type'] == 'table' and 'headers' in content:
                lines.append('  <table>')
                if content.get('headers'):
                    lines.append('    <tr>' + ''.join(f'<th>{h}</th>' for h in content['headers']) + '</tr>')
                for row in content.get('rows', []):
                    lines.append('    <tr>' + ''.join(f'<td>{cell}</td>' for cell in row) + '</tr>')
                lines.append('  </table>')
            else:
                lines.append(f'  <pre>{json.dumps(content, indent=2, ensure_ascii=False)}</pre>')
        else:
            lines.append(f'  <pre>{json.dumps(data, indent=2, ensure_ascii=False)}</pre>')
        
        lines.extend([
            '</body>',
            '</html>'
        ])
        
        return '\n'.join(lines)
    
    def _format_txt(self, data: Any, options: Dict[str, Any]) -> str:
        """Format data as plain text"""
        lines = []
        
        if isinstance(data, dict):
            if 'type' in data and 'data' in data:
                content = data['data']
                if isinstance(content, dict):
                    for key, value in content.items():
                        lines.append(f"{key.upper()}:")
                        if isinstance(value, list):
                            for item in value:
                                lines.append(f"  - {item}")
                        else:
                            lines.append(f"  {value}")
                        lines.append('')
                else:
                    lines.append(str(content))
            else:
                for key, value in data.items():
                    lines.append(f"{key}: {value}")
        elif isinstance(data, list):
            for i, item in enumerate(data, 1):
                lines.append(f"{i}. {item}")
        else:
            lines.append(str(data))
        
        return '\n'.join(lines)
    
    def _format_table(self, data: Any, options: Dict[str, Any]) -> str:
        """Format data as terminal table"""
        # Simple table formatting for terminal display
        lines = []
        
        if isinstance(data, dict) and 'data' in data:
            content = data['data']
            if isinstance(content, dict) and 'headers' in content:
                headers = content['headers']
                rows = content['rows']
                
                # Calculate column widths
                col_widths = [len(str(h)) for h in headers]
                for row in rows:
                    for i, cell in enumerate(row):
                        if i < len(col_widths):
                            col_widths[i] = max(col_widths[i], len(str(cell)))
                
                # Build table
                separator = '+' + '+'.join('-' * (w + 2) for w in col_widths) + '+'
                
                lines.append(separator)
                header_row = '| ' + ' | '.join(str(h).ljust(w) for h, w in zip(headers, col_widths)) + ' |'
                lines.append(header_row)
                lines.append(separator)
                
                for row in rows:
                    row_str = '| ' + ' | '.join(str(cell).ljust(w) for cell, w in zip(row, col_widths)) + ' |'
                    lines.append(row_str)
                
                lines.append(separator)
        
        if not lines:
            # Fallback to simple format
            return self._format_txt(data, options)
        
        return '\n'.join(lines)
    
    def _save_to_file(self, content: str, output_path: str):
        """Save content to file"""
        # Ensure directory exists
        directory = os.path.dirname(output_path)
        if directory and not os.path.exists(directory):
            os.makedirs(directory, exist_ok=True)
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(content)
    
    def get_supported_formats(self) -> List[str]:
        """Return list of supported output formats"""
        return self.FORMATS.copy()
