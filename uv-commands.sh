#!/bin/bash

echo "🔧 UV 常用命令速查"
echo "=================================="

# 同步依赖（根据 pyproject.toml）
echo "📦 同步依赖："
echo "  uv sync"

# 添加新包
echo ""
echo "➕ 添加包："
echo "  uv add <package-name>"
echo "  uv add --dev <dev-package-name>  # 开发依赖"

# 删除包
echo ""
echo "➖ 删除包："
echo "  uv remove <package-name>"

# 更新包
echo ""
echo "🔄 更新包："
echo "  uv lock --upgrade-package <package-name>"
echo "  uv lock --upgrade  # 更新所有包"

# 运行命令
echo ""
echo "▶️  运行命令："
echo "  uv run python script.py"
echo "  uv run jupyter lab"
echo "  uv run pytest"

# 查看已安装包
echo ""
echo "📋 查看包列表："
echo "  uv pip list"
echo "  uv tree  # 显示依赖树"

# Python 版本管理
echo ""
echo "🐍 Python 版本管理："
echo "  uv python list        # 列出可用版本"
echo "  uv python install 3.11 # 安装特定版本"
echo "  uv python pin 3.11    # 锁定项目 Python 版本"
