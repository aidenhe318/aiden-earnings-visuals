"""统一绘图风格 —— Aiden的企业财务可视化分析
色板与版式逆向自 How They Make Money 的实际图表（Fiscal.ai 风格）。
用法:
    from style import apply_style, PALETTE, BRAND, source_note
"""
import matplotlib as mpl
import matplotlib.pyplot as plt

# Fiscal.ai 风格精确色板
PALETTE = [
    "#76B900",  # 系列1：NVIDIA 绿（公司主序列）
    "#222222",  # 系列2：近黑
    "#F2405D",  # 系列3：亮红（下跌/警示）
    "#3B9AD5",  # 系列4：亮蓝
    "#F58220",  # 系列5：橙色
    "#B8E62E",  # 系列6：黄绿
]

COLORS = {
    "up": PALETTE[0],
    "neutral": PALETTE[1],
    "down": PALETTE[2],
    "blue": PALETTE[3],
    "orange": PALETTE[4],
    "bg": "#FAFAFA",
    "axis": "#999999",
    "grid": "#E6E6E6",
    "text": "#333333",
    "source": "#888888",
}

BRAND = "AIDEN 企业财务可视化分析"


def apply_style():
    """应用全局样式，返回 plt。"""
    mpl.rcParams.update({
        "font.family": ["Inter", "Helvetica", "Arial", "sans-serif"],
        "font.size": 11,
        "axes.edgecolor": COLORS["axis"],
        "axes.labelcolor": COLORS["text"],
        "text.color": COLORS["text"],
        "xtick.color": COLORS["text"],
        "ytick.color": COLORS["text"],
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.grid": True,
        "grid.axis": "y",
        "grid.color": COLORS["grid"],
        "grid.linewidth": 0.8,
        "axes.facecolor": COLORS["bg"],
        "figure.facecolor": COLORS["bg"],
        "figure.dpi": 150,
    })
    return plt


def conclusion_title(ax, text):
    """图标题 = 加粗结论句，左对齐。"""
    ax.set_title(text, loc="left", fontweight="bold", fontsize=13, pad=12)


def brand_footer(fig, source="公司财报", powered_by=None):
    """每张图固定三件套：左下署名 / 右下来源伙伴 / 下方居中 Source 标注。"""
    fig.text(0.01, 0.01, BRAND, fontsize=9, fontweight="bold",
             color=COLORS["text"], ha="left")
    if powered_by:
        fig.text(0.99, 0.01, f"Powered by {powered_by}", fontsize=8,
                 color=COLORS["source"], ha="right")
    fig.text(0.5, -0.02, f"Source: {source}", fontsize=9,
             style="italic", color=COLORS["source"], ha="center")


def end_label(ax, x, y, text, color):
    """Fiscal.ai 标志性样式：曲线末端的彩色圆角数值标签。"""
    ax.annotate(text, xy=(x, y), xytext=(6, 0), textcoords="offset points",
                fontsize=9, fontweight="bold", color="white",
                bbox=dict(boxstyle="round,pad=0.3", fc=color, ec="none"),
                va="center")


def beat_miss_marker(ax, x, y, amount):
    """在对应季度标注 beat(▲绿) / miss(▼红) 金额。"""
    color = COLORS["up"] if amount >= 0 else COLORS["down"]
    symbol = "▲" if amount >= 0 else "▼"
    ax.annotate(f"{symbol} ${abs(amount):.1f}B", xy=(x, y),
                xytext=(0, 8), textcoords="offset points",
                ha="center", fontsize=8, color=color, fontweight="bold")
