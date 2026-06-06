# 样本量规划与效应量指南

心理学研究中确定样本量的标准方法。

---

## 为什么需要 Power 分析？

- **伦理原因**：样本过小浪费被试时间（结果不可靠），样本过大也浪费被试（已有足够 power）
- **统计原因**：样本不足导致 II 类错误概率过高（真效应检测不到）
- **发表要求**：越来越多的心理学期刊要求报告样本量规划依据
- **预注册要求**：预注册需要事先声明样本量和确定理由

---

## 心理学主要研究设计的效应量基准

以下效应量基准来自社会心理学/临床心理学的元分析（主要参考 Gignac & Szodorai, 2016; Richard, Bond, & Stokes-Zoota, 2003）：

### 相关研究 (r)

| 效应强度 | r | 在心理学中的典型性 |
|---|---|---|
| 小 | .10 | 常见（如人格-行为相关） |
| 中等 | .20 | 很常见（如态度-行为相关） |
| 大 | .30 | 理想但不常见（如态度-意图相关） |

建议：人格/社会心理学相关研究默认设定 r = .20 作为预期效应量。

### 组间比较 (Cohen's d)

| 效应强度 | d | 在心理学中的典型性 |
|---|---|---|
| 小 | 0.20 | 常见（实验操纵效应常有此量级） |
| 中等 | 0.50 | 较理想（如经典社会心理学实验效应） |
| 大 | 0.80 | 较罕见（如强操纵 vs 无操纵的比较） |

建议：实验研究默认设定 d = 0.50；被动观察组间比较（如性别差异）默认设定 d = 0.35。

### 方差分析 (η² / f)

| 效应强度 | η² | f | 典型性 |
|---|---|---|---|
| 小 | .01 | .10 | 交互作用常见量级 |
| 中等 | .06 | .25 | 主效应常见量级 |
| 大 | .14 | .40 | 强效应 |

建议：交互作用默认设定 f = 0.15（介于小和中之间）。

### 回归 (f²)

| 效应强度 | f² | 典型性 |
|---|---|---|
| 小 | .02 | 单预测变量 |
| 中等 | .15 | 多预测变量增量 |
| 大 | .35 | 多预测变量大增量 |

### 中介效应

中介效应的 Power 分析较为复杂。简化方法：
- 使用 Monte Carlo 模拟（推荐，通过 `simr` 包或 Mplus 蒙特卡洛）
- 或设定 a 路径为 β = .30, b 路径为 β = .30 → 间接效应 ab = .09
- 样本量 N ≥ 200（简化的经验法则，不可替代 Power 分析）

---

## 快速 Power 计算表

### 独立样本 t 检验 (Two-tailed, α = .05)

| 预期 d | Power = .80 | Power = .90 | Power = .95 |
|---|---|---|---|
| 0.20 (小) | 788 | 1052 | 1300 |
| 0.35 (中偏小) | 260 | 346 | 428 |
| 0.50 (中等) | 128 | 172 | 210 |
| 0.80 (大) | 52 | 68 | 84 |

### 配对样本 t 检验 (Two-tailed, α = .05)

| 预期 d | Power = .80 | Power = .90 | Power = .95 |
|---|---|---|---|
| 0.35 | 67 | 88 | 108 |
| 0.50 | 34 | 45 | 54 |
| 0.80 | 15 | 19 | 23 |

### 单因素方差分析 (3组, α = .05)

| 预期 f | Power = .80 (总N) | Power = .90 | 每组(80%) |
|---|---|---|---|
| 0.10 (小) | 969 | 1290 | 323 |
| 0.25 (中等) | 159 | 207 | 53 |
| 0.40 (大) | 66 | 84 | 22 |

### 双因素方差分析 (2×2 被试间, α = .05)

| 预期 f (交互) | Power = .80 (总N) | Power = .90 | 每组(80%) |
|---|---|---|---|
| 0.10 | 787 | 1051 | 197 |
| 0.15 | 351 | 469 | 88 |
| 0.25 | 128 | 171 | 32 |

