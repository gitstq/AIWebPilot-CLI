#!/usr/bin/env python3
"""
AIWebPilot-CLI - Setup script
"""

from setuptools import setup, find_packages
import os

# Read README file
def read_readme():
    readme_path = os.path.join(os.path.dirname(__file__), 'README.md')
    if os.path.exists(readme_path):
        with open(readme_path, 'r', encoding='utf-8') as f:
            return f.read()
    return ''

setup(
    name='aiwebpilot-cli',
    version='1.0.0',
    author='AI Agent',
    author_email='ai@example.com',
    description='轻量级终端AI网页智能解析与数据提取引擎',
    long_description=read_readme(),
    long_description_content_type='text/markdown',
    url='https://github.com/yourusername/AIWebPilot-CLI',
    packages=find_packages(),
    classifiers=[
        'Development Status :: 4 - Beta',
        'Intended Audience :: Developers',
        'Topic :: Internet :: WWW/HTTP',
        'Topic :: Software Development :: Libraries :: Python Modules',
        'Topic :: Utilities',
        'License :: OSI Approved :: MIT License',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
        'Programming Language :: Python :: 3.12',
        'Operating System :: OS Independent',
    ],
    python_requires='>=3.8',
    entry_points={
        'console_scripts': [
            'aiwebpilot=aiwebpilot.cli:main',
            'awp=aiwebpilot.cli:main',
        ],
    },
    keywords='web scraping, data extraction, html parser, cli, terminal, ai',
    project_urls={
        'Bug Reports': 'https://github.com/yourusername/AIWebPilot-CLI/issues',
        'Source': 'https://github.com/yourusername/AIWebPilot-CLI',
    },
)
