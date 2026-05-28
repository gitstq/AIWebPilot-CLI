#!/usr/bin/env python3
"""
AIWebPilot-CLI 使用示例
"""

from aiwebpilot.core.engine import WebPilotEngine
from aiwebpilot.core.extractor import DataExtractor
from aiwebpilot.core.formatter import OutputFormatter


def basic_extraction_example():
    """基本提取示例"""
    print("="*60)
    print("示例 1: 基本网页数据提取")
    print("="*60)
    
    # 初始化引擎
    engine = WebPilotEngine()
    
    # 获取并解析网页
    url = "https://httpbin.org/html"
    print(f"\n正在获取: {url}")
    
    try:
        html, metadata = engine.fetch(url)
        print(f"✅ 获取成功! (来源: {metadata['source']})")
        
        # 解析HTML
        parsed = engine.parse_html(html)
        print(f"\n📄 页面标题: {parsed.get('title', 'N/A')}")
        print(f"📌 标题数量: {len(parsed.get('headings', []))}")
        print(f"📊 表格数量: {len(parsed.get('tables', []))}")
        print(f"🔗 链接数量: {len(parsed.get('links', []))}")
        
    except Exception as e:
        print(f"❌ 错误: {e}")


def table_extraction_example():
    """表格提取示例"""
    print("\n" + "="*60)
    print("示例 2: 表格数据提取")
    print("="*60)
    
    engine = WebPilotEngine()
    extractor = DataExtractor()
    formatter = OutputFormatter()
    
    # 示例HTML包含表格
    sample_html = """
    <html>
    <head><title>Product List</title></head>
    <body>
        <h1>Products</h1>
        <table>
            <tr><th>Name</th><th>Price</th><th>Stock</th></tr>
            <tr><td>Laptop</td><td>$999</td><td>15</td></tr>
            <tr><td>Mouse</td><td>$29</td><td>100</td></tr>
            <tr><td>Keyboard</td><td>$79</td><td>50</td></tr>
        </table>
    </body>
    </html>
    """
    
    parsed = engine.parse_html(sample_html)
    
    # 提取表格
    tables = extractor.extract_tables(parsed)
    
    if tables:
        print(f"\n📊 找到 {len(tables)} 个表格")
        table = tables[0]
        
        # 格式化为不同格式
        print("\n📋 CSV 格式:")
        csv_output = formatter.format({'type': 'table', 'data': table}, 'csv')
        print(csv_output)
        
        print("\n📋 Markdown 格式:")
        md_output = formatter.format({'type': 'table', 'data': table}, 'markdown')
        print(md_output)
        
        print("\n📋 终端表格格式:")
        table_output = formatter.format({'type': 'table', 'data': table}, 'table')
        print(table_output)


def smart_extraction_example():
    """智能提取示例"""
    print("\n" + "="*60)
    print("示例 3: 智能提取")
    print("="*60)
    
    engine = WebPilotEngine()
    extractor = DataExtractor()
    
    sample_html = """
    <html>
    <head>
        <title>Company Contact</title>
        <meta name="description" content="Contact us for more information">
    </head>
    <body>
        <h1>Contact Us</h1>
        <p>Email: support@example.com</p>
        <p>Phone: +1-555-123-4567</p>
        <p>Website: https://example.com</p>
        <ul>
            <li>Office Hours: 9AM - 5PM</li>
            <li>Location: New York, NY</li>
        </ul>
    </body>
    </html>
    """
    
    parsed = engine.parse_html(sample_html)
    
    # 智能提取 - 根据查询自动选择提取策略
    queries = [
        "提取所有联系方式",
        "获取列表数据",
        "提取文章信息"
    ]
    
    for query in queries:
        print(f"\n🔍 查询: {query}")
        result = extractor.smart_extract(parsed, query)
        print(f"📋 提取类型: {result['type']}")
        print(f"📊 数据: {result['data']}")


def pattern_extraction_example():
    """模式提取示例"""
    print("\n" + "="*60)
    print("示例 4: 模式匹配提取")
    print("="*60)
    
    extractor = DataExtractor()
    
    sample_text = """
    Contact Information:
    Email: john.doe@example.com, jane.smith@company.org
    Phone: +1-555-123-4567, (555) 987-6543
    Website: https://example.com, http://test.site.org
    Prices: $99.99, $1,299.00, $50
    """
    
    patterns = ['email', 'phone', 'url', 'price']
    
    for pattern in patterns:
        matches = extractor.extract_by_pattern(sample_text, pattern)
        print(f"\n📌 {pattern.upper()} 匹配结果:")
        for match in matches:
            print(f"   - {match}")


def batch_processing_example():
    """批量处理示例"""
    print("\n" + "="*60)
    print("示例 5: 批量处理")
    print("="*60)
    
    # 模拟多个URL
    urls = [
        "https://httpbin.org/html",
        "https://httpbin.org/forms/post",
    ]
    
    engine = WebPilotEngine()
    extractor = DataExtractor()
    
    print(f"\n📁 批量处理 {len(urls)} 个URL\n")
    
    for i, url in enumerate(urls, 1):
        print(f"[{i}/{len(urls)}] 处理: {url}")
        try:
            html, metadata = engine.fetch(url)
            parsed = engine.parse_html(html)
            
            # 自动提取
            result = extractor.extract_structured(parsed, 'auto')
            print(f"    ✅ 类型: {result['type']}")
            
        except Exception as e:
            print(f"    ❌ 错误: {e}")


if __name__ == '__main__':
    print("\n" + "🚀 AIWebPilot-CLI 使用示例".center(60))
    print("="*60)
    
    # 运行所有示例
    basic_extraction_example()
    table_extraction_example()
    smart_extraction_example()
    pattern_extraction_example()
    batch_processing_example()
    
    print("\n" + "="*60)
    print("✅ 所有示例运行完成!")
    print("="*60)
