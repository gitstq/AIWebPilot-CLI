"""
Tests for WebPilot Engine
"""

import unittest
from aiwebpilot.core.engine import WebPilotEngine, HTMLStructureParser


class TestHTMLStructureParser(unittest.TestCase):
    """Test HTML parser functionality"""
    
    def setUp(self):
        self.parser = HTMLStructureParser()
    
    def test_parse_title(self):
        """Test title extraction"""
        html = '<html><head><title>Test Page</title></head><body></body></html>'
        self.parser.feed(html)
        result = self.parser.get_result()
        self.assertEqual(result['title'], 'Test Page')
    
    def test_parse_headings(self):
        """Test heading extraction"""
        html = '<html><body><h1>Main Title</h1><h2>Subtitle</h2></body></html>'
        self.parser.feed(html)
        result = self.parser.get_result()
        self.assertEqual(len(result['headings']), 2)
        self.assertEqual(result['headings'][0]['text'], 'Main Title')
        self.assertEqual(result['headings'][0]['level'], 1)
    
    def test_parse_table(self):
        """Test table extraction"""
        html = '''
        <html><body>
        <table>
            <tr><th>Name</th><th>Age</th></tr>
            <tr><td>John</td><td>30</td></tr>
            <tr><td>Jane</td><td>25</td></tr>
        </table>
        </body></html>
        '''
        self.parser.feed(html)
        result = self.parser.get_result()
        self.assertEqual(len(result['tables']), 1)
        self.assertEqual(result['tables'][0]['headers'], ['Name', 'Age'])
        self.assertEqual(len(result['tables'][0]['rows']), 2)
    
    def test_parse_links(self):
        """Test link extraction"""
        html = '<html><body><a href="https://example.com">Example</a></body></html>'
        self.parser.feed(html)
        result = self.parser.get_result()
        self.assertEqual(len(result['links']), 1)
        self.assertEqual(result['links'][0]['href'], 'https://example.com')
        self.assertEqual(result['links'][0]['text'], 'Example')
    
    def test_parse_meta(self):
        """Test meta tag extraction"""
        html = '<html><head><meta name="description" content="Test description"></head><body></body></html>'
        self.parser.feed(html)
        result = self.parser.get_result()
        self.assertEqual(result['meta']['description'], 'Test description')


class TestWebPilotEngine(unittest.TestCase):
    """Test WebPilot Engine"""
    
    def setUp(self):
        self.engine = WebPilotEngine(use_cache=False)
    
    def test_parse_html(self):
        """Test HTML parsing"""
        html = '<html><head><title>Test</title></head><body><h1>Hello</h1></body></html>'
        result = self.engine.parse_html(html)
        self.assertEqual(result['title'], 'Test')
        self.assertEqual(len(result['headings']), 1)


if __name__ == '__main__':
    unittest.main()
