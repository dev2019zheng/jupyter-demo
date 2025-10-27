# 🚀 Jupyter Notebook UV 项目

使用 **UV**（超快的 Python 包管理器）管理的现代化 Jupyter Notebook 数据分析环境。

## ⚡ 为什么选择 UV?

- **速度快**: 比 pip 快 10-100 倍
- **可靠**: 确定性的依赖解析
- **简单**: 统一的工具链
- **现代**: 符合最新 Python 标准

## 📋 前置要求

- Python 3.11+
- UV (自动安装)
- VSCode (推荐)

## 🚀 快速开始

### 方法 1: 使用快速启动脚本

```bash
chmod +x quick-start-uv.sh
./quick-start-uv.sh
```

### 方法 2: 手动设置

```bash
# 1. 安装 UV
curl -LsSf https://astral.sh/uv/install.sh | sh

# 2. 创建虚拟环境
uv venv

# 3. 激活虚拟环境
source .venv/bin/activate  # macOS/Linux
.venv\Scripts\activate     # Windows

# 4. 安装依赖
uv sync

# 5. 启动 Jupyter Lab
uv run jupyter lab
```

### 方法 3: 使用 Makefile

```bash
make install  # 安装依赖
make run      # 启动 Jupyter Lab
```

## 📁 项目结构

```
jupyter-notebook-uv-project/
├── .venv/                  # UV 虚拟环境
├── .vscode/                # VSCode 配置
│   ├── settings.json       # 编辑器设置
│   └── tasks.json          # 任务配置
├── notebooks/              # Jupyter Notebook 文件
│   └── example-notebook.ipynb
├── data/                   # 数据文件
├── output/                 # 输出结果
├── scripts/                # Python 脚本
├── pyproject.toml          # 项目配置（UV）
├── uv.lock                 # 锁定文件
├── Makefile                # 命令快捷方式
├── .env.example            # 环境变量示例
└── README.md               # 项目文档
```

## 🔧 UV 常用命令

### 依赖管理

```bash
# 添加依赖
uv add <package-name>
uv add --dev <package-name>  # 开发依赖

# 删除依赖
uv remove <package-name>

# 同步依赖
uv sync

# 更新依赖
uv lock --upgrade
```

### 运行命令

```bash
# 运行 Python 脚本
uv run python script.py

# 启动 Jupyter Lab
uv run jupyter lab

# 启动 Jupyter Notebook
uv run jupyter notebook

# 运行测试
uv run pytest
```

### Python 版本管理

```bash
# 列出可用版本
uv python list

# 安装特定版本
uv python install 3.11

# 锁定项目版本
uv python pin 3.11
```

## 🎯 Makefile 命令

| 命令 | 说明 |
|------|------|
| `make help` | 显示所有可用命令 |
| `make install` | 安装所有依赖 |
| `make sync` | 同步依赖 |
| `make update` | 更新所有包 |
| `make run` | 启动 Jupyter Lab |
| `make notebook` | 启动 Jupyter Notebook |
| `make test` | 运行测试 |
| `make format` | 格式化代码 |
| `make lint` | 代码检查 |
| `make clean` | 清理临时文件 |
| `make tree` | 显示依赖树 |

## 📊 VSCode 使用

### 快捷键

| 快捷键 | 功能 |
|--------|------|
| `Shift + Enter` | 运行并移至下一单元格 |
| `Ctrl + Enter` | 运行当前单元格 |
| `Alt + Enter` | 运行并插入新单元格 |
| `A` / `B` | 上方/下方插入单元格 |
| `DD` | 删除单元格 |
| `M` / `Y` | Markdown/代码模式 |

### 任务运行

使用 `Ctrl + Shift + P` 打开命令面板，输入 "Tasks: Run Task"：
- UV: Sync Dependencies
- UV: Run Jupyter Lab
- UV: Update All Packages
- UV: Show Dependency Tree

## 🔍 依赖说明

### 核心依赖
- `jupyter` - Jupyter 元包
- `jupyterlab` - 现代 Web 界面
- `ipykernel` - Jupyter 内核

### 数据科学库
- `numpy` - 数值计算
- `pandas` - 数据分析
- `matplotlib` - 基础绘图
- `seaborn` - 统计可视化
- `scikit-learn` - 机器学习
- `plotly` - 交互式图表

### 开发工具（可选）
- `black` - 代码格式化
- `pylint` - 代码检查
- `pytest` - 测试框架
- `ipython` - 增强 Shell

## 🌟 最佳实践

1. **使用 UV 管理依赖**: 所有包操作都通过 `uv add` / `uv remove`
2. **提交锁定文件**: 将 `uv.lock` 加入版本控制
3. **定期更新**: `make update` 保持依赖最新
4. **代码格式化**: `make format` 保持代码整洁
5. **清理缓存**: `make clean` 清理临时文件

## 🐛 常见问题

### UV 命令未找到
```bash
export PATH="$HOME/.cargo/bin:$PATH"
source ~/.bashrc  # 或 ~/.zshrc
```

### 内核未找到
```bash
uv run python -m ipykernel install --user --name=.venv
```

### 依赖冲突
```bash
uv lock --upgrade
uv sync --reinstall
```

## 📚 资源链接

- [UV 官方文档](https://docs.astral.sh/uv/)
- [Jupyter 文档](https://jupyter.org/documentation)
- [Python 包索引](https://pypi.org/)

## 📝 许可证

MIT License

## 👤 作者

dev2019zheng

---

**Happy Coding! 🎉**

