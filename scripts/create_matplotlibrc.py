#!/usr/bin/env python3
"""
创建全局 matplotlib 配置文件
运行一次即可永久生效
"""

import matplotlib as mpl
from pathlib import Path
import platform
import shutil


def create_matplotlibrc():
    """创建 matplotlib 配置文件"""
    
    # 获取 matplotlib 配置目录
    config_dir = Path(mpl.get_configdir())
    config_file = config_dir / 'matplotlibrc'
    
    print(f"📁 配置目录: {config_dir}")
    print(f"📄 配置文件: {config_file}")
    
    # 备份原配置（如果存在）
    if config_file.exists():
        backup_file = config_dir / 'matplotlibrc.backup'
        shutil.copy(config_file, backup_file)
        print(f"✅ 已备份原配置到: {backup_file}")
    
    # 根据操作系统选择字体
    system = platform.system()
    if system == 'Darwin':
        fonts = 'Arial Unicode MS, PingFang SC, Heiti SC, STHeiti'
    elif system == 'Windows':
        fonts = 'Microsoft YaHei, SimHei, KaiTi, SimSun'
    else:  # Linux
        fonts = 'WenQuanYi Micro Hei, Noto Sans CJK SC, DejaVu Sans'
    
    # 创建配置内容
    config_content = f"""# Matplotlib 全局配置
# 自动生成于 {platform.node()} ({system})
# 配置中文字体支持

### 字体设置
font.family         : sans-serif
font.sans-serif     : {fonts}
font.size           : 10

### 中文支持
axes.unicode_minus  : False

### 图形质量
figure.dpi          : 100
savefig.dpi         : 150
figure.autolayout   : True

### 网格和样式
axes.grid           : True
grid.alpha          : 0.3
axes.facecolor      : white
axes.edgecolor      : black
axes.linewidth      : 1.0

### 颜色
axes.prop_cycle     : cycler('color', ['1f77b4', 'ff7f0e', '2ca02c', 'd62728', '9467bd', '8c564b', 'e377c2', '7f7f7f', 'bcbd22', '17becf'])

### 图例
legend.frameon      : True
legend.framealpha   : 0.8
legend.fancybox     : True

### 保存设置
savefig.bbox        : tight
savefig.pad_inches  : 0.1
"""
    
    # 写入配置文件
    config_dir.mkdir(parents=True, exist_ok=True)
    config_file.write_text(config_content, encoding='utf-8')
    
    print(f"\n✅ 配置文件创建成功！")
    print(f"\n📝 配置内容:\n")
    print(config_content)
    print("\n" + "="*60)
    print("🎉 完成！现在所有 matplotlib 图表都会自动支持中文")
    print("="*60)
    print("\n💡 提示:")
    print("  - 重启 Python/Jupyter 后生效")
    print("  - 如需恢复默认配置，删除配置文件即可")
    print(f"  - 配置文件位置: {config_file}")
    
    return config_file


if __name__ == '__main__':
    create_matplotlibrc()