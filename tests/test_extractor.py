"""
Tests for Data Extractor
"""

import unittest
from aiwebpilot.core.extractor import DataExtractor


class TestDataExtractor(unittest.TestCase):
    """Test data extraction functionality"""
    
    def setUp(self):
        self.extractor = DataExtractor()
        self.sample_data = {
            'title': 'Test Page',
            'headings': [
                {'level': 1, 'text': 'Main Title'},
                {'level': 2, 'text': 'Subtitle'}
            ],
            'tables': [
                {
                    'headers': ['Name', 'Age'],
                    'rows': [['John', '30'], ['Jane', '25']],
                    'caption': 'Users'
                }
            ],
            'lists': [
                {'type': 'unordered', 'items': ['Item 1', 'Item 2']}
            ],
            'links': [
                {'href': 'https://example.com', 'text': 'Example'},
                {'href': '/internal', 'text': 'Internal'}
            ],
            'text_blocks': [
                {'tag': 'p', 'text': 'This is a paragraph with email@test.com'}
            ],
            'meta': {'description': 'Test description'}
        }
    
    def test_extract_tables(self):
        """Test table extraction"""
        tables = self.extractor.extract_tables(self.sample_data)
        self.assertEqual(len(tables), 1)
        self.assertEqual(tables[0]['headers'], ['Name', 'Age'])
    
    def test_extract_headings(self):
        """Test heading extraction"""
        headings = self.extractor.extract_headings(self.sample_data)
        self.assertEqual(len(headings), 2)
        
        # Test with max_level
        headings = self.extractor.extract_headings(self.sample_data, max_level=1)
        self.assertEqual(len(headings), 1)
    
    def test_extract_links(self):
        """Test link extraction"""
        links = self.extractor.extract_links(self.sample_data)
        self.assertEqual(len(links), 2)
    
    def test_extract_by_pattern(self):
        """Test pattern extraction"""
        text = "Contact us at email@test.com or support@example.com"
        emails = self.extractor.extract_by_pattern(text, 'email')
        self.assertEqual(len(emails), 2)
        self.assertIn('email@test.com', emails)
    
    def test_extract_structured_auto(self):
        """Test auto structured extraction"""
        result = self.extractor.extract_structured(self.sample_data, 'auto')
        self.assertIn('type', result)
        self.assertIn('data', result)
    
    def test_smart_extract(self):
        """Test smart extraction with query"""
        result = self.extractor.smart_extract(self.sample_data, "提取表格数据")
        self.assertEqual(result['type'], 'table')
        
        result = self.extractor.smart_extract(self.sample_data, "获取所有链接")
        self.assertEqual(result['type'], 'links')


if __name__ == '__main__':
    unittest.main()
