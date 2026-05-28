"""
Tests for Output Formatter
"""

import unittest
import json
from aiwebpilot.core.formatter import OutputFormatter


class TestOutputFormatter(unittest.TestCase):
    """Test output formatting functionality"""
    
    def setUp(self):
        self.formatter = OutputFormatter()
        self.sample_data = {
            'type': 'table',
            'data': {
                'headers': ['Name', 'Age'],
                'rows': [['John', '30'], ['Jane', '25']],
                'caption': 'Users'
            }
        }
    
    def test_format_json(self):
        """Test JSON formatting"""
        result = self.formatter.format(self.sample_data, 'json')
        parsed = json.loads(result)
        self.assertEqual(parsed['type'], 'table')
    
    def test_format_csv(self):
        """Test CSV formatting"""
        result = self.formatter.format(self.sample_data, 'csv')
        lines = result.strip().split('\n')
        self.assertEqual(len(lines), 3)  # header + 2 rows
        self.assertIn('Name', lines[0])
    
    def test_format_markdown(self):
        """Test Markdown formatting"""
        result = self.formatter.format(self.sample_data, 'markdown')
        self.assertIn('| Name | Age |', result)
        self.assertIn('|---', result)
    
    def test_format_txt(self):
        """Test plain text formatting"""
        result = self.formatter.format(self.sample_data, 'txt')
        self.assertIn('Name', result)
        self.assertIn('John', result)
    
    def test_format_table(self):
        """Test terminal table formatting"""
        result = self.formatter.format(self.sample_data, 'table')
        self.assertIn('Name', result)
        self.assertIn('+', result)  # Table border
    
    def test_get_supported_formats(self):
        """Test getting supported formats"""
        formats = self.formatter.get_supported_formats()
        self.assertIn('json', formats)
        self.assertIn('csv', formats)
        self.assertIn('markdown', formats)


if __name__ == '__main__':
    unittest.main()
