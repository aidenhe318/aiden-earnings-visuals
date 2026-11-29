"""六图体检清单的 matplotlib 实现 —— Aiden的企业财务可视化分析
每张图遵循三件套：结论式标题 + Trend/Callout/Highlight 批注 + 署名与来源。
"""
from style import apply_style, COLORS, PALETTE, conclusion_title, brand_footer, end_label

plt = apply_style()


def chart1_revenue_growth(quarters, segments, source="公司财报"):
    """图1 收入增长（燃料）：分部堆叠柱 + 合计与增速标注。
    segments: {业务名: [各季度收入]}"""
    fig, ax = plt.subplots(figsize=(9, 5.2))
    bottom = [0.0] * len(quarters)
    for i, (name, vals) in enumerate(segments.items()):
        ax.bar(quarters, vals, bottom=bottom, label=name,
               color=PALETTE[i % len(PALETTE)])
        bottom = [b + v for b, v in zip(bottom, vals)]
    for x, t in zip(quarters, bottom):
        ax.text(x, t, f"${t:,.1f}B", ha="center", va="bottom", fontsize=9)
    conclusion_title(ax, "收入连续 N 季加速（标题换成你的结论）")
    ax.legend(frameon=False, fontsize=9, loc="upper left")
    brand_footer(fig, source)
    fig.tight_layout()
    return fig


def chart2_margin_trends(quarters, margins, source="公司财报"):
    """图2 利润率趋势（持续性）：毛利/营业/FCF 三线。
    margins: {线名: [各季度 %]}"""
    fig, ax = plt.subplots(figsize=(9, 5.2))
    for i, (name, vals) in enumerate(margins.items()):
        ax.plot(quarters, vals, marker="o", lw=2, label=name,
                color=PALETTE[i % len(PALETTE)])
        end_label(ax, len(quarters) - 1, vals[-1], f"{vals[-1]:.0f}%",
                  PALETTE[i % len(PALETTE)])
    conclusion_title(ax, "三条利润率线同步走阔（标题换成你的结论）")
    ax.legend(frameon=False, fontsize=9)
    ax.yaxis.set_major_formatter(lambda v, _: f"{v:.0f}%")
    brand_footer(fig, source)
    fig.tight_layout()
    return fig


def chart3_leverage(quarters, net_debt, ratio, source="公司财报"):
    """图3 债务与杠杆（韧性）：净债务柱 + 净债务/EBITDA 线（4x 红线）。"""
    fig, ax = plt.subplots(figsize=(9, 5.2))
    ax.bar(quarters, net_debt, color=COLORS["blue"], alpha=0.85, label="净债务")
    ax2 = ax.twinx()
    ax2.plot(quarters, ratio, color=COLORS["orange"], marker="o", lw=2,
             label="净债务/EBITDA")
    ax2.axhline(4, color=COLORS["down"], ls="--", lw=1.2)
    ax2.text(0, 4.1, "4x 红线（巴菲特）", color=COLORS["down"], fontsize=8)
    conclusion_title(ax, "杠杆处于安全区（标题换成你的结论）")
    brand_footer(fig, source)
    fig.tight_layout()
    return fig


def chart4_price_vs_fundamental(periods, price_idx, fund_idx,
                                fund_name="FCF（指数化）", source="公司财报"):
    """图4 股价 vs 基本面（现实检验）：双序列指数化到 0。"""
    fig, ax = plt.subplots(figsize=(9, 5.2))
    ax.plot(periods, price_idx, lw=2, label="股价", color=COLORS["neutral"])
    ax.plot(periods, fund_idx, lw=2, label=fund_name, color=COLORS["up"])
    ax.axhline(0, color=COLORS["axis"], lw=0.8)
    end_label(ax, len(periods) - 1, price_idx[-1], f"{price_idx[-1]:+.0f}%",
              COLORS["neutral"])
    end_label(ax, len(periods) - 1, fund_idx[-1], f"{fund_idx[-1]:+.0f}%",
              COLORS["up"])
    conclusion_title(ax, "基本面与股价背离（标题换成你的结论）")
    ax.legend(frameon=False, fontsize=9)
    brand_footer(fig, source)
    fig.tight_layout()
    return fig


