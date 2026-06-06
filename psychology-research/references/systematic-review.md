# 系统综述与元分析

当用户想做系统综述（Systematic Review）或元分析（Meta-analysis）而非实证研究时，使用本路径。心理学领域元分析遵循 PRISMA 2020 标准。

---

## 路由判断

当用户说以下内容时，建议切换到元分析路径：
- "我想做这个领域的元分析"
- "我想系统综述 XX 的研究"
- "这篇文章的效应量有多大？（需要整合多篇时）"
- "XX 和 YY 的关系到底有多强？"

---

## 元分析全流程

### Step 1: 定义研究问题（PICOS 框架）

| 元素 | 含义 | 示例 |
|---|---|---|
| P (Population) | 目标人群 | 中国大学生 |
| I (Intervention) | 干预/预测变量 | 社交焦虑 |
| C (Comparison) | 比较条件 | 低社交焦虑组 vs 高社交焦虑组 |
| O (Outcome) | 结果变量 | 智能手机依赖 |
| S (Study Design) | 研究设计类型 | 横断面相关研究、纵向研究 |

### Step 2: 系统检索

使用与 Phase 2 相同的四级检索策略（见 `references/search-strategy.md`），但添加：

1. **灰色文献检索**：ProQuest Dissertations、会议摘要、预注册报告
2. **被引链检索**：检索已纳入文献的参考文献列表 + 引用这些文献的后续论文
3. **作者联系**：如果关键论文未报告可提取的效应量，联系作者获取

### Step 3: PRISMA 流程图

```
检索
├── 数据库检索 (n = ___)
│   ├── PsycINFO (n = ___)
│   ├── PubMed (n = ___)
│   ├── Web of Science (n = ___)
│   ├── 知网 (n = ___)
│   └── 万方 (n = ___)
├── 灰色文献/其他来源 (n = ___)
│
├── 去重后 (n = ___)
│
├── 标题/摘要筛选 (n = ___)
│   ├── 排除 (n = ___)  [理由：不相关/非实证/非目标人群]
│   │
│   └── 全文审查 (n = ___)
│       ├── 排除 (n = ___)  [逐篇给出理由]
│       │
│       └── 最终纳入 (n = ___)
│           ├── 可提取效应量 (n = ___)
│           └── 仅定性综合 (n = ___)
```

使用 PRISMA 2020 流程图模板（可从此获取：http://prisma-statement.org/）。

### Step 4: 数据提取

对每篇纳入文献提取以下信息：

```
| # | 作者(年份) | N | 样本特征(年龄/性别/国家) | 研究设计 | 测量工具 | 效应量(r/d/OR) | 协变量 | 质量评分 |
|---|---|---|---|---|---|---|---|---|
| 1 | | | | | | | | |
```

**效应量提取注意事项**：
- 相关系数 r → Fisher's z 转换后再合并
- Cohen's d / Hedges' g → 注意区分被试间/被试内设计
- OR → log OR 转换
- 如果同一研究报告了多个效应量（如多个量表），选择与研究问题最相关的、或取平均

### Step 5: 质量评估

对纳入研究进行质量评分：

| 工具 | 适用研究设计 |
|---|---|
| Newcastle-Ottawa Scale (NOS) | 观察性研究 |
| Cochrane Risk of Bias (RoB 2) | 随机对照试验 |
| JBI Checklist | 横断面研究 |
| COSMIN | 测量工具研究 |

### Step 6: 效应量合并

**R 代码**：

```r
library(metafor)

# Fisher's z 转换
dat <- escalc(measure = "ZCOR", ri = r, ni = N, data = dat)

# 随机效应模型（推荐——心理学效应量几乎总是异质的）
model <- rma(yi, vi, data = dat, method = "REML")
summary(model)

# 森林图
forest(model, header = "Author(s) and Year", slab = dat$author_year)
```

**Python 代码**：

```python
import pandas as pd
# Python 生态中元分析推荐使用 R 的 metafor 包；若需纯 Python：
# pip install pymare
from pymare import estimators

# 或调用 R 的 rpy2 桥接 metafor
```

### Step 7: 异质性检验

```r
# Q 检验（显著 = 存在异质性——几乎总是显著）
# I²（异质性占比）
# I² < 25% → 低
# I² 25-50% → 中
# I² 50-75% → 高
# I² > 75% → 很高 → 必须做调节分析

# τ²（效应量方差）
confint(model)  # τ² 的置信区间
```

### Step 8: 发表偏差检验

```r
# 漏斗图
funnel(model)

# Egger's 回归检验
regtest(model)

# Trim-and-Fill（如果存在不对称）
trimfill_result <- trimfill(model)
funnel(trimfill_result)

# p-curve（如果全部 p < .05 且集中在 .04-.05 → 可疑）
```

### Step 9: 调节分析（如异质性高）

```r
# 分类调节变量（如：研究设计类型）
model_mod <- rma(yi, vi, mods = ~ design_type, data = dat, method = "REML")

# 连续调节变量（如：发表年份）
model_mod <- rma(yi, vi, mods = ~ year, data = dat, method = "REML")

# 多重调节
model_mod <- rma(yi, vi, mods = ~ design_type + mean_age, data = dat, method = "REML")
```

### Step 10: 写作

元分析论文的结构遵循 PRISMA checklist（27 项）。关键报告要素：

- 摘要中报告合并效应量 + 95% CI + 异质性指标
- 方法中注明是否预注册
- 结果中必须报告森林图 + 漏斗图
- 讨论中必须解释异质性的可能来源
- 限制中注明未纳入灰色文献的可能影响

---

## 中国心理学元分析特别注意事项

1. **中文数据库必须检索**：只检索英文数据库会遗漏大量中国研究
2. **学位论文纳入**：知网的硕士/博士论文通常包含未发表的效应量
3. **效应量的跨文化比较**：可作为调节分析——中国样本 vs 西方样本
4. **量表差异**：同一构念的中文修订版 vs 英文原版的测量等值问题
5. **语言偏差**：中文期刊中倾向于报告显著结果（发表偏差可能更强）

---

## 相关文件
- [[search-strategy.md]] — 元分析的系统检索扩展（灰色文献 + 被引链）
- [[method-decision.md]] — 元分析中的效应量合并与调节分析方法
- [[common-pitfalls.md]] — 只检索英文数据库的陷阱（对元分析尤其致命）
