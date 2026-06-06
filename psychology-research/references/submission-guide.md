# 投稿流程指南

Phase 6（终审与交付）的扩展模块。覆盖从论文定稿到投稿、修改、接受的完整流程。

---

## Cover Letter 模板

每份投稿必须附 cover letter。以下模板可根据目标期刊调整：

```
[日期]

Dear Editor [编辑姓名,如果你知道的话——查期刊官网的 Editorial Board],

I am pleased to submit our manuscript entitled
"[论文标题]"
for consideration for publication in [期刊名].

This study investigates [1-2 句话说明研究问题].
We [简要描述方法和关键发现]. Our findings suggest that
[1 句话总结核心贡献].

This work makes the following contributions to the literature:
1. [贡献 1]
2. [贡献 2]
3. [贡献 3，如适用]

This manuscript has not been published elsewhere and is not under
consideration by another journal. All authors have approved the
manuscript and agree with its submission to [期刊名]. The authors
declare no conflicts of interest.

[如有预注册:] This study was preregistered on [平台] ([注册链接]).

[如有数据共享:] Data and analysis code are available at [OSF 链接].

We believe this manuscript is well-suited for [期刊名] because
[1 句话说明为什么选择这个期刊——引用该期刊最近发表的
相关研究或说明你的论文如何符合期刊的使命和范围].

Thank you for your time and consideration.

Sincerely,
[通讯作者姓名]
[职称、机构]
[邮箱]
[ORCID]
```

**注意事项**：
- 不要重复摘要——Cover letter 是写给编辑的"为什么这篇文章值得送审"
- 推荐的审稿人（如果期刊允许）：2-3 名，给出姓名、机构、邮箱，一句话推荐理由
- 需要回避的审稿人：如果有利益冲突，在此声明

---

## 回复审稿人模板

### 格式原则

- 感谢审稿人的时间和建设性意见（第一段）
- 逐条回复：审稿人原话 → 你的回复 → 修改后的文本（如有）
- 区分"审稿人 1 意见 1.1"和"审稿人 1 意见 1.2"
- 在你的论文修改稿中用不同颜色或高亮标注修改部分
- 对无法完全满足的建议，礼貌解释原因并提供替代方案

### 模板

```
Dear Editor [姓名],

We thank you and the reviewers for the thoughtful and
constructive feedback on our manuscript. We have carefully
addressed each comment. Below, we provide a point-by-point
response. All changes in the revised manuscript are marked
in [蓝色/红色字体/黄色高亮].

---

Reviewer 1
==========

Comment 1.1: [审稿人原话]

Response: We appreciate this insight. [你的回复——可以是:
- "We agree and have revised the text as follows:"
- "We respectfully offer a different perspective:"
- "This is an important limitation. We have added the
   following to the Discussion:"]

Revised text (Page X, Line Y):
"[修改后的文本]"

[或用: "We have not made changes because [合理解释]."]

---

Comment 1.2: [审稿人原话]

Response: ...

---

Reviewer 2
==========

Comment 2.1: [审稿人原话]

Response: ...

---

We hope these revisions address the concerns raised. We believe
the manuscript is now significantly improved and we look forward
to your decision.

Sincerely,
[姓名]
```

### 常见审稿意见的处理策略

| 审稿人意见 | 处理方式 |
|---|---|
| "样本量太小" | 说明 Power 分析结果；在限制中加重这一点 |
| "缺少 XX 控制变量" | 如果可补做 → 补做；如果不可 → 在限制中讨论 |
| "效应量太小" | 引用子领域典型效应量参考值（见 `scripts/power_calc.py --reference`） |
| "研究设计不是实验的" | 去掉因果措辞，讨论相关发现的边界条件 |
| "XX 文献没有引用" | 诚恳引用（如果相关）；如果不相关，礼貌解释 |
| "为什么用 A 量表而不是 B" | 给出量表的心理测量学比较 |
| "这与 XX 理论矛盾" | 不回避——讨论你的发现与理论的兼容和不兼容之处 |

---

## 数据共享与开放科学

### 数据共享声明模板

```
[如果数据已共享:]
The data and analysis code that support the findings of this
study are openly available on the Open Science Framework at
[https://osf.io/XXXXX/].

[如果需要去标识化:]
The data that support the findings of this study are available
from the corresponding author upon reasonable request. The data
are not publicly available due to privacy/ethical restrictions.

[如果完全不可共享（罕见）:]
Due to the sensitive nature of the data and the terms of our
IRB approval, data cannot be shared publicly.
```

### OSF 项目创建快速指南

1. 访问 https://osf.io/，注册免费账号
2. 创建新项目（"Create new project"）
3. 上传：数据文件（去标识化）、分析代码、材料、预注册文档
4. 生成只读链接
5. 在论文方法部分的末尾引用此链接

---

## 作者贡献声明

多数心理学期刊现在要求 Author Contributions（CRediT 标准）：

```
Author Contributions:

[姓名 1]: Conceptualization, Methodology, Formal analysis,
           Writing - original draft.
[姓名 2]: Investigation, Data curation, Writing - review & editing.
[姓名 3]: Supervision, Funding acquisition, Project administration.
```

CRediT 角色清单：Conceptualization, Data curation, Formal analysis, Funding acquisition, Investigation, Methodology, Project administration, Resources, Software, Supervision, Validation, Visualization, Writing - original draft, Writing - review & editing.

---

## 利益冲突声明

```
The authors declare no conflicts of interest with respect to
the research, authorship, and/or publication of this article.

[如有资助:]
This work was supported by [资助机构名称] [grant number].
The funder had no role in the study design, data collection,
analysis, interpretation, or decision to publish.
```

---

## 投稿前最终检查清单

- [ ] 所有作者已确认最终版本
- [ ] 通讯作者的 ORCID 已链接
- [ ] 摘要字数符合期刊限制
- [ ] 关键词数符合要求
- [ ] 参考文献格式符合期刊要求
- [ ] 图表分辨率和格式符合要求
- [ ] Cover letter 已针对目标期刊定制
- [ ] 利益冲突声明已添加
- [ ] 数据共享声明已添加
- [ ] 作者贡献声明已添加
- [ ] 伦理审批声明已添加
- [ ] 预注册声明已添加（如适用）
- [ ] 补充材料已准备

---

## 相关文件
- [[venue-guide.md]] — 目标期刊→定制 cover letter 和投稿策略
- [[apa7-jars.md]] — 投稿前的格式合规检查
- [[ethics.md]] — 投稿中的伦理声明和数据共享要求
