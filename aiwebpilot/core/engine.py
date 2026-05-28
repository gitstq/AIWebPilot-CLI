"""
WebPilot Engine - Core webpage fetching and parsing engine
"""

import urllib.request
import urllib.error
import urllib.parse
import ssl
import re
import json
import os
from html.parser import HTMLParser
from typing import Dict, List, Optional, Any, Tuple
from urllib.parse import urljoin, urlparse


class WebPilotEngine:
    """
    Core engine for fetching and parsing web pages.
    Zero external dependencies - uses only Python standard library.
    """
    
    def __init__(self, timeout: int = 30, use_cache: bool = True):
        self.timeout = timeout
        self.use_cache = use_cache
        self.cache_dir = os.path.expanduser("~/.aiwebpilot/cache")
        self._ensure_cache_dir()
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Accept-Encoding': 'gzip, deflate, br',
            'DNT': '1',
            'Connection': 'keep-alive',
        }
    
    def _ensure_cache_dir(self):
        """Ensure cache directory exists"""
        if self.use_cache and not os.path.exists(self.cache_dir):
            os.makedirs(self.cache_dir, exist_ok=True)
    
    def _get_cache_path(self, url: str) -> str:
        """Generate cache file path for URL"""
        import hashlib
        url_hash = hashlib.md5(url.encode()).hexdigest()
        return os.path.join(self.cache_dir, f"{url_hash}.html")
    
    def _is_cache_valid(self, cache_path: str, max_age: int = 3600) -> bool:
        """Check if cache file is still valid"""
        if not os.path.exists(cache_path):
            return False
        age = time.time() - os.path.getmtime(cache_path)
        return age < max_age
    
    def fetch(self, url: str, use_cache: Optional[bool] = None) -> Tuple[str, Dict[str, Any]]:
        """
        Fetch webpage content with caching support.
        
        Args:
            url: Target URL to fetch
            use_cache: Override default cache setting
            
        Returns:
            Tuple of (html_content, metadata)
        """
        use_cache = use_cache if use_cache is not None else self.use_cache
        cache_path = self._get_cache_path(url)
        
        # Try cache first
        if use_cache and self._is_cache_valid(cache_path):
            with open(cache_path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
            return content, {'source': 'cache', 'url': url, 'cached': True}
        
        # Fetch from network
        try:
            req = urllib.request.Request(url, headers=self.headers)
            
            # Create SSL context that allows us to connect to HTTPS sites
            ssl_context = ssl.create_default_context()
            ssl_context.check_hostname = False
            ssl_context.verify_mode = ssl.CERT_NONE
            
            with urllib.request.urlopen(req, timeout=self.timeout, context=ssl_context) as response:
                # Handle gzip compression
                if response.info().get('Content-Encoding') == 'gzip':
                    import gzip
                    content = gzip.decompress(response.read()).decode('utf-8', errors='ignore')
                else:
                    content = response.read().decode('utf-8', errors='ignore')
                
                # Save to cache
                if use_cache:
                    with open(cache_path, 'w', encoding='utf-8') as f:
                        f.write(content)
                
                metadata = {
                    'source': 'network',
                    'url': url,
                    'status': response.getcode(),
                    'content_type': response.info().get('Content-Type', ''),
                    'cached': False
                }
                
                return content, metadata
                
        except urllib.error.HTTPError as e:
            raise Exception(f"HTTP Error {e.code}: {e.reason} for URL {url}")
        except urllib.error.URLError as e:
            raise Exception(f"URL Error: {e.reason} for URL {url}")
        except Exception as e:
            raise Exception(f"Fetch error: {str(e)} for URL {url}")
    
    def parse_html(self, html: str) -> Dict[str, Any]:
        """
        Parse HTML content and extract structured information.
        
        Args:
            html: Raw HTML content
            
        Returns:
            Dictionary containing parsed structure
        """
        parser = HTMLStructureParser()
        parser.feed(html)
        return parser.get_result()


class HTMLStructureParser(HTMLParser):
    """
    HTML parser that extracts structured information from web pages.
    """
    
    def __init__(self):
        super().__init__()
        self.result = {
            'title': '',
            'meta': {},
            'headings': [],
            'tables': [],
            'lists': [],
            'links': [],
            'images': [],
            'text_blocks': [],
            'structured_data': []
        }
        self.current_tag = None
        self.current_attrs = {}
        self.text_buffer = []
        self.in_script = False
        self.in_style = False
        self.table_data = None
        self.list_data = None
        self.heading_level = 0
    
    def handle_starttag(self, tag: str, attrs: List[Tuple[str, str]]):
        attrs_dict = dict(attrs)
        self.current_tag = tag
        self.current_attrs = attrs_dict
        
        # Skip script and style content
        if tag in ('script', 'style'):
            if tag == 'script':
                self.in_script = True
            else:
                self.in_style = True
            return
        
        # Extract title
        if tag == 'title':
            self.text_buffer = []
        
        # Extract meta tags
        elif tag == 'meta':
            name = attrs_dict.get('name', attrs_dict.get('property', ''))
            content = attrs_dict.get('content', '')
            if name and content:
                self.result['meta'][name] = content
        
        # Extract headings
        elif tag in ('h1', 'h2', 'h3', 'h4', 'h5', 'h6'):
            self.heading_level = int(tag[1])
            self.text_buffer = []
        
        # Extract links
        elif tag == 'a':
            href = attrs_dict.get('href', '')
            if href:
                self.text_buffer = []
                self.result['links'].append({
                    'href': href,
                    'title': attrs_dict.get('title', ''),
                    'text': ''
                })
        
        # Extract images
        elif tag == 'img':
            src = attrs_dict.get('src', '')
            if src:
                self.result['images'].append({
                    'src': src,
                    'alt': attrs_dict.get('alt', ''),
                    'title': attrs_dict.get('title', '')
                })
        
        # Start table extraction
        elif tag == 'table':
            self.table_data = {
                'headers': [],
                'rows': [],
                'caption': ''
            }
        elif tag == 'th' and self.table_data is not None:
            self.text_buffer = []
        elif tag == 'td' and self.table_data is not None:
            self.text_buffer = []
        elif tag == 'caption' and self.table_data is not None:
            self.text_buffer = []
        
        # Start list extraction
        elif tag in ('ul', 'ol'):
            self.list_data = {
                'type': 'ordered' if tag == 'ol' else 'unordered',
                'items': []
            }
        elif tag == 'li' and self.list_data is not None:
            self.text_buffer = []
    
    def handle_endtag(self, tag: str):
        text = ''.join(self.text_buffer).strip()
        
        if tag in ('script', 'style'):
            if tag == 'script':
                self.in_script = False
            else:
                self.in_style = False
            return
        
        if self.in_script or self.in_style:
            return
        
        # End title extraction
        if tag == 'title' and text:
            self.result['title'] = text
        
        # End heading extraction
        elif tag in ('h1', 'h2', 'h3', 'h4', 'h5', 'h6') and text:
            self.result['headings'].append({
                'level': self.heading_level,
                'text': text
            })
            self.heading_level = 0
        
        # End link text extraction
        elif tag == 'a' and self.result['links']:
            self.result['links'][-1]['text'] = text
        
        # End table cell extraction
        elif tag == 'th' and self.table_data is not None:
            self.table_data['headers'].append(text)
        elif tag == 'td' and self.table_data is not None:
            if self.table_data['rows']:
                self.table_data['rows'][-1].append(text)
            else:
                self.table_data['rows'].append([text])
        elif tag == 'tr' and self.table_data is not None:
            if not self.table_data['rows'] or self.table_data['rows'][-1]:
                self.table_data['rows'].append([])
        elif tag == 'caption' and self.table_data is not None:
            self.table_data['caption'] = text
        elif tag == 'table' and self.table_data is not None:
            # Clean up empty rows
            self.table_data['rows'] = [row for row in self.table_data['rows'] if row]
            self.result['tables'].append(self.table_data)
            self.table_data = None
        
        # End list item extraction
        elif tag == 'li' and self.list_data is not None and text:
            self.list_data['items'].append(text)
        elif tag in ('ul', 'ol') and self.list_data is not None:
            if self.list_data['items']:
                self.result['lists'].append(self.list_data)
            self.list_data = None
        
        # Extract text blocks (paragraphs, divs with text)
        elif tag in ('p', 'div', 'section', 'article') and text:
            if len(text) > 50:  # Only significant text blocks
                self.result['text_blocks'].append({
                    'tag': tag,
                    'text': text[:500]  # Limit length
                })
        
        self.text_buffer = []
        self.current_tag = None
    
    def handle_data(self, data: str):
        if not self.in_script and not self.in_style:
            self.text_buffer.append(data)
    
    def get_result(self) -> Dict[str, Any]:
        return self.result


# Import time at the end to avoid circular import
import time