def chart5_valuation_spectrum(periods, forward_mult, metric="EV/FCF (NTM)",
                              source="公司财报"):
    """图5 估值光谱（预期）：远期倍数 + 20–80 历史分位带。"""
    import numpy as np
    lo, hi = np.percentile(forward_mult, 20), np.percentile(forward_mult, 80)
    fig, ax = plt.subplots(figsize=(9, 5.2))
    ax.axhspan(lo, hi, color=COLORS["grid"], alpha=0.6,
               label="历史 20–80 分位带")
    ax.plot(periods, forward_mult, color=PALETTE[0], marker="o", lw=2)
    end_label(ax, len(periods) - 1, forward_mult[-1],
              f"{forward_mult[-1]:.1f}x", PALETTE[0])
    conclusion_title(ax, f"{metric} 处于历史低分位（标题换成你的结论）")
    ax.legend(frameon=False, fontsize=9)
    brand_footer(fig, source)
    fig.tight_layout()
    return fig


def chart6_peer_comparison(peers, metric="EV/Sales (NTM)", source="公司财报"):
    """图6 同业对比（语境）：peers: {公司名: [多年倍数]}。"""
    fig, ax = plt.subplots(figsize=(9, 5.2))
    for i, (name, vals) in enumerate(peers.items()):
        ax.plot(range(len(vals)), vals, marker="o", lw=2, label=name,
                color=PALETTE[i % len(PALETTE)])
        end_label(ax, len(vals) - 1, vals[-1], f"{vals[-1]:.1f}x",
                  PALETTE[i % len(PALETTE)])
    conclusion_title(ax, f"{metric} 溢价是否合理（标题换成你的结论）")
    ax.legend(frameon=False, fontsize=9)
    brand_footer(fig, source)
    fig.tight_layout()
    return fig


def chart_fcf_waterfall(labels, values, source="公司财报"):
    """补充图：FCF 瀑布（净利润 → 非现金调整 → CFO → CapEx → FCF）。"""
    import numpy as np
    fig, ax = plt.subplots(figsize=(9, 5.2))
    running = 0
    for i, (lab, v) in enumerate(zip(labels, values)):
        color = COLORS["up"] if v >= 0 else COLORS["down"]
        ax.bar(i, v, bottom=running, color=color, alpha=0.9)
        top = running + v if v >= 0 else running
        ax.text(i, top + max(values) * 0.01, f"{'+' if v >= 0 else ''}{v:,.0f}",
                ha="center", fontsize=9)
        running += v
        if i < len(labels) - 1:
            ax.plot([i + 0.3, i + 0.7], [running, running],
                    color=COLORS["axis"], lw=0.8)
    ax.set_xticks(range(len(labels)), labels)
    conclusion_title(ax, "FCF 计算路径瀑布图")
    brand_footer(fig, source)
    fig.tight_layout()
    return fig


if __name__ == "__main__":
    q = ["Q1", "Q2", "Q3", "Q4", "Q5", "Q6"]
    chart1_revenue_growth(q, {"云业务": [10, 12, 14, 17, 21, 26],
                              "广告": [5, 5.5, 6, 7, 8, 9]}).savefig(
        "example_chart1_revenue.png", bbox_inches="tight")
    chart2_margin_trends(q, {"毛利率": [55, 56, 57, 58, 59, 60],
                             "营业利润率": [20, 21, 22, 24, 26, 28],
                             "FCF 利润率": [12, 13, 14, 16, 18, 20]}).savefig(
        "example_chart2_margins.png", bbox_inches="tight")
    chart3_leverage(q, [10, 9, 8, 6, 5, 4], [3.8, 3.5, 3.1, 2.6, 2.2, 1.8]).savefig(
        "example_chart3_leverage.png", bbox_inches="tight")
    chart4_price_vs_fundamental(q, [0, 10, -5, 15, 8, 25],
                                [0, 8, 12, 18, 24, 32]).savefig(
        "example_chart4_price_vs_fcf.png", bbox_inches="tight")
    chart5_valuation_spectrum(q, [22, 20, 18, 15, 13, 12]).savefig(
        "example_chart5_valuation.png", bbox_inches="tight")
    chart6_peer_comparison({"公司A": [8, 9, 10, 11, 12],
                            "公司B": [5, 5.5, 6, 6.5, 7],
                            "公司C": [3, 3.2, 3.5, 3.8, 4]}).savefig(
        "example_chart6_peers.png", bbox_inches="tight")
    chart_fcf_waterfall(["净利润", "非现金调整", "营运资本", "CFO", "CapEx", "FCF"],
                        [90, 25, 3, 118, -30, 88]).savefig(
        "example_chart7_fcf_waterfall.png", bbox_inches="tight")
    print("6+1 张示例图已生成")
