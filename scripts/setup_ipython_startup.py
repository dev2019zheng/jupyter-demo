#!/usr/bin/env python3
"""
配置 IPython/Jupyter 自动启动脚本
每次启动 Jupyter 时自动加载中文配置
"""

from pathlib import Path
import platform


def create_startup_script():
    """创建 IPython 启动脚本"""
    
    # IPython 配置目录
    ipython_dir = Path.home() / '.ipython'
    profile_dir = ipython_dir / 'profile_default'
    startup_dir = profile_dir / 'startup'
    
    # 创建目录
    startup_dir.mkdir(parents=True, exist_ok=True)
    
    # 启动脚本路径
    startup_file = startup_dir / '00-chinese-fonts.py'
    
    # 根据系统选择字体
    system = platform.system()
    if system == 'Darwin':
        fonts = "['Arial Unicode MS', 'PingFang SC', 'Heiti SC']"
    elif system == 'Windows':
        fonts = "['Microsoft YaHei', 'SimHei', 'KaiTi']"
    else:
        fonts = "['WenQuanYi Micro Hei', 'Noto Sans CJK SC']"
    
    # 启动脚本内容
    script_content = f'''"""
IPython/Jupyter 自动启动脚本
自动配置中文字体支持
"""

import warnings
warnings.filterwarnings('ignore', category=UserWarning, module='matplotlib')

try:
    import matplotlib.pyplot as plt
    
    # 配置中文字体
    plt.rcParams['font.sans-serif'] = {fonts}
    plt.rcParams['axes.unicode_minus'] = False
    plt.rcParams['figure.dpi'] = 100
    
    print("✅ 中文字体已自动配置")
    
except ImportError:
    pass  # matplotlib 未安装时忽略
'''
    
    # 写入文件
    startup_file.write_text(script_content, encoding='utf-8')
    
    print(f"✅ IPython 启动脚本创建成功")
    print(f"📁 位置: {startup_file}")
    print(f"\n📝 内容:\n{script_content}")
    print("\n" + "="*60)
    print("🎉 完成！现在每次启动 Jupyter 都会自动配置中文")
    print("="*60)
    print("\n💡 测试:")
    print("  1. 重启 Jupyter")
    print("  2. 新建 Notebook")
    print("  3. 直接使用 plt.title('中文') 即可")
    
    return startup_file


if __name__ == '__main__':
    create_startup_script()