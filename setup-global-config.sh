#!/bin/bash

echo "🔧 设置全局 matplotlib 中文配置"
echo "=================================="

# 运行配置脚本
uv run python scripts/create_matplotlibrc.py

# 清除缓存
echo ""
echo "🧹 清除字体缓存..."
rm -rf ~/.matplotlib/fontlist-*.json 2>/dev/null || true
rm -rf ~/.cache/matplotlib 2>/dev/null || true

echo ""
echo "✅ 全局配置完成！"
echo "📝 请重启 Jupyter 使配置生效"