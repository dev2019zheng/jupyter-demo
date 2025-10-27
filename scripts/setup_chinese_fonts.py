"""
中文字体配置脚本
自动检测并配置系统可用的中文字体
"""

import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
from pathlib import Path
import platform


def get_available_chinese_fonts():
    """获取系统中可用的中文字体"""
    chinese_fonts = []
    
    # 常见中文字体名称
    font_names = [
        # macOS
        'Arial Unicode MS', 'PingFang SC', 'Heiti SC', 'STHeiti', 'STSong',
        # Windows
        'Microsoft YaHei', 'SimHei', 'SimSun', 'KaiTi', 'FangSong',
        # Linux
        'WenQuanYi Micro Hei', 'WenQuanYi Zen Hei', 'Noto Sans CJK SC',
        'Droid Sans Fallback',
    ]
    
    # 获取系统所有字体
    available_fonts = {f.name for f in fm.fontManager.ttflist}
    
    # 检查哪些中文字体可用
    for font in font_names:
        if font in available_fonts:
            chinese_fonts.append(font)
    
    return chinese_fonts


def configure_chinese_fonts():
    """配置 matplotlib 中文字体"""
    chinese_fonts = get_available_chinese_fonts()
    
    if not chinese_fonts:
        print("⚠️  警告: 未找到系统中文字体，尝试使用默认配置")
        chinese_fonts = ['sans-serif']
    
    # 设置字体
    plt.rcParams['font.sans-serif'] = chinese_fonts
    plt.rcParams['axes.unicode_minus'] = False  # 解决负号问题
    
    # 清除字体缓存
    fm._load_fontmanager(try_read_cache=False)
    
    print(f"✅ 中文字体配置完成")
    print(f"📝 使用字体: {chinese_fonts[0] if chinese_fonts else 'None'}")
    print(f"📋 可用中文字体列表: {', '.join(chinese_fonts[:5])}")
    
    return chinese_fonts


def test_chinese_display():
    """测试中文显示"""
    import numpy as np
    
    fig, ax = plt.subplots(figsize=(8, 6))
    
    x = np.linspace(0, 10, 100)
    y = np.sin(x)
    
    ax.plot(x, y, label='正弦曲线')
    ax.set_xlabel('横轴标签')
    ax.set_ylabel('纵轴标签')
    ax.set_title('中文显示测试 - 测试成功！')
    ax.legend()
    ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.show()
    
    print("✅ 中文显示测试完成")


if __name__ == '__main__':
    print(f"🖥️  操作系统: {platform.system()}")
    fonts = configure_chinese_fonts()
    test_chinese_display()