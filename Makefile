.PHONY: help install sync update clean run test format lint

# 默认目标
.DEFAULT_GOAL := help

help: ## 显示帮助信息
	@echo "📚 可用命令："
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-15s\033[0m %s\n", $$1, $$2}'

install: ## 安装所有依赖
	@echo "📦 安装依赖..."
	uv sync --all-extras

sync: ## 同步依赖
	@echo "🔄 同步依赖..."
	uv sync

update: ## 更新所有包
	@echo "⬆️  更新依赖..."
	uv lock --upgrade
	uv sync

clean: ## 清理临时文件
	@echo "🧹 清理项目..."
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name ".pytest_cache" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name ".ipynb_checkpoints" -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete
	rm -rf .coverage htmlcov/

run: ## 启动 Jupyter Lab
	@echo "🚀 启动 Jupyter Lab..."
	uv run jupyter lab

notebook: ## 启动 Jupyter Notebook
	@echo "📓 启动 Jupyter Notebook..."
	uv run jupyter notebook

test: ## 运行测试
	@echo "🧪 运行测试..."
	uv run pytest -v

format: ## 格式化代码
	@echo "✨ 格式化代码..."
	uv run black .

lint: ## 代码检查
	@echo "🔍 代码检查..."
	uv run pylint **/*.py

shell: ## 启动 IPython shell
	@echo "🐚 启动 IPython..."
	uv run ipython

tree: ## 显示依赖树
	@echo "🌲 依赖树："
	uv tree

list: ## 列出已安装包
	@echo "📋 已安装包："
	uv pip list
