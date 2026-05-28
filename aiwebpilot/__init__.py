"""
AIWebPilot-CLI - 轻量级终端AI网页智能解析与数据提取引擎

Lightweight Terminal AI Webpage Intelligent Parsing & Data Extraction Engine
Zero Dependencies, AI-Powered, Multi-Format Output, TUI Dashboard

Author: AI Agent
Version: 1.0.0
License: MIT
"""

__version__ = "1.0.0"
__author__ = "AI Agent"
__license__ = "MIT"
__title__ = "AIWebPilot-CLI"
__description__ = "轻量级终端AI网页智能解析与数据提取引擎"

from .core.engine import WebPilotEngine
from .core.extractor import DataExtractor
from .core.formatter import OutputFormatter

__all__ = [
    "WebPilotEngine",
    "DataExtractor", 
    "OutputFormatter",
    "__version__",
]
