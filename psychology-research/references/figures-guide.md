# 心理学论文图表生成指南

心理学论文中的图表不仅是数据的可视化，更是论证的一部分。每个图表应该回答一个特定的研究问题，而非仅仅"展示数据"。本指南覆盖心理学论文中最常见的图表类型及其生成方法。

---

## 图表设计原则

1. **一图一事**：每张图只传达一个核心信息。如果一张图需要 5 句话才能解释清楚，拆成两张。
2. **APA 7th 兼容**：无背景色、无三维效果、坐标轴标签清晰、图注（caption）包含统计信息
3. **可复现优先**：所有图表应由代码生成（而非手动 Excel 截图后粘贴），这确保修改数据后可以一键重新生成
4. **标注效应量和 CI**：心理学论文的图表应尽可能展示效应量和置信区间，而非仅有描述性统计

---

## 常见图表类型

### 1. 路径分析/结构方程模型图

展示潜变量之间的关系，是心理学 SEM 论文的必备图表。

**R 代码（lavaan + semPlot）**：

```r
library(lavaan)
library(semPlot)

# 拟合模型
model <- '
  F1 =~ x1 + x2 + x3
  F2 =~ y1 + y2 + y3
  F2 ~ F1
'
fit <- sem(model, data = dat)

# 生成路径图
semPaths(fit,
  what = "std",           # 标准化系数
  whatLabels = "est",     # 显示估计值
  style = "lisrel",       # LISREL 风格
  layout = "tree",        # 树形布局
  edge.label.cex = 1.0,   # 路径标签字号
  sizeMan = 6,            # 观测变量节点大小
  sizeLat = 8,            # 潜变量节点大小
  residuals = FALSE,      # 不显示残差
  curvePivot = TRUE,      # 曲线箭头
  title = FALSE
)
```

### 2. 调节效应图（简单斜率分析）

展示调节变量在不同水平下，自变量对因变量的效应。

**R 代码（interactions 包）**：

```r
library(interactions)

# 拟合调节模型
model <- lm(DV ~ IV * Moderator + Cov1 + Cov2, data = dat)

# 简单斜率图（调节变量取 M-1SD, M, M+1SD）
interact_plot(model,
  pred = IV,
  modx = Moderator,
  modx.values = "plus-minus",  # ±1 SD
  x.label = "自变量",
  y.label = "因变量",
  legend.main = "调节变量水平",
  colors = c("#4477AA", "#000000", "#CC6677")  # 色盲友好
)

# Johnson-Neyman 图（显示显著区域）
johnson_neyman(model,
  pred = IV,
  modx = Moderator,
  alpha = 0.05
)
```

**Python 代码**：

```python
import numpy as np
import matplotlib.pyplot as plt
import statsmodels.api as sm

# 拟合调节模型
X = dat[['IV', 'Moderator', 'IV_x_Moderator']]
X = sm.add_constant(X)
model = sm.OLS(dat['DV'], X).fit()

# 生成不同调节水平的预测线
mod_levels = [mod_mean - mod_sd, mod_mean, mod_mean + mod_sd]
for level, color, label in zip(mod_levels, colors, labels):
    iv_range = np.linspace(iv_mean - iv_sd, iv_mean + iv_sd, 100)
    pred = b0 + b1*iv_range + b2*level + b3*iv_range*level
    plt.plot(iv_range, pred, color=color, label=label)

plt.xlabel('自变量')
plt.ylabel('因变量')
plt.legend(title='调节变量')
plt.tight_layout()
```

### 3. 森林图（元分析必备）

展示每篇纳入研究的效应量、置信区间和合并效应量。

**R 代码（metafor）**：

```r
library(metafor)

# 随机效应模型
model <- rma(yi, vi, data = dat, method = "REML")

# 森林图
forest(model,
  header = "Author(s) and Year",
  slab = dat$author_year,
  xlab = "Fisher's z (correlation)",
  mlab = "RE Model",
  col = "steelblue",
  cex = 0.9
)
```

### 4. 漏斗图（元分析——发表偏差检验）

```r
# 漏斗图
funnel(model,
  xlab = "Fisher's z",
  yaxis = "sei",
  level = c(0.90, 0.95, 0.99),
  shade = c("white", "gray90", "gray70"),
  legend = TRUE
)

# Trim-and-Fill
trimfill_result <- trimfill(model)
funnel(trimfill_result)
```

### 5. PRISMA 流程图（系统综述/元分析必备）

