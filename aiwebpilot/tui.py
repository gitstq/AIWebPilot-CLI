"""
Interactive TUI (Terminal User Interface) for AIWebPilot-CLI
"""

import os
import sys
from typing import Optional, List, Dict, Any

from .core.engine import WebPilotEngine
from .core.extractor import DataExtractor
from .core.formatter import OutputFormatter


class InteractiveUI:
    """
    Interactive terminal user interface.
    Provides a menu-driven interface for non-technical users.
    """
    
    def __init__(self):
        self.engine = WebPilotEngine()
        self.extractor = DataExtractor()
        self.formatter = OutputFormatter()
        self.history = []
        self.running = True
    
    def clear_screen(self):
        """Clear terminal screen"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def print_header(self):
        """Print UI header"""
        print("╔" + "═"*58 + "╗")
        print("║" + " "*58 + "║")
        print("║" + "  🚀 AIWebPilot-CLI 交互式模式".center(54) + "║")
        print("║" + "  轻量级终端AI网页智能解析与数据提取引擎".center(50) + "║")
        print("║" + " "*58 + "║")
        print("╚" + "═"*58 + "╝")
        print()
    
    def print_menu(self):
        """Print main menu"""
        print("📋 主菜单:")
        print()
        print("  1️⃣  提取单个网页数据")
        print("  2️⃣  批量处理多个网页")
        print("  3️⃣  查看网页信息")
        print("  4️⃣  查看历史记录")
        print("  5️⃣  配置设置")
        print()
        print("  0️⃣  退出")
        print()
    
    def get_input(self, prompt: str, default: str = "") -> str:
        """Get user input with optional default value"""
        if default:
            full_prompt = f"{prompt} [{default}]: "
        else:
            full_prompt = f"{prompt}: "
        
        try:
            value = input(full_prompt).strip()
            return value if value else default
        except (EOFError, KeyboardInterrupt):
            return ""
    
    def get_choice(self, prompt: str, choices: List[str], default: str = "") -> str:
        """Get user choice from list"""
        print(f"\n{prompt}")
        for i, choice in enumerate(choices, 1):
            marker = "✓" if choice == default else " "
            print(f"  [{marker}] {i}. {choice}")
        
        while True:
            try:
                value = input(f"\n请选择 (1-{len(choices)}): ").strip()
                if not value and default:
                    return default
                
                idx = int(value) - 1
                if 0 <= idx < len(choices):
                    return choices[idx]
                else:
                    print("❌ 无效选择，请重试")
            except ValueError:
                print("❌ 请输入数字")
            except (EOFError, KeyboardInterrupt):
                return default
    
    def extract_single(self):
        """Handle single URL extraction"""
        self.clear_screen()
        self.print_header()
        print("🔍 模式: 提取单个网页数据\n")
        
        # Get URL
        url = self.get_input("请输入网页URL")
        if not url:
            print("❌ URL不能为空")
            self.wait_for_key()
            return
        
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
        
        # Get extraction type
        extract_types = ['auto', 'table', 'list', 'article', 'product']
        extract_type = self.get_choice(
            "选择提取类型:",
            extract_types,
            'auto'
        )
        
        # Get output format
        formats = ['table', 'json', 'csv', 'markdown', 'txt']
        output_format = self.get_choice(
            "选择输出格式:",
            formats,
            'table'
        )
        
        # Get output file
        save_to_file = self.get_input("是否保存到文件? (y/n)", "n").lower() == 'y'
        output_path = None
        if save_to_file:
            default_name = f"extracted.{output_format if output_format != 'table' else 'txt'}"
            output_path = self.get_input("输出文件路径", default_name)
        
        # Perform extraction
        print(f"\n🌐 正在获取网页: {url}")
        try:
            html, metadata = self.engine.fetch(url)
            print(f"✅ 获取成功!")
            
            parsed = self.engine.parse_html(html)
            result = self.extractor.extract_structured(parsed, extract_type)
            
            # Format and display
            output = self.formatter.format(result, output_format, output_path)
            
            if not output_path:
                print("\n" + "="*60)
                print(output)
                print("="*60)
            else:
                print(f"✅ 结果已保存至: {output_path}")
            
            # Add to history
            self.history.append({
                'url': url,
                'type': extract_type,
                'format': output_format,
                'success': True
            })
            
        except Exception as e:
            print(f"❌ 错误: {str(e)}")
            self.history.append({
                'url': url,
                'type': extract_type,
                'format': output_format,
                'success': False,
                'error': str(e)
            })
        
        self.wait_for_key()
    
    def extract_batch(self):
        """Handle batch URL extraction"""
        self.clear_screen()
        self.print_header()
        print("📁 模式: 批量处理多个网页\n")
        
        # Get input file
        input_file = self.get_input("请输入URL列表文件路径")
        if not input_file or not os.path.exists(input_file):
            print("❌ 文件不存在")
            self.wait_for_key()
            return
        
        # Read URLs
        with open(input_file, 'r', encoding='utf-8') as f:
            urls = [line.strip() for line in f if line.strip() and not line.startswith('#')]
        
        print(f"📝 读取到 {len(urls)} 个URL")
        
        # Get extraction settings
        extract_type = self.get_choice(
            "选择提取类型:",
            ['auto', 'table', 'list', 'article', 'product'],
            'auto'
        )
        
        output_format = self.get_choice(
            "选择输出格式:",
            ['json', 'csv', 'markdown'],
            'json'
        )
        
        output_dir = self.get_input("输出目录", "./output")
        os.makedirs(output_dir, exist_ok=True)
        
        # Process URLs
        print(f"\n开始批量处理...\n")
        success_count = 0
        fail_count = 0
        
        for i, url in enumerate(urls, 1):
            print(f"[{i}/{len(urls)}] {url}")
            try:
                if not url.startswith(('http://', 'https://')):
                    url = 'https://' + url
                
                html, _ = self.engine.fetch(url)
                parsed = self.engine.parse_html(html)
                result = self.extractor.extract_structured(parsed, extract_type)
                
                filename = f"result_{i:03d}.{output_format}"
                output_path = os.path.join(output_dir, filename)
                self.formatter.format(result, output_format, output_path)
                
                print(f"    ✅ 已保存: {filename}")
                success_count += 1
                
            except Exception as e:
                print(f"    ❌ 错误: {str(e)}")
                fail_count += 1
        
        print(f"\n✅ 批量处理完成!")
        print(f"   成功: {success_count}")
        print(f"   失败: {fail_count}")
        print(f"   输出目录: {output_dir}")
        
        self.wait_for_key()
    
    def show_info(self):
        """Show webpage info"""
        self.clear_screen()
        self.print_header()
        print("📊 模式: 查看网页信息\n")
        
        url = self.get_input("请输入网页URL")
        if not url:
            print("❌ URL不能为空")
            self.wait_for_key()
            return
        
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
        
        print(f"\n🌐 正在分析: {url}")
        try:
            html, metadata = self.engine.fetch(url)
            parsed = self.engine.parse_html(html)
            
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
            
            tables = parsed.get('tables', [])
            print(f"\n📊 表格数量: {len(tables)}")
            
            lists = parsed.get('lists', [])
            print(f"📋 列表数量: {len(lists)}")
            
            links = parsed.get('links', [])
            print(f"🔗 链接数量: {len(links)}")
            
            images = parsed.get('images', [])
            print(f"🖼️  图片数量: {len(images)}")
            
            print("\n" + "="*60)
            
        except Exception as e:
            print(f"❌ 错误: {str(e)}")
        
        self.wait_for_key()
    
    def show_history(self):
        """Show extraction history"""
        self.clear_screen()
        self.print_header()
        print("📜 历史记录\n")
        
        if not self.history:
            print("暂无历史记录")
        else:
            print(f"共 {len(self.history)} 条记录:\n")
            for i, record in enumerate(self.history[-20:], 1):  # Show last 20
                status = "✅" if record.get('success') else "❌"
                print(f"{i}. {status} {record['url']}")
                print(f"   类型: {record['type']}, 格式: {record['format']}")
                if record.get('error'):
                    print(f"   错误: {record['error']}")
                print()
        
        self.wait_for_key()
    
    def show_config(self):
        """Show and edit configuration"""
        self.clear_screen()
        self.print_header()
        print("⚙️  配置设置\n")
        
        config_dir = os.path.expanduser("~/.aiwebpilot")
        config_file = os.path.join(config_dir, "config.json")
        
        print(f"配置文件路径: {config_file}")
        print()
        
        # Load existing config
        config = {}
        if os.path.exists(config_file):
            import json
            with open(config_file, 'r', encoding='utf-8') as f:
                config = json.load(f)
        
        print("当前配置:")
        for key, value in config.items():
            if 'key' in key.lower():
                value = value[:8] + '...' if value else '未设置'
            print(f"  {key}: {value}")
        
        print("\n配置选项:")
        print("  1. 设置AI API密钥")
        print("  2. 设置AI API提供商")
        print("  3. 清除缓存")
        print("  0. 返回")
        
        choice = self.get_input("\n请选择")
        
        if choice == '1':
            api_key = self.get_input("请输入API密钥")
            if api_key:
                config['api_key'] = api_key
                print("✅ API密钥已设置")
        
        elif choice == '2':
            provider = self.get_choice(
                "选择API提供商:",
                ['openai', 'anthropic', 'glm', 'custom']
            )
            config['api_provider'] = provider
            print(f"✅ API提供商已设置为: {provider}")
        
        elif choice == '3':
            cache_dir = os.path.join(config_dir, "cache")
            if os.path.exists(cache_dir):
                import shutil
                shutil.rmtree(cache_dir)
                print("✅ 缓存已清除")
            else:
                print("📂 缓存目录不存在")
        
        # Save config
        os.makedirs(config_dir, exist_ok=True)
        import json
        with open(config_file, 'w', encoding='utf-8') as f:
            json.dump(config, f, indent=2)
        
        self.wait_for_key()
    
    def wait_for_key(self):
        """Wait for user to press a key"""
        print()
        try:
            input("按 Enter 键继续...")
        except (EOFError, KeyboardInterrupt):
            pass
    
    def run(self) -> int:
        """Run the interactive UI"""
        while self.running:
            self.clear_screen()
            self.print_header()
            self.print_menu()
            
            try:
                choice = self.get_input("请选择操作")
                
                if choice == '0':
                    self.running = False
                    print("\n👋 感谢使用 AIWebPilot-CLI!")
                
                elif choice == '1':
                    self.extract_single()
                
                elif choice == '2':
                    self.extract_batch()
                
                elif choice == '3':
                    self.show_info()
                
                elif choice == '4':
                    self.show_history()
                
                elif choice == '5':
                    self.show_config()
                
                else:
                    print("❌ 无效选择")
                    self.wait_for_key()
                    
            except KeyboardInterrupt:
                print("\n\n👋 感谢使用 AIWebPilot-CLI!")
                return 0
            except Exception as e:
                print(f"\n❌ 错误: {str(e)}")
                self.wait_for_key()
        
        return 0
