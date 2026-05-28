# 🚀 AIWebPilot-CLI

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8+-blue.svg" alt="Python 3.8+">
  <img src="https://img.shields.io/badge/License-MIT-green.svg" alt="MIT License">
  <img src="https://img.shields.io/badge/Zero-Dependencies-brightgreen.svg" alt="Zero Dependencies">
  <img src="https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey.svg" alt="Platform">
</p>

<p align="center">
  <b>🌐 简体中文</b> | <a href="./README.zh-TW.md">繁體中文</a> | <a href="./README.en.md">English</a>
</p>

---

## 🎉 项目介绍

**AIWebPilot-CLI** 是一款**轻量级终端AI网页智能解析与数据提取引擎**，专为开发者和数据分析师打造。它能够在无需编写复杂选择器的情况下，智能地从网页中提取结构化数据。

### 💡 灵感来源

本项目灵感来源于 [browser-use/browser-use](https://github.com/browser-use/browser-use) 和当前 GitHub Trending 上热门的 AI 驱动开发工具趋势。我们注意到开发者在使用传统网页抓取工具时，常常需要花费大量时间编写和维护 CSS/XPath 选择器。AIWebPilot-CLI 通过**自然语言描述**和**智能模式识别**，让数据提取变得前所未有的简单。

### 🎯 解决的痛点

- ❌ **传统工具痛点**: 编写复杂的选择器、处理动态渲染、维护成本高
- ✅ **AIWebPilot 方案**: 自然语言描述提取需求、自动识别数据结构、零依赖轻量级

### ✨ 自研差异化亮点

1. **🚫 零依赖设计**: 仅使用 Python 标准库，无需安装任何第三方包
2. **🧠 智能提取**: 基于自然语言查询自动选择最佳提取策略
3. **📊 多格式输出**: 支持 JSON、CSV、Markdown、HTML、TXT、终端表格
4. **⚡ 智能缓存**: 自动缓存网页内容，避免重复请求
5. **🖥️ 交互式 TUI**: 友好的终端用户界面，非技术用户也能轻松使用
6. **🔄 批量处理**: 支持 URL 列表批量处理，提升工作效率

---

## ✨ 核心特性

### 🌟 智能数据提取

| 提取类型 | 描述 | 示例 |
|---------|------|------|
| 📊 **表格提取** | 自动识别 HTML 表格并提取结构化数据 | 产品列表、价格表、排行榜 |
| 📋 **列表提取** | 提取无序/有序列表内容 | 导航菜单、功能列表、标签云 |
| 📝 **文章提取** | 提取文章标题、正文、元数据 | 博客文章、新闻内容 |
| 🛍️ **产品提取** | 提取产品信息、价格、图片 | 电商网站商品信息 |
| 🔗 **链接提取** | 提取所有链接并分类 | 站内链接、外部链接 |
| 🖼️ **图片提取** | 提取图片 URL 和描述 | 图库、产品图片 |

### 🎯 智能模式匹配

内置多种常用数据模式识别：

- 📧 **邮箱地址**: `user@example.com`
- 📞 **电话号码**: `+1-555-123-4567`
- 🌐 **URL 链接**: `https://example.com`
- 💰 **价格信息**: `$99.99`
- 📅 **日期格式**: `2024-01-15`

### 🖥️ 友好的终端界面

```
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║   🚀 AIWebPilot-CLI 交互式模式                               ║
║   轻量级终端AI网页智能解析与数据提取引擎                      ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝

📋 主菜单:

  1️⃣  提取单个网页数据
  2️⃣  批量处理多个网页
  3️⃣  查看网页信息
  4️⃣  查看历史记录
  5️⃣  配置设置

  0️⃣  退出
```

---

## 🚀 快速开始

### 📋 环境要求

- **Python**: 3.8 或更高版本
- **操作系统**: Windows / macOS / Linux
- **网络**: 可访问目标网站

### 💾 安装步骤

#### 方法一：通过 pip 安装（推荐）

```bash
pip install aiwebpilot-cli
```

#### 方法二：从源码安装

```bash
git clone https://github.com/gitstq/AIWebPilot-CLI.git
cd AIWebPilot-CLI
pip install -e .
```

#### 方法三：直接运行（无需安装）

```bash
git clone https://github.com/gitstq/AIWebPilot-CLI.git
cd AIWebPilot-CLI
python -m aiwebpilot.cli --help
```

### 🎮 基本使用

#### 1️⃣ 提取单个网页

```bash
# 基本提取（自动识别表格）
aiwebpilot extract https://example.com

# 指定提取类型
aiwebpilot extract https://example.com --type table

# 自然语言查询提取
aiwebpilot extract https://example.com --query "提取所有产品价格"

# 保存为 CSV
aiwebpilot extract https://example.com -f csv -o output.csv

# 保存为 Markdown
aiwebpilot extract https://example.com -f markdown -o output.md
```

#### 2️⃣ 批量处理

```bash
# 创建 URL 列表文件
cat > urls.txt << EOF
https://site1.com/page1
https://site1.com/page2
https://site2.com/page1
EOF

# 批量提取为 JSON
aiwebpilot batch urls.txt --format json -o ./output

# 批量提取为 CSV
aiwebpilot batch urls.txt --format csv -o ./output
```

#### 3️⃣ 查看网页信息

```bash
aiwebpilot info https://example.com
```

#### 4️⃣ 交互式模式

```bash
aiwebpilot interactive
# 或简写
aiwebpilot i
```

---

## 📖 详细使用指南

### 🔍 提取类型说明

#### 自动模式 (auto)

AIWebPilot 会自动分析网页结构，选择最佳的提取策略：

```bash
aiwebpilot extract https://example.com --type auto
```

自动检测优先级：
1. 表格数据（行数 > 3）
2. 列表数据（项目数 > 3）
3. 文章结构

#### 表格提取 (table)

专门用于提取 HTML 表格数据：

```bash
aiwebpilot extract https://example.com/products --type table -f csv
```

输出示例：
```csv
Name,Price,Stock
Laptop,$999,15
Mouse,$29,100
Keyboard,$79,50
```

#### 列表提取 (list)

提取无序列表（`<ul>`）或有序列表（`<ol>`）：

```bash
aiwebpilot extract https://example.com/features --type list
```

#### 文章提取 (article)

提取博客文章或新闻内容：

```bash
aiwebpilot extract https://example.com/blog/post --type article -f markdown
```

#### 产品提取 (product)

提取电商网站产品信息：

```bash
aiwebpilot extract https://example.com/product/123 --type product
```

### 📝 输出格式

| 格式 | 扩展名 | 适用场景 |
|------|--------|----------|
| JSON | `.json` | 数据交换、API 集成 |
| CSV | `.csv` | Excel 分析、数据处理 |
| Markdown | `.md` | 文档编写、知识库 |
| HTML | `.html` | 网页展示、报告 |
| TXT | `.txt` | 纯文本、日志记录 |
| Table | - | 终端直接查看 |

### 🔧 高级选项

```bash
# 禁用缓存
aiwebpilot extract https://example.com --no-cache

# 设置超时时间
aiwebpilot extract https://example.com --timeout 60

# 启用详细输出
aiwebpilot extract https://example.com -v

# 批量处理时指定提取类型
aiwebpilot batch urls.txt --type table --format csv
```

---

## 💡 设计思路与迭代规划

### 🏗️ 技术架构

```
AIWebPilot-CLI
├── 🌐 数据获取层 (WebPilotEngine)
│   ├── HTTP/HTTPS 请求
│   ├── 智能缓存机制
│   └── 重试策略
├── 🔍 解析层 (HTMLStructureParser)
│   ├── HTML 结构解析
│   ├── 元数据提取
│   └── 内容分类
├── 🧠 提取层 (DataExtractor)
│   ├── 模式匹配引擎
│   ├── 智能类型识别
│   └── 自然语言查询
└── 📊 输出层 (OutputFormatter)
    ├── 多格式序列化
    └── 终端美化显示
```

### 🎯 技术选型原因

1. **纯标准库实现**: 消除依赖地狱，确保在任何 Python 环境都能运行
2. **HTMLParser**: 轻量级解析，无需 BeautifulSoup 也能高效处理 HTML
3. **urllib**: 内置 HTTP 客户端，支持 HTTPS 和自定义请求头
4. **模块化设计**: 便于扩展和维护，每个组件可独立测试

### 🗺️ 后续功能迭代计划

#### v1.1.0 (近期)
- [ ] JavaScript 渲染支持（通过 Playwright/Selenium 可选集成）
- [ ] 代理服务器支持
- [ ] 更多数据输出格式（Excel、SQLite）
- [ ] 数据验证和清洗功能

#### v1.2.0 (中期)
- [ ] AI API 集成（OpenAI/Claude/GLM）用于智能内容理解
- [ ] 可视化配置编辑器
- [ ] 定时任务和监控
- [ ] Webhook 通知

#### v2.0.0 (远期)
- [ ] 分布式抓取集群
- [ ] 实时数据流处理
- [ ] 机器学习模型自动优化提取策略
- [ ] 云端托管服务

### 🤝 社区贡献方向

我们欢迎以下类型的贡献：

- 🐛 **Bug 修复**: 报告和修复问题
- ✨ **新功能**: 添加新的提取器或格式化器
- 📚 **文档**: 改进文档和示例
- 🌍 **国际化**: 添加更多语言支持
- 🧪 **测试**: 增加测试覆盖率

---

## 📦 打包与部署指南

### 📋 作为 Python 包使用

```python
from aiwebpilot.core.engine import WebPilotEngine
from aiwebpilot.core.extractor import DataExtractor
from aiwebpilot.core.formatter import OutputFormatter

# 初始化引擎
engine = WebPilotEngine()

# 获取网页
html, metadata = engine.fetch("https://example.com")

# 解析 HTML
parsed = engine.parse_html(html)

# 提取数据
extractor = DataExtractor()
result = extractor.extract_structured(parsed, 'table')

# 格式化输出
formatter = OutputFormatter()
output = formatter.format(result, 'csv')
print(output)
```

### 🐳 Docker 部署

```dockerfile
FROM python:3.11-slim

WORKDIR /app
COPY . /app

RUN pip install -e .

ENTRYPOINT ["aiwebpilot"]
```

构建和运行：

```bash
docker build -t aiwebpilot .
docker run aiwebpilot extract https://example.com
```

### 📥 可执行文件打包

使用 PyInstaller 打包为独立可执行文件：

```bash
pip install pyinstaller
pyinstaller --onefile --name aiwebpilot aiwebpilot/cli.py
```

---

## 🤝 贡献指南

### 📝 提交规范

我们使用 [Conventional Commits](https://www.conventionalcommits.org/) 规范：

- `feat: 新增功能`
- `fix: 修复问题`
- `docs: 文档更新`
- `refactor: 代码重构`
- `test: 测试相关`
- `chore: 构建/工具相关`

### 🐛 报告问题

请使用 [GitHub Issues](https://github.com/gitstq/AIWebPilot-CLI/issues) 报告问题，并包含：

1. 问题描述
2. 复现步骤
3. 预期行为
4. 实际行为
5. 环境信息（Python 版本、操作系统）

### 🔧 开发环境搭建

```bash
git clone https://github.com/gitstq/AIWebPilot-CLI.git
cd AIWebPilot-CLI

# 创建虚拟环境
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 安装开发依赖
pip install -e .

# 运行测试
python -m unittest discover tests/
```

---

## 📄 开源协议

本项目采用 [MIT License](LICENSE) 开源协议。

```
MIT License

Copyright (c) 2025 AIWebPilot-CLI

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction...
```

---

## 🙏 致谢

- 灵感来源于 [browser-use/browser-use](https://github.com/browser-use/browser-use)
- 感谢 GitHub 开源社区的所有贡献者
- 特别感谢 Python 标准库的强大功能

---

<p align="center">
  Made with ❤️ by AI Agent<br>
  <a href="https://github.com/gitstq/AIWebPilot-CLI">⭐ Star us on GitHub</a>
</p>