展示文献筛选的完整流程。PRISMA 2020 要求使用流程图。

**生成方法**：
- 使用 PRISMA 官方流程图生成器：http://prisma-statement.org/
- 或用 R 的 `PRISMA2020` 包：
  ```r
  library(PRISMA2020)
  # 创建流程图数据
  prisma_data <- PRISMA2020_data(
    n_databases = 3,
    n_database_records = c(850, 340, 520),
    n_registers = 0,
    n_other = 45,
    n_duplicates = 380,
    n_screened = 1375,
    n_excluded_screening = 1150,
    n_retrieved = 225,
    n_not_retrieved = 8,
    n_full_text = 217,
    n_excluded_full_text = 152,
    n_studies = 65,
    n_reports = 68
  )
  PRISMA2020_flowchart(prisma_data, interactive = TRUE)
  ```

### 6. 相关矩阵热力图

展示多个变量之间的相关模式。

**R 代码**：

```r
library(corrplot)

# 计算相关矩阵
cor_matrix <- cor(dat[, vars], use = "pairwise.complete.obs")

# 热力图
corrplot(cor_matrix,
  method = "color",
  type = "lower",
  addCoef.col = "black",
  tl.col = "black",
  tl.cex = 0.8,
  number.cex = 0.7,
  diag = FALSE,
  col = colorRampPalette(c("#4477AA", "white", "#CC6677"))(200)
)
```

### 7. 实验流程图

展示实验的时间流程和各阶段的操纵/测量。

**推荐方案**：
- 简单的实验设计 → PsychoPy Builder 自带的时间线导出
- 复杂设计 → 使用 `diagrams.net` (draw.io) 手动绘制
- 或 R 的 `DiagrammeR` 包：
  ```r
  library(DiagrammeR)
  
  grViz("
  digraph experiment_flow {
    node [shape=box, style=filled, fillcolor=lightblue]
    rankdir=TB
    
    consent [label='知情同意']
    demo [label='人口学问卷']
    baseline [label='基线测量\\n(量表A, 量表B)']
    manipulation [label='实验操纵\\n(条件A vs 条件B)', fillcolor=lightyellow]
    manipulation_check [label='操纵检查']
    dv [label='因变量测量\\n(量表C)', fillcolor=lightgreen]
    debrief [label='事后解释']
    
    consent -> demo -> baseline -> manipulation -> manipulation_check -> dv -> debrief
  }
  ")
  ```

### 8. 描述性统计对比图（柱状图/箱线图）

**R 代码（ggplot2——推荐用于心理学论文）**：

```r
library(ggplot2)

# 带误差棒的柱状图
ggplot(dat, aes(x = condition, y = dv, fill = condition)) +
  stat_summary(fun = mean, geom = "bar", width = 0.6) +
  stat_summary(fun.data = mean_cl_normal, geom = "errorbar", width = 0.2) +
  labs(x = "实验条件", y = "因变量得分", 
       caption = "Error bars represent 95% CI") +
  theme_classic() +
  theme(legend.position = "none")
```

---

## 图表质量检查清单

- [ ] 所有图表都是代码生成（非截图粘贴）
- [ ] 坐标轴标签清晰且包含单位（如适用）
- [ ] 误差棒类型有说明（SE / 95% CI / SD）
- [ ] 颜色方案在灰度打印下仍可区分
- [ ] 图表标题是描述性的（而非 "Figure 1"——标题在 caption 中）
- [ ] 字体大小在最终排版尺寸下可读（≥ 8pt）
- [ ] 图表分辨率 ≥ 300 DPI（期刊投稿要求）
- [ ] 统计信息（如 p 值、效应量）已在 caption 或图中标注

---

## 导出设置

```r
# 保存为高分辨率 TIFF（多数期刊要求）
ggsave("figure1.tiff", plot = p, width = 6, height = 4, dpi = 300, compression = "lzw")

# 或 PDF（矢量格式，推荐用于 LaTeX）
ggsave("figure1.pdf", plot = p, width = 6, height = 4, device = "pdf")
```

---

## 相关文件
- [[analysis-templates.md]] — R / Python / SPSS 分析代码模板，图表生成的前置步骤
- [[systematic-review.md]] — 元分析路径中的森林图和漏斗图
- [[apa7-jars.md]] — APA 7th 图表格式规范
- [[writing-audit.md]] — 确保图表中的统计声明与正文一致
