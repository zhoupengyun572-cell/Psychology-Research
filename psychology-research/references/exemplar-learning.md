# 范例学习：从优秀论文中学习写作

心理学论文的写作质量不仅取决于内容的科学性，更取决于论证的组织方式。与其从头摸索，不如从目标期刊的优秀论文中提取可复用的写作模式。本指南提供轻量级的范例学习方法——不需要 paper-spine 的 16 个 gates，但能显著提升论文的论证质量。

---

## 核心理念

> "没有范例学习，就没有模仿。必须能解释优秀论文为什么写得好，然后才能写自己的论文。"

范例学习的任务不是抄句子，而是理解优秀论文在**每个段落完成什么论证任务**，然后将这些任务模式迁移到自己的论文中。

---

## 三步范例学习法

### Step 1: 选择范例（2-3 篇）

从目标期刊中选择 2-3 篇**与研究主题和方法最接近**的近年论文作为范例。选择标准：

| 标准 | 为何重要 |
|---|---|
| 发表在你目标投稿的期刊 | 期刊的论证风格和篇幅限制不同 |
| 使用相似的研究设计 | 实验论文和问卷论文的论证模式不同 |
| 发表时间近 3 年内 | 期刊风格可能随时间演变 |
| 被引次数较高 | 更可能是"写得好"的论文 |
| 非综述/元分析（除非你也在写综述） | 综述和实证论文的论证结构不同 |

### Step 2: 提取段落功能模式

对每篇范例，逐段标注每个段落的**论证功能**（不是内容摘要）：

```
论文：[范例标题]

Introduction:
  P1: [建立现象重要性——用统计数据和现实案例]
  P2: [已有研究贡献概述——按主题组织，2-3 句 per 主题]
  P3: [批判性过渡——已有研究的共同局限]
  P4: [缺口声明——具体、可检验的缺口]
  P5: [本研究概述——如何填补缺口 + 假设预览]

Methods:
  2.1 Participants: [被试来源 + 筛选标准 + 人口学 + 样本量理由]
  2.2 Measures: [每个量表一段：构念定义 → 量表来源 → 维度/题数 → 本样本 α/ω]
  2.3 Procedure: [时间线 + 指导语 + 伦理 + 补偿]

Results:
  3.1 Preliminary: [描述性统计 + 相关矩阵 + 数据质量]
  3.2 Main analysis: [每个假设一个子节，按假设顺序排列]

Discussion:
  P1: [研究目的回顾 + 关键发现概述]
  P2-P4: [逐假设讨论——与已有文献一致/不一致]
  P5: [理论贡献 + 应用含义]
  P6: [限制——按严重程度排列，每个限制有具体补救建议]
  P7: [结论——一段，不回收到新内容]
```

### Step 3: 提取句子骨架

从范例中提取**可复用的句子模式**（不是具体措辞）。注意：这些是段落功能模板，不是抄写模板。

**Introduction 缺口构建**：
```
- "Although prior work has established [已有发现], it remains unclear whether [缺口]."
- "A key limitation of existing studies is [具体局限], which raises questions about [研究问题]."
- "Surprisingly, no study to date has examined [被忽视的关系/人群/情境]."
```

**假设提出**：
```
- "Based on [理论名称], we hypothesized that [IV] would be [正向/负向] associated with [DV] (H1)."
- "We further predicted that [调节/中介变量] would [调节/中介] this relationship (H2)."
```

**方法中量表论证**：
```
- "[量表名称] is a widely used measure of [构念], demonstrating good internal consistency (α = .XX--.XX) and test-retest reliability (r = .XX) in prior research (Author, Year)."
- "In the present sample, [量表名称] showed [acceptable/good/excellent] internal consistency (α = .XX, ω = .XX)."
```

**讨论中连接已有文献**：
```
- "Consistent with [Author (Year)], we found that [发现]. This suggests that [理论含义]."
- "In contrast to [Author (Year)], our results indicate that [发现]. One possible explanation for this discrepancy is [方法/样本/情境差异]."
```

**限制声明**：
```
- "Several limitations should be noted. First, [限制1 + 为什么重要 + 未来改进]. Second, [限制2 + ...]"
- "The cross-sectional design precludes causal inferences. Future research using [纵向/实验] designs is needed to establish [因果方向]."
```

---

## 心理学论文特有论证模式

### 构念定义段（Introduction 中必备）

优秀的心理学论文会在 Introduction 早期清晰定义核心构念，并将其与相近构念区分：

```
[构念] is defined as [定义——引用经典来源].
It is conceptually distinct from [相近构念A], which refers to [区别],
and from [相近构念B], which emphasizes [区别].
```

### 测量论证（Methods 中必备）

不只是列出量表，还要**论证为什么选这个量表**：

```
We selected [量表A] over [替代量表B] because:
(1) [量表A] has been validated in Chinese samples (Author, Year);
(2) it captures [构念的特定维度] which is most relevant to our hypotheses;
(3) its shorter length (N items) reduces participant fatigue in our multi-measure design.
```

### 结果叙事（Results 中必备）

优秀的心理学结果写作不是"报告数据"，而是"用数据讲故事"：

```
[假设编号] predicted that [预期方向].
Consistent with this prediction, [关键统计量] revealed [发现的简明陈述],
[效应量 + CI]. [与假设的一致性或非一致性的简短解释].
[过渡句连接下一个分析].
```

---

## 范例学习产出文件

创建 `psychology_project/exemplar_notes.md`：

```
# 范例学习笔记

## 目标期刊
[期刊名]

## 范例 1: [论文标题] ([作者], [年份])
### 段落功能
[逐段标注论证功能]
### 可复用的句子骨架
[提取 3-5 个]
### 本文可借鉴的论证策略
[1-2 个]

## 范例 2: [论文标题]
...

## 综合：跨范例的模式
### 共同模式
[2-3 篇范例的共同论证策略]
### 期刊特有惯例
[如：Introduction 不超过 3 页、Methods 中每个量表自成一段等]
```

---

## 避免的错误

1. **不要抄袭措辞**——提取的是论证模式和句子骨架，不是原句
2. **不要学习差的范例**——如果一篇论文被多次引用"方法学局限"在同一领域，它可能不是好范例
3. **不要照搬结构**——范例的结构服务于范例的内容。如果你的论文有 3 个研究（Study 1-3），单研究论文的结构不适用
4. **不要忽略中文期刊的特殊性**——中文心理学期刊的论证风格可能与英文不同（如引言更长、讨论更短、限制段更简短）

---

## 与 paper-spine 的区别

paper-spine 的范例学习机制更为完整（exemplar_learning_dossier → paragraph_function_templates → result_narrative_templates → style_profile → style_metrics），但需要更多时间和素材。本指南的轻量版本：

- 适用场景：单篇实证论文、学位论文章节、会议报告
- 不适用场景：Nature/Science 级别的多轮改写、选刊困难需要系统风格比较

如果用户需要更深层次的范例学习，可建议使用 paper-spine skill。

---

## 相关文件
- [[venue-guide.md]] — 目标期刊风格速查，帮助选择范例
- [[writing-audit.md]] — 写完后的 4-bias 主动审查，范例学习无法替代
- [[multi-perspective-review.md]] — 文献综述本身的论证质量也可借鉴范例学习
- [[submission-guide.md]] — 范例学习帮你写出更好的论文，投稿指南帮你投出去
