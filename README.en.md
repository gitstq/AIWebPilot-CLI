# 🚀 AIWebPilot-CLI

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8+-blue.svg" alt="Python 3.8+">
  <img src="https://img.shields.io/badge/License-MIT-green.svg" alt="MIT License">
  <img src="https://img.shields.io/badge/Zero-Dependencies-brightgreen.svg" alt="Zero Dependencies">
  <img src="https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey.svg" alt="Platform">
</p>

<p align="center">
  <a href="./README.md">简体中文</a> | <a href="./README.zh-TW.md">繁體中文</a> | <b>🌐 English</b>
</p>

---

## 🎉 Project Introduction

**AIWebPilot-CLI** is a **lightweight terminal AI webpage intelligent parsing & data extraction engine** designed for developers and data analysts. It intelligently extracts structured data from web pages without writing complex selectors.

### 💡 Inspiration

This project is inspired by [browser-use/browser-use](https://github.com/browser-use/browser-use) and the current trend of AI-driven development tools on GitHub Trending. We noticed that developers often spend significant time writing and maintaining CSS/XPath selectors when using traditional web scraping tools. AIWebPilot-CLI makes data extraction incredibly simple through **natural language descriptions** and **intelligent pattern recognition**.

### 🎯 Pain Points Solved

- ❌ **Traditional Tools**: Writing complex selectors, handling dynamic rendering, high maintenance costs
- ✅ **AIWebPilot Solution**: Natural language extraction requests, automatic data structure recognition, zero-dependency lightweight design

### ✨ Self-Developed Differentiation Highlights

1. **🚫 Zero Dependencies**: Uses only Python standard library, no third-party packages required
2. **🧠 Intelligent Extraction**: Automatically selects optimal extraction strategy based on natural language queries
3. **📊 Multi-Format Output**: Supports JSON, CSV, Markdown, HTML, TXT, terminal table formats
4. **⚡ Smart Caching**: Automatically caches webpage content to avoid duplicate requests
5. **🖥️ Interactive TUI**: Friendly terminal user interface, accessible to non-technical users
6. **🔄 Batch Processing**: Supports batch processing of URL lists for improved efficiency

---

## ✨ Core Features

### 🌟 Intelligent Data Extraction

| Extraction Type | Description | Examples |
|----------------|-------------|----------|
| 📊 **Table Extraction** | Automatically identifies HTML tables and extracts structured data | Product lists, price tables, leaderboards |
| 📋 **List Extraction** | Extracts unordered/ordered list content | Navigation menus, feature lists, tag clouds |
| 📝 **Article Extraction** | Extracts article titles, content, and metadata | Blog posts, news articles |
| 🛍️ **Product Extraction** | Extracts product information, prices, images | E-commerce product details |
| 🔗 **Link Extraction** | Extracts and categorizes all links | Internal links, external links |
| 🖼️ **Image Extraction** | Extracts image URLs and descriptions | Galleries, product images |

### 🎯 Intelligent Pattern Matching

Built-in recognition for various common data patterns:

- 📧 **Email Addresses**: `user@example.com`
- 📞 **Phone Numbers**: `+1-555-123-4567`
- 🌐 **URLs**: `https://example.com`
- 💰 **Price Information**: `$99.99`
- 📅 **Date Formats**: `2024-01-15`

### 🖥️ Friendly Terminal Interface

```
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║   🚀 AIWebPilot-CLI Interactive Mode                         ║
║   Lightweight Terminal AI Webpage Intelligent Parsing        ║
║   & Data Extraction Engine                                   ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝

📋 Main Menu:

  1️⃣  Extract single webpage data
  2️⃣  Batch process multiple webpages
  3️⃣  View webpage information
  4️⃣  View history
  5️⃣  Configuration settings

  0️⃣  Exit
```

---

## 🚀 Quick Start

### 📋 Requirements

- **Python**: 3.8 or higher
- **Operating System**: Windows / macOS / Linux
- **Network**: Access to target websites

### 💾 Installation

#### Method 1: Install via pip (Recommended)

```bash
pip install aiwebpilot-cli
```

#### Method 2: Install from Source

```bash
git clone https://github.com/gitstq/AIWebPilot-CLI.git
cd AIWebPilot-CLI
pip install -e .
```

#### Method 3: Run Directly (No Installation)

```bash
git clone https://github.com/gitstq/AIWebPilot-CLI.git
cd AIWebPilot-CLI
python -m aiwebpilot.cli --help
```

### 🎮 Basic Usage

#### 1️⃣ Extract Single Webpage

```bash
# Basic extraction (auto-detect tables)
aiwebpilot extract https://example.com

# Specify extraction type
aiwebpilot extract https://example.com --type table

# Natural language query extraction
aiwebpilot extract https://example.com --query "extract all product prices"

# Save as CSV
aiwebpilot extract https://example.com -f csv -o output.csv

# Save as Markdown
aiwebpilot extract https://example.com -f markdown -o output.md
```

#### 2️⃣ Batch Processing

```bash
# Create URL list file
cat > urls.txt << EOF
https://site1.com/page1
https://site1.com/page2
https://site2.com/page1
EOF

# Batch extract to JSON
aiwebpilot batch urls.txt --format json -o ./output

# Batch extract to CSV
aiwebpilot batch urls.txt --format csv -o ./output
```

#### 3️⃣ View Webpage Information

```bash
aiwebpilot info https://example.com
```

#### 4️⃣ Interactive Mode

```bash
aiwebpilot interactive
# or shorthand
aiwebpilot i
```

---

## 📖 Detailed Usage Guide

### 🔍 Extraction Types

#### Auto Mode (auto)

AIWebPilot automatically analyzes webpage structure and selects the best extraction strategy:

```bash
aiwebpilot extract https://example.com --type auto
```

Auto-detection priority:
1. Table data (rows > 3)
2. List data (items > 3)
3. Article structure

#### Table Extraction (table)

Specifically for extracting HTML table data:

```bash
aiwebpilot extract https://example.com/products --type table -f csv
```

Output example:
```csv
Name,Price,Stock
Laptop,$999,15
Mouse,$29,100
Keyboard,$79,50
```

#### List Extraction (list)

Extracts unordered (`<ul>`) or ordered (`<ol>`) lists:

```bash
aiwebpilot extract https://example.com/features --type list
```

#### Article Extraction (article)

Extracts blog posts or news content:

```bash
aiwebpilot extract https://example.com/blog/post --type article -f markdown
```

#### Product Extraction (product)

Extracts e-commerce product information:

```bash
aiwebpilot extract https://example.com/product/123 --type product
```

### 📝 Output Formats

| Format | Extension | Use Case |
|--------|-----------|----------|
| JSON | `.json` | Data exchange, API integration |
| CSV | `.csv` | Excel analysis, data processing |
| Markdown | `.md` | Documentation, knowledge base |
| HTML | `.html` | Web display, reports |
| TXT | `.txt` | Plain text, logging |
| Table | - | Direct terminal viewing |

### 🔧 Advanced Options

```bash
# Disable cache
aiwebpilot extract https://example.com --no-cache

# Set timeout
aiwebpilot extract https://example.com --timeout 60

# Enable verbose output
aiwebpilot extract https://example.com -v

# Specify extraction type for batch processing
aiwebpilot batch urls.txt --type table --format csv
```

---

## 💡 Design Philosophy & Roadmap

### 🏗️ Technical Architecture

```
AIWebPilot-CLI
├── 🌐 Data Acquisition Layer (WebPilotEngine)
│   ├── HTTP/HTTPS requests
│   ├── Smart caching mechanism
│   └── Retry strategies
├── 🔍 Parsing Layer (HTMLStructureParser)
│   ├── HTML structure parsing
│   ├── Metadata extraction
│   └── Content classification
├── 🧠 Extraction Layer (DataExtractor)
│   ├── Pattern matching engine
│   ├── Intelligent type recognition
│   └── Natural language queries
└── 📊 Output Layer (OutputFormatter)
    ├── Multi-format serialization
    └── Terminal beautification
```

### 🎯 Technical Choices

1. **Pure Standard Library**: Eliminates dependency hell, ensures operation in any Python environment
2. **HTMLParser**: Lightweight parsing, efficient HTML processing without BeautifulSoup
3. **urllib**: Built-in HTTP client, supports HTTPS and custom request headers
4. **Modular Design**: Easy to extend and maintain, each component independently testable

### 🗺️ Future Roadmap

#### v1.1.0 (Near-term)
- [ ] JavaScript rendering support (via optional Playwright/Selenium integration)
- [ ] Proxy server support
- [ ] Additional output formats (Excel, SQLite)
- [ ] Data validation and cleaning features

#### v1.2.0 (Mid-term)
- [ ] AI API integration (OpenAI/Claude/GLM) for intelligent content understanding
- [ ] Visual configuration editor
- [ ] Scheduled tasks and monitoring
- [ ] Webhook notifications

#### v2.0.0 (Long-term)
- [ ] Distributed crawling cluster
- [ ] Real-time data stream processing
- [ ] Machine learning model auto-optimization of extraction strategies
- [ ] Cloud-hosted service

### 🤝 Community Contribution Areas

We welcome the following types of contributions:

- 🐛 **Bug Fixes**: Report and fix issues
- ✨ **New Features**: Add new extractors or formatters
- 📚 **Documentation**: Improve docs and examples
- 🌍 **Internationalization**: Add more language support
- 🧪 **Testing**: Increase test coverage

---

## 📦 Packaging & Deployment Guide

### 📋 Using as Python Package

```python
from aiwebpilot.core.engine import WebPilotEngine
from aiwebpilot.core.extractor import DataExtractor
from aiwebpilot.core.formatter import OutputFormatter

# Initialize engine
engine = WebPilotEngine()

# Fetch webpage
html, metadata = engine.fetch("https://example.com")

# Parse HTML
parsed = engine.parse_html(html)

# Extract data
extractor = DataExtractor()
result = extractor.extract_structured(parsed, 'table')

# Format output
formatter = OutputFormatter()
output = formatter.format(result, 'csv')
print(output)
```

### 🐳 Docker Deployment

```dockerfile
FROM python:3.11-slim

WORKDIR /app
COPY . /app

RUN pip install -e .

ENTRYPOINT ["aiwebpilot"]
```

Build and run:

```bash
docker build -t aiwebpilot .
docker run aiwebpilot extract https://example.com
```

### 📥 Executable Packaging

Package as standalone executable using PyInstaller:

```bash
pip install pyinstaller
pyinstaller --onefile --name aiwebpilot aiwebpilot/cli.py
```

---

## 🤝 Contributing Guide

### 📝 Commit Convention

We use [Conventional Commits](https://www.conventionalcommits.org/):

- `feat: new feature`
- `fix: bug fix`
- `docs: documentation update`
- `refactor: code refactoring`
- `test: testing related`
- `chore: build/tooling related`

### 🐛 Reporting Issues

Please use [GitHub Issues](https://github.com/gitstq/AIWebPilot-CLI/issues) and include:

1. Issue description
2. Reproduction steps
3. Expected behavior
4. Actual behavior
5. Environment info (Python version, OS)

### 🔧 Development Environment Setup

```bash
git clone https://github.com/gitstq/AIWebPilot-CLI.git
cd AIWebPilot-CLI

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install development dependencies
pip install -e .

# Run tests
python -m unittest discover tests/
```

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).

```
MIT License

Copyright (c) 2025 AIWebPilot-CLI

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction...
```

---

## 🙏 Acknowledgments

- Inspired by [browser-use/browser-use](https://github.com/browser-use/browser-use)
- Thanks to all contributors in the GitHub open source community
- Special thanks to the powerful Python standard library

---

<p align="center">
  Made with ❤️ by AI Agent<br>
  <a href="https://github.com/gitstq/AIWebPilot-CLI">⭐ Star us on GitHub</a>
</p>
