#!/usr/bin/env python3
"""
AIWebPilot-CLI - Main command line interface
"""

import argparse
import sys
import os
import json
from typing import Optional, List

from .core.engine import WebPilotEngine
from .core.extractor import DataExtractor
from .core.formatter import OutputFormatter


def create_parser() -> argparse.ArgumentParser:
    """Create argument parser"""
    parser = argparse.ArgumentParser(
        prog='aiwebpilot',
        description='🚀 AIWebPilot-CLI - 轻量级终端AI网页智能解析与数据提取引擎',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
示例:
  %(prog)s extract https://example.com --format table
  %(prog)s extract https://example.com --query "提取所有表格数据" -o data.json
  %(prog)s batch urls.txt --format csv -o output/
  %(prog)s interactive
        '''
    )
    
    parser.add_argument(
        '--version', 
        action='version', 
        version='%(prog)s 1.0.0'
    )
    
    parser.add_argument(
        '-v', '--verbose',
        action='store_true',
        help='启用详细输出模式'
    )
    
    subparsers = parser.add_subparsers(dest='command', help='可用命令')
    
    # Extract command
    extract_parser = subparsers.add_parser(
        'extract', 
        help='从单个URL提取数据'
    )
    extract_parser.add_argument(
        'url',
        help='目标网页URL'
    )
    extract_parser.add_argument(
        '-q', '--query',
        help='自然语言查询描述 (例如: "提取所有表格数据", "获取文章标题")'
    )
    extract_parser.add_argument(
        '-t', '--type',
        choices=['auto', 'table', 'list', 'article', 'product'],
        default='auto',
        help='提取类型 (默认: auto)'
    )
    extract_parser.add_argument(
        '-f', '--format',
        choices=['json', 'csv', 'markdown', 'html', 'txt', 'table'],
        default='table',
        help='输出格式 (默认: table)'
    )
    extract_parser.add_argument(
        '-o', '--output',
        help='输出文件路径'
    )
    extract_parser.add_argument(
        '--no-cache',
        action='store_true',
        help='禁用缓存'
    )
    extract_parser.add_argument(
        '--timeout',
        type=int,
        default=30,
        help='请求超时时间(秒) (默认: 30)'
    )
    
    # Batch command
    batch_parser = subparsers.add_parser(
        'batch',
        help='批量处理多个URL'
    )
    batch_parser.add_argument(
        'input_file',
        help='包含URL列表的文件路径 (每行一个URL)'
    )
    batch_parser.add_argument(
        '-t', '--type',
        choices=['auto', 'table', 'list', 'article', 'product'],
        default='auto',
        help='提取类型 (默认: auto)'
    )
    batch_parser.add_argument(
        '-f', '--format',
        choices=['json', 'csv', 'markdown', 'html', 'txt'],
        default='json',
        help='输出格式 (默认: json)'
    )
    batch_parser.add_argument(
        '-o', '--output-dir',
        default='./output',
        help='输出目录 (默认: ./output)'
    )
    batch_parser.add_argument(
        '--no-cache',
        action='store_true',
        help='禁用缓存'
    )
    
    # Interactive command
    interactive_parser = subparsers.add_parser(
        'interactive',
        aliases=['i'],
        help='启动交互式TUI模式'
    )
    
    # Config command
    config_parser = subparsers.add_parser(
        'config',
        help='配置管理'
    )
    config_parser.add_argument(
        '--set-api-key',
        metavar='KEY',
        help='设置AI API密钥'
    )
    config_parser.add_argument(
        '--set-api-provider',
        choices=['openai', 'anthropic', 'glm', 'custom'],
        help='设置AI API提供商'
    )
    config_parser.add_argument(
        '--show',
        action='store_true',
        help='显示当前配置'
    )
    
    # Info command
    info_parser = subparsers.add_parser(
        'info',
        help='显示网页信息'
    )
    info_parser.add_argument(
        'url',
        help='目标网页URL'
    )
    
    return parser


def print_banner():
    """Print welcome banner"""
    banner = '''
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║   🚀 AIWebPilot-CLI v1.0.0                                   ║
║   轻量级终端AI网页智能解析与数据提取引擎                      ║
║                                                              ║
║   Lightweight Terminal AI Webpage Intelligent Parsing        ║
║   & Data Extraction Engine                                   ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
    '''
    print(banner)


def handle_extract(args) -> int:
    """Handle extract command"""
    try:
        print(f"🌐 正在获取网页: {args.url}")
        
        # Initialize engine
        engine = WebPilotEngine(
            timeout=args.timeout,
            use_cache=not args.no_cache
        )
        
        # Fetch and parse
        html, metadata = engine.fetch(args.url)
        print(f"✅ 获取成功 (来源: {metadata['source']})")
        
        parsed = engine.parse_html(html)
        
        # Extract data
        extractor = DataExtractor()
        
        if args.query:
            print(f"🔍 智能提取: {args.query}")
            result = extractor.smart_extract(parsed, args.query)
        else:
            print(f"🔍 提取类型: {args.type}")
            result = extractor.extract_structured(parsed, args.type)
        
        # Format output
        formatter = OutputFormatter()
        output = formatter.format(result, args.format, args.output)
        
        # Print or save output
        if args.output:
            print(f"💾 结果已保存至: {args.output}")
        else:
            print("\n" + "="*60)
            print(output)
            print("="*60)
        
        # Print summary
        if isinstance(result, dict) and 'data' in result:
            data = result['data']
            if isinstance(data, dict):
                if 'row_count' in data:
                    print(f"📊 提取到 {data['row_count']} 行数据")
                elif 'items' in data:
                    print(f"📋 提取到 {len(data['items'])} 个列表项")
        
        return 0
        
    except Exception as e:
        print(f"❌ 错误: {str(e)}", file=sys.stderr)
        return 1


def handle_batch(args) -> int:
    """Handle batch command"""
    try:
        # Read URLs from file
        with open(args.input_file, 'r', encoding='utf-8') as f:
            urls = [line.strip() for line in f if line.strip() and not line.startswith('#')]
        
        print(f"📁 批量处理模式")
        print(f"📝 读取到 {len(urls)} 个URL")
        print(f"📂 输出目录: {args.output_dir}")
        print()
        
        # Create output directory
        os.makedirs(args.output_dir, exist_ok=True)
        
        # Initialize components
        engine = WebPilotEngine(use_cache=not args.no_cache)
        extractor = DataExtractor()
        formatter = OutputFormatter()
        
        # Process each URL
        results = []
        for i, url in enumerate(urls, 1):
            print(f"[{i}/{len(urls)}] 🌐 {url}")
            
            try:
                html, metadata = engine.fetch(url)
                parsed = engine.parse_html(html)
                result = extractor.extract_structured(parsed, args.type)
                
                results.append({
                    'url': url,
                    'success': True,
                    'data': result
                })
                
                # Save individual result
                filename = f"result_{i:03d}.{args.format}"
                output_path = os.path.join(args.output_dir, filename)
                formatter.format(result, args.format, output_path)
                print(f"    ✅ 已保存: {filename}")
                
            except Exception as e:
                results.append({
                    'url': url,
                    'success': False,
                    'error': str(e)
                })
                print(f"    ❌ 错误: {str(e)}")
        
        # Save summary
        summary_path = os.path.join(args.output_dir, 'summary.json')
        with open(summary_path, 'w', encoding='utf-8') as f:
            json.dump({
                'total': len(urls),
                'successful': sum(1 for r in results if r['success']),
                'failed': sum(1 for r in results if not r['success']),
                'results': results
            }, f, indent=2, ensure_ascii=False)
        
        print()
        print(f"✅ 批量处理完成!")
        print(f"   成功: {sum(1 for r in results if r['success'])}")
        print(f"   失败: {sum(1 for r in results if not r['success'])}")
        print(f"   汇总: {summary_path}")
        
        return 0
        
    except Exception as e:
        print(f"❌ 错误: {str(e)}", file=sys.stderr)
        return 1


def handle_interactive(args) -> int:
    """Handle interactive command"""
    try:
        from .tui import InteractiveUI
        ui = InteractiveUI()
        return ui.run()
    except ImportError:
        print("❌ TUI模式需要额外的依赖，请使用命令行模式")
        return 1


def handle_config(args) -> int:
    """Handle config command"""
    config_dir = os.path.expanduser("~/.aiwebpilot")
    config_file = os.path.join(config_dir, "config.json")
    
    # Ensure config directory exists
    os.makedirs(config_dir, exist_ok=True)
    
    # Load existing config
    config = {}
    if os.path.exists(config_file):
        with open(config_file, 'r', encoding='utf-8') as f:
            config = json.load(f)
    
    if args.set_api_key:
        config['api_key'] = args.set_api_key
        print("✅ API密钥已设置")
    
    if args.set_api_provider:
        config['api_provider'] = args.set_api_provider
        print(f"✅ API提供商已设置为: {args.set_api_provider}")
    
    # Save config
    with open(config_file, 'w', encoding='utf-8') as f:
        json.dump(config, f, indent=2)
    
    if args.show or not (args.set_api_key or args.set_api_provider):
        print("📋 当前配置:")
        print(f"   配置文件: {config_file}")
        for key, value in config.items():
            if 'key' in key.lower():
                value = value[:8] + '...' if value else '未设置'
            print(f"   {key}: {value}")
    
    return 0


def handle_info(args) -> int:
    """Handle info command"""
    try:
        print(f"🌐 正在分析网页: {args.url}")
        
        engine = WebPilotEngine()
        html, metadata = engine.fetch(args.url)
        parsed = engine.parse_html(html)
        
        print("\n" + "="*60)
        print("📄 网页信息")
        print("="*60)
        
        print(f"\n📝 标题: {parsed.get('title', 'N/A')}")
        
        meta = parsed.get('meta', {})
        if meta.get('description'):
            print(f"📋 描述: {meta['description'][:100]}...")
        
        headings = parsed.get('headings', [])
        print(f"\n📌 标题结构 ({len(headings)} 个):")
        for h in headings[:10]:
            indent = "  " * (h['level'] - 1)
            print(f"{indent}H{h['level']}: {h['text'][:50]}")
        if len(headings) > 10:
            print(f"  ... 还有 {len(headings) - 10} 个标题")
        
        tables = parsed.get('tables', [])
        print(f"\n📊 表格数量: {len(tables)}")
        for i, table in enumerate(tables[:3], 1):
            rows = len(table.get('rows', []))
            cols = len(table.get('headers', []))
            print(f"  表格 {i}: {rows} 行 x {cols} 列")
        
        lists = parsed.get('lists', [])
        print(f"\n📋 列表数量: {len(lists)}")
        
        links = parsed.get('links', [])
        print(f"🔗 链接数量: {len(links)}")
        
        images = parsed.get('images', [])
        print(f"🖼️  图片数量: {len(images)}")
        
        print("\n" + "="*60)
        
        return 0
        
    except Exception as e:
        print(f"❌ 错误: {str(e)}", file=sys.stderr)
        return 1


def main(args: Optional[List[str]] = None) -> int:
    """Main entry point"""
    parser = create_parser()
    parsed_args = parser.parse_args(args)
    
    if not parsed_args.command:
        print_banner()
        parser.print_help()
        return 0
    
    # Route to appropriate handler
    handlers = {
        'extract': handle_extract,
        'batch': handle_batch,
        'interactive': handle_interactive,
        'i': handle_interactive,
        'config': handle_config,
        'info': handle_info,
    }
    
    handler = handlers.get(parsed_args.command)
    if handler:
        return handler(parsed_args)
    else:
        print(f"❌ 未知命令: {parsed_args.command}")
        return 1


if __name__ == '__main__':
    sys.exit(main())