### 相关分析 (Two-tailed, α = .05)

| 预期 r | Power = .80 | Power = .90 | Power = .95 |
|---|---|---|---|
| .10 | 782 | 1046 | 1293 |
| .20 | 194 | 259 | 319 |
| .30 | 85 | 113 | 139 |
| .40 | 47 | 61 | 75 |

注：这些数值假设效应量已知且确定。在实践中，建议考虑不确定性并给出 N 的范围。

---

## 使用 `scripts/power_calc.py`

```bash
# 独立样本 t 检验
python scripts/power_calc.py --design independent_t --power 0.80 --alpha 0.05 --effect 0.50 --ratio 1.0

# 配对样本 t 检验
python scripts/power_calc.py --design paired_t --power 0.80 --alpha 0.05 --effect 0.35

# 单因素 ANOVA (3组)
python scripts/power_calc.py --design oneway_anova --power 0.80 --alpha 0.05 --effect 0.25 --groups 3

# 相关分析
python scripts/power_calc.py --design correlation --power 0.80 --alpha 0.05 --effect 0.20

# 多元回归 (5个预测变量, 关注增量 R²)
python scripts/power_calc.py --design regression --power 0.80 --alpha 0.05 --effect 0.10 --predictors 5

# 2x2 被试间 ANOVA
python scripts/power_calc.py --design factorial --power 0.80 --alpha 0.05 --effect 0.15 --factors "2,2"
```

---

## 样本量不够怎么办？

### 诚实优先

- 如果数据已经收集且 Power 不足 → **不要在方法中编造 Power 分析**
- 在讨论中诚实地将低 Power 列为局限
- 报告效应量和置信区间（即使 p > .05，CI 仍有信息量）

### 如果还在规划阶段

1. **提高预期效应量？** → 不可取，会人为使 Power 分析不诚实
2. **降低 Power 要求？** → 有些研究设计可以接受 Power = .70（探索性研究）
3. **调整设计** → 配对设计比被试间设计需要更少被试
4. **序贯分析** → 减少平均样本量
5. **收集部分数据后更新预期效应量** → 内部预研究 (internal pilot)
6. **多站点合作** → 如果有条件，多实验室协作数据采集

---

## 预注册中的样本量声明

预注册时应包含：

```markdown
## Sample Size Determination

- **Method**: Power analysis using G*Power 3.1 / R pwr package / scripts/power_calc.py
- **Target Power**: .80
- **Alpha**: .05 (two-tailed)
- **Expected Effect Size**: d = 0.50, based on [Meta-analysis X, Year Y, reporting average effect size for similar studies]
- **Required N**: 128 (64 per group)
- **Adjusted N (attrition)**: 142 (assuming 10% dropout)
- **Stopping Rule**: Data collection will stop when [N = 142] is reached OR on [date], whichever comes first
```

### 如果无法做 Power 分析（如复杂 SEM）

- 使用经验法则但声明（如 N ≥ 200 for SEM）
- 使用 Monte Carlo 模拟（Mplus / simsem / simr）
- 引用该方法的样本量文献建议
- 说明样本量确定是基于实际可得性而非 Power 分析（并列为局限）

---

## 常见陷阱

1. **事后 Power 分析**：数据收集完成后计算"观察到的 Power"——这种方法已广泛被批评，不推荐使用
2. **不合理的效应量预期**：预期 d = 0.80 的社会心理学研究在实践中非常罕见
3. **仅报告总 N 而忽略每组 N**：被试间设计中每组 N 才是关键
4. **忽略被试流失**：纵向研究和在线调研需额外预留 10-30% 样本
5. **Power 分析与实际分析不匹配**：Power 分析假设的是 t 检验但实际用的是更复杂的模型

---

## 相关文件
- [[method-decision.md]] — 选定方法后进行 Power 分析
- [[common-pitfalls.md]] — Power 不足的陷阱（陷阱 #7）
- [[analysis-templates.md]] — 功效分析代码参考
