# Aiden的企业财务可视化分析

> 一套从 *How They Make Money (App Economy Insights)* 归纳复用的「财报可视化分析」方法论：
> 写作框架 + 买入前六图体检清单 + 分行业指标手册 + 图表样式规范 + 可运行的 Python 绘图模板。

## 分析流水线

```
选公司 → 六图体检 → 估值光谱 → Takeaway → 持有纪律
```

## 仓库结构

```
aiden-earnings-visuals/
├── README.md                        # 本文件
├── docs/
│   ├── 01-writing-framework.md      # 写作框架：标题公式、文章骨架、语言风格
│   ├── 02-six-chart-checkup.md      # 买入前六图体检清单（核心方法论）
│   ├── 03-industry-metrics.md       # 分行业指标手册（10 大行业）
│   └── 04-chart-style-guide.md      # 图表样式规范（精确色板/字体/排版）
├── templates/
│   └── article-template.md          # 单篇分析报告模板
├── code/
│   ├── style.py                     # 统一绘图风格（色板 + rcParams）
│   └── six_charts.py                # 六图体检清单的 matplotlib 实现
└── requirements.txt
```

## 核心心法（55 篇文章归纳）

1. **标题=观点**，副标题=反差，三秒内抓住张力
2. **六图体检**是全部方法论的核心
3. 每张图标题写**结论句**，而不是描述句
4. 永远把**量的增长和价的增长分开**
5. 利润率看三条线（毛利/营业/FCF），警惕 SBC 美化
6. 杠杆红线 4x 净债务/EBITDA；FCF 转化率接近 100% 才是印钞机
7. 对比前先 **Index to 0** 消除量纲
8. 按业务类型选估值尺子，并对照自身历史分位带
9. Takeaway 永不喊买卖——"肯定 → 张力 → 开放问题"
10. 持有纪律：幂律分布 + Coffee Can，"股价上涨本身不是卖出理由"

## 使用方法

```bash
pip install -r requirements.txt
python code/six_charts.py   # 生成六图示例
```

做具体分析时：把企业财报数据按 `templates/article-template.md` 的结构填入，
用 `code/six_charts.py` 中的六个函数出图，样式由 `code/style.py` 统一控制。

## 免责声明

本项目为个人学习与研究用途，方法论归纳自公开文章，不构成任何投资建议。
所有分析结论须自行尽职调查后使用。
