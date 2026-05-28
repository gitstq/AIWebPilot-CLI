# 🚀 AIWebPilot-CLI

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8+-blue.svg" alt="Python 3.8+">
  <img src="https://img.shields.io/badge/License-MIT-green.svg" alt="MIT License">
  <img src="https://img.shields.io/badge/Zero-Dependencies-brightgreen.svg" alt="Zero Dependencies">
  <img src="https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey.svg" alt="Platform">
</p>

<p align="center">
  <a href="./README.md">簡體中文</a> | <b>🌐 繁體中文</b> | <a href="./README.en.md">English</a>
</p>

---

## 🎉 項目介紹

**AIWebPilot-CLI** 是一款**輕量級終端AI網頁智能解析與數據提取引擎**，專為開發者和數據分析師打造。它能夠在無需編寫複雜選擇器的情況下，智能地從網頁中提取結構化數據。

### 💡 靈感來源

本項目靈感來源於 [browser-use/browser-use](https://github.com/browser-use/browser-use) 和當前 GitHub Trending 上熱門的 AI 驅動開發工具趨勢。我們注意到開發者在使用傳統網頁抓取工具時，常常需要花費大量時間編寫和維護 CSS/XPath 選擇器。AIWebPilot-CLI 通過**自然語言描述**和**智能模式識別**，讓數據提取變得前所未有的簡單。

### 🎯 解決的痛點

- ❌ **傳統工具痛點**: 編寫複雜的選擇器、處理動態渲染、維護成本高
- ✅ **AIWebPilot 方案**: 自然語言描述提取需求、自動識別數據結構、零依賴輕量級

### ✨ 自研差異化亮點

1. **🚫 零依賴設計**: 僅使用 Python 標準庫，無需安裝任何第三方套件
2. **🧠 智能提取**: 基於自然語言查詢自動選擇最佳提取策略
3. **📊 多格式輸出**: 支援 JSON、CSV、Markdown、HTML、TXT、終端表格
4. **⚡ 智能緩存**: 自動緩存網頁內容，避免重複請求
5. **🖥️ 交互式 TUI**: 友好的終端使用者介面，非技術用戶也能輕鬆使用
6. **🔄 批量處理**: 支援 URL 列表批量處理，提升工作效率

---

## ✨ 核心特性

### 🌟 智能數據提取

| 提取類型 | 描述 | 範例 |
|---------|------|------|
| 📊 **表格提取** | 自動識別 HTML 表格並提取結構化數據 | 產品列表、價格表、排行榜 |
| 📋 **列表提取** | 提取無序/有序列表內容 | 導航選單、功能列表、標籤雲 |
| 📝 **文章提取** | 提取文章標題、正文、元數據 | 部落格文章、新聞內容 |
| 🛍️ **產品提取** | 提取產品資訊、價格、圖片 | 電商網站商品資訊 |
| 🔗 **鏈接提取** | 提取所有鏈接並分類 | 站內鏈接、外部鏈接 |
| 🖼️ **圖片提取** | 提取圖片 URL 和描述 | 圖庫、產品圖片 |

### 🎯 智能模式匹配

內建多種常用數據模式識別：

- 📧 **郵箱地址**: `user@example.com`
- 📞 **電話號碼**: `+1-555-123-4567`
- 🌐 **URL 鏈接**: `https://example.com`
- 💰 **價格資訊**: `$99.99`
- 📅 **日期格式**: `2024-01-15`

### 🖥️ 友好的終端介面

```
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║   🚀 AIWebPilot-CLI 交互式模式                               ║
║   輕量級終端AI網頁智能解析與數據提取引擎                      ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝

📋 主選單:

  1️⃣  提取單個網頁數據
  2️⃣  批量處理多個網頁
  3️⃣  查看網頁資訊
  4️⃣  查看歷史記錄
  5️⃣  配置設置

  0️⃣  退出
```

---

## 🚀 快速開始

### 📋 環境要求

- **Python**: 3.8 或更高版本
- **作業系統**: Windows / macOS / Linux
- **網路**: 可訪問目標網站

### 💾 安裝步驟

#### 方法一：通過 pip 安裝（推薦）

```bash
pip install aiwebpilot-cli
```

#### 方法二：從原始碼安裝

```bash
git clone https://github.com/gitstq/AIWebPilot-CLI.git
cd AIWebPilot-CLI
pip install -e .
```

#### 方法三：直接運行（無需安裝）

```bash
git clone https://github.com/gitstq/AIWebPilot-CLI.git
cd AIWebPilot-CLI
python -m aiwebpilot.cli --help
```

### 🎮 基本使用

#### 1️⃣ 提取單個網頁

```bash
# 基本提取（自動識別表格）
aiwebpilot extract https://example.com

# 指定提取類型
aiwebpilot extract https://example.com --type table

# 自然語言查詢提取
aiwebpilot extract https://example.com --query "提取所有產品價格"

# 保存為 CSV
aiwebpilot extract https://example.com -f csv -o output.csv

# 保存為 Markdown
aiwebpilot extract https://example.com -f markdown -o output.md
```

#### 2️⃣ 批量處理

```bash
# 創建 URL 列表檔案
cat > urls.txt << EOF
https://site1.com/page1
https://site1.com/page2
https://site2.com/page1
EOF

# 批量提取為 JSON
aiwebpilot batch urls.txt --format json -o ./output

# 批量提取為 CSV
aiwebpilot batch urls.txt --format csv -o ./output
```

#### 3️⃣ 查看網頁資訊

```bash
aiwebpilot info https://example.com
```

#### 4️⃣ 交互式模式

```bash
aiwebpilot interactive
# 或簡寫
aiwebpilot i
```

---

## 📖 詳細使用指南

### 🔍 提取類型說明

#### 自動模式 (auto)

AIWebPilot 會自動分析網頁結構，選擇最佳的提取策略：

```bash
aiwebpilot extract https://example.com --type auto
```

自動檢測優先級：
1. 表格數據（行數 > 3）
2. 列表數據（項目數 > 3）
3. 文章結構

#### 表格提取 (table)

專門用於提取 HTML 表格數據：

```bash
aiwebpilot extract https://example.com/products --type table -f csv
```

輸出範例：
```csv
Name,Price,Stock
Laptop,$999,15
Mouse,$29,100
Keyboard,$79,50
```

#### 列表提取 (list)

提取無序列表（`<ul>`）或有序列表（`<ol>`）：

```bash
aiwebpilot extract https://example.com/features --type list
```

#### 文章提取 (article)

提取部落格文章或新聞內容：

```bash
aiwebpilot extract https://example.com/blog/post --type article -f markdown
```

#### 產品提取 (product)

提取電商網站產品資訊：

```bash
aiwebpilot extract https://example.com/product/123 --type product
```

### 📝 輸出格式

| 格式 | 擴展名 | 適用場景 |
|------|--------|----------|
| JSON | `.json` | 數據交換、API 整合 |
| CSV | `.csv` | Excel 分析、數據處理 |
| Markdown | `.md` | 文件編寫、知識庫 |
| HTML | `.html` | 網頁展示、報告 |
| TXT | `.txt` | 純文字、日誌記錄 |
| Table | - | 終端直接查看 |

### 🔧 高級選項

```bash
# 禁用緩存
aiwebpilot extract https://example.com --no-cache

# 設置超時時間
aiwebpilot extract https://example.com --timeout 60

# 啟用詳細輸出
aiwebpilot extract https://example.com -v

# 批量處理時指定提取類型
aiwebpilot batch urls.txt --type table --format csv
```

---

## 💡 設計思路與迭代規劃

### 🏗️ 技術架構

```
AIWebPilot-CLI
├── 🌐 數據獲取層 (WebPilotEngine)
│   ├── HTTP/HTTPS 請求
│   ├── 智能緩存機制
│   └── 重試策略
├── 🔍 解析層 (HTMLStructureParser)
│   ├── HTML 結構解析
│   ├── 元數據提取
│   └── 內容分類
├── 🧠 提取層 (DataExtractor)
│   ├── 模式匹配引擎
│   ├── 智能類型識別
│   └── 自然語言查詢
└── 📊 輸出層 (OutputFormatter)
    ├── 多格式序列化
    └── 終端美化顯示
```

### 🎯 技術選型原因

1. **純標準庫實現**: 消除依賴地獄，確保在任何 Python 環境都能運行
2. **HTMLParser**: 輕量級解析，無需 BeautifulSoup 也能高效處理 HTML
3. **urllib**: 內建 HTTP 客戶端，支援 HTTPS 和自定義請求頭
4. **模組化設計**: 便於擴展和維護，每個組件可獨立測試

### 🗺️ 後續功能迭代計劃

#### v1.1.0 (近期)
- [ ] JavaScript 渲染支援（通過 Playwright/Selenium 可選整合）
- [ ] 代理伺服器支援
- [ ] 更多數據輸出格式（Excel、SQLite）
- [ ] 數據驗證和清洗功能

#### v1.2.0 (中期)
- [ ] AI API 整合（OpenAI/Claude/GLM）用於智能內容理解
- [ ] 可視化配置編輯器
- [ ] 定時任務和監控
- [ ] Webhook 通知

#### v2.0.0 (遠期)
- [ ] 分散式抓取叢集
- [ ] 即時數據流處理
- [ ] 機器學習模型自動優化提取策略
- [ ] 雲端託管服務

### 🤝 社區貢獻方向

我們歡迎以下類型的貢獻：

- 🐛 **Bug 修復**: 報告和修復問題
- ✨ **新功能**: 添加新的提取器或格式化器
- 📚 **文件**: 改進文件和範例
- 🌍 **國際化**: 添加更多語言支援
- 🧪 **測試**: 增加測試覆蓋率

---

## 📦 打包與部署指南

### 📋 作為 Python 套件使用

```python
from aiwebpilot.core.engine import WebPilotEngine
from aiwebpilot.core.extractor import DataExtractor
from aiwebpilot.core.formatter import OutputFormatter

# 初始化引擎
engine = WebPilotEngine()

# 獲取網頁
html, metadata = engine.fetch("https://example.com")

# 解析 HTML
parsed = engine.parse_html(html)

# 提取數據
extractor = DataExtractor()
result = extractor.extract_structured(parsed, 'table')

# 格式化輸出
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

構建和運行：

```bash
docker build -t aiwebpilot .
docker run aiwebpilot extract https://example.com
```

### 📥 可執行檔案打包

使用 PyInstaller 打包為獨立可執行檔案：

```bash
pip install pyinstaller
pyinstaller --onefile --name aiwebpilot aiwebpilot/cli.py
```

---

## 🤝 貢獻指南

### 📝 提交規範

我們使用 [Conventional Commits](https://www.conventionalcommits.org/) 規範：

- `feat: 新增功能`
- `fix: 修復問題`
- `docs: 文件更新`
- `refactor: 代碼重構`
- `test: 測試相關`
- `chore: 構建/工具相關`

### 🐛 報告問題

請使用 [GitHub Issues](https://github.com/gitstq/AIWebPilot-CLI/issues) 報告問題，並包含：

1. 問題描述
2. 復現步驟
3. 預期行為
4. 實際行為
5. 環境資訊（Python 版本、作業系統）

### 🔧 開發環境搭建

```bash
git clone https://github.com/gitstq/AIWebPilot-CLI.git
cd AIWebPilot-CLI

# 創建虛擬環境
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 安裝開發依賴
pip install -e .

# 運行測試
python -m unittest discover tests/
```

---

## 📄 開源協議

本項目採用 [MIT License](LICENSE) 開源協議。

```
MIT License

Copyright (c) 2025 AIWebPilot-CLI

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction...
```

---

## 🙏 致謝

- 靈感來源於 [browser-use/browser-use](https://github.com/browser-use/browser-use)
- 感謝 GitHub 開源社區的所有貢獻者
- 特別感謝 Python 標準庫的強大功能

---

<p align="center">
  Made with ❤️ by AI Agent<br>
  <a href="https://github.com/gitstq/AIWebPilot-CLI">⭐ Star us on GitHub</a>
</p>
