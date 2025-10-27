#!/bin/bash

echo "🚀 Jupyter Notebook UV 项目快速启动"
echo "===================================="

# 检查 UV 是否安装
if ! command -v uv &> /dev/null; then
    echo "❌ UV 未安装，正在安装..."
    curl -LsSf https://astral.sh/uv/install.sh | sh
    export PATH="$HOME/.cargo/bin:$PATH"
fi

echo "✅ UV 版本: $(uv --version)"

# 检查虚拟环境
if [ ! -d ".venv" ]; then
    echo "📦 创建虚拟环境..."
    uv venv
fi

# 激活虚拟环境
echo "🔌 激活虚拟环境..."
source .venv/bin/activate

# 同步依赖
echo "🔄 同步依赖..."
uv sync

# 打开 VSCode
echo "🎯 启动 VSCode..."
code .

echo ""
echo "✅ 启动完成！"
echo ""
echo "📝 下一步："
echo "  1. 在 VSCode 中打开 notebooks/example-notebook.ipynb"
echo "  2. 选择内核（.venv 中的 Python）"
echo "  3. 开始运行单元格"
echo ""
echo "🔧 常用命令："
echo "  make run       - 启动 Jupyter Lab"
echo "  make notebook  - 启动 Jupyter Notebook"
echo "  make update    - 更新所有依赖"
echo "  make help      - 查看所有命令"
