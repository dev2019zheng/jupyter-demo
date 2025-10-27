#!/bin/bash

echo "🔧 快速修复中文显示问题"
echo "=================================="

# 1. 检查系统字体
echo "📝 检查系统中文字体..."
if [[ "$OSTYPE" == "darwin"* ]]; then
    echo "macOS 系统"
    fc-list :lang=zh-cn | head -5
elif [[ "$OSTYPE" == "linux-gnu"* ]]; then
    echo "Linux 系统"
    fc-list :lang=zh-cn | head -5
else
    echo "Windows 系统"
fi

# 2. 清除 matplotlib 缓存
echo ""
echo "🧹 清除 matplotlib 缓存..."
rm -rf ~/.matplotlib
rm -rf ~/.cache/matplotlib

# 3. 重新运行 Python 配置
echo ""
echo "🐍 配置 Python 字体..."
uv run python scripts/setup_chinese_fonts.py

echo ""
echo "✅ 修复完成！请重新运行 notebook"
