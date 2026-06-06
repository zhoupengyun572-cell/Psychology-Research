# Psychology Research Skill 🧠

> 心理学研究全流程智能助手：从模糊想法到可发表论文 | AI-powered full-pipeline psychology research assistant: from vague idea to publishable paper

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.8%2B-green.svg)](scripts/)
[![Skills](https://img.shields.io/badge/Claude%20Code-Skill-orange.svg)](SKILL.md)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

---

## What is this? 这是什么？

**English**: A Claude Code skill that covers the complete psychology research pipeline — from conceptualizing everyday observations, through literature search and study design, to APA 7th / JARS compliant paper writing. It embeds psychology-specific quality control (construct clarification, measurement validation, 4-bias audit, reviewer simulation) at every stage.

**中文**：一个覆盖心理学研究全流程的 Claude Code skill——从日常现象的概念化、文献检索、研究设计，到 APA 7th / JARS 标准的论文写作。在每个环节嵌入心理学专属的质控层（构念澄清、量表验证、4 偏差审查、审稿人模拟）。

### Key Features 核心特点

- **Full Pipeline 全流程覆盖**：6 phases + meta-analysis path, from idea to submission
- **Source Verification 五级来源验证**：DOI → dual-database → single-database → metadata check → manual verification
- **Psychology QC 心理学专属质控**：4-bias audit, construct clarification, motivation spine audit, adversarial reviewer simulation
- **Coaching Mode 教练模式**：Socratic questioning during conceptualization phase — guides thinking, not just outputs answers
- **Zero Dependencies 零依赖**：7 Python scripts, all pure stdlib (`urllib`/`json`/`re`) — no pip install needed
- **Chinese + English 中英双语**：PsycINFO + CNKI/万方, WEIRD vs. Chinese sample awareness

---

## Architecture 架构

```mermaid
graph TD
    A[模糊想法<br/>Vague Idea] --> B[Phase 1a<br/>现象概念化<br/>Coaching Mode]
    B --> C[Phase 1b<br/>选题精炼<br/>Research Questions]
    C --> D[Phase 2<br/>文献检索与综述<br/>Literature Review]
    D --> E[Phase 3<br/>研究设计<br/>Study Design]
    E --> F[Phase 4<br/>数据分析<br/>Data Analysis]
    F --> G[Phase 5<br/>论文写作<br/>Writing]
    G --> H[Phase 6<br/>终审与交付<br/>Final Check]

    D -.-> M[元分析路径<br/>Meta-Analysis Path]

    style B fill:#e1f5fe
    style C fill:#fff3e0
    style D fill:#f3e5f5
    style E fill:#e8f5e9
    style F fill:#fff8e1
    style G fill:#fce4ec
    style H fill:#e0f2f1
```

### Phase Overview 阶段概览

| Phase | 名称 | 核心产出 | 门控要点 |
|---|---|---|---|
| **1a** | 现象概念化 | `concept_map.md` — 构念辨析表 + 检索词库 | 用户确认核心构念 |
| **1b** | 选题精炼 | `research_question.md` — 研究问题 + 假设 | 假设可直接检验 |
| **2** | 文献检索与综述 | `deep_read_notes.md` + `literature_review.md` | 五级验证 + 深度阅读 + 多视角综述 |
| **3** | 研究设计 | 量表评估 + 样本量规划 + 预注册 | 统计效力 ≥ .80 |
| **4** | 数据分析 | 统计方法选择 + 分析代码 | 前提假设检验通过 |
| **5** | 论文写作 | 完整论文初稿 | 4-bias + 动机脊柱 + 审稿人审查全部通过 |
| **6** | 终审与交付 | 投稿包（论文 + cover letter + 可复现包） | 编译通过 + 用户最终确认 |
| **Meta** | 元分析路径 | PRISMA 流程图 + 森林图 + 漏斗图 | 效应量来源可追溯 |

---

## Quick Start 快速开始

### Prerequisites 前置条件

- [Claude Code](https://claude.ai/code) installed
- Python 3.8+ (scripts use stdlib only — no pip install required)
- The skill directory registered as a Claude Code skill

### Usage 使用方式

Just describe your research stage to Claude Code:

```
/psychology-research 我想研究青少年手机依赖与学业倦怠的关系
```

Or jump to a specific task:

```
/psychology-research 帮我检查这篇论文的 APA 格式
/psychology-research 帮我算样本量，效应量 r=.25，power=.80
/psychology-research 审一下这篇论文的统计方法
```

---

## File Structure 文件结构

```
psychology-research/
├── SKILL.md                  # 主文件：全流程指令 (953 lines)
├── README.md                 # 本文件
├── LICENSE                   # MIT License
├── CLAUDE.md                 # Claude Code 仓库指南
│
├── references/               # 22 个参考文件（心理学领域知识库）
│   ├── search-strategy.md        # 四级分级检索策略
│   ├── multi-perspective-review.md  # 5 视角心理学综述方法
│   ├── psychology-journals.md    # 心理学期刊库（中英文）
│   ├── scale-retrieval.md        # 量表四路径检索
│   ├── psychometrics.md          # 心理测量学标准
│   ├── method-decision.md        # 统计方法选择决策树
│   ├── analysis-templates.md     # R/Python/SPSS 分析模板
│   ├── power-analysis.md         # 样本量规划与效应量
│   ├── writing-audit.md          # 4-bias 写作审查
│   ├── apa7-jars.md              # APA 7th + JARS 标准
│   ├── venue-guide.md            # 期刊风格速查
│   ├── submission-guide.md       # 投稿全流程
│   ├── exemplar-learning.md      # 范例学习方法
│   ├── figures-guide.md          # 图表生成 (R/Python)
│   ├── systematic-review.md      # 元分析全流程
│   ├── paradigms.md              # 实验范式库
│   ├── concept-thesaurus.md      # 构念辞典
│   ├── common-pitfalls.md        # 心理学研究常见陷阱
│   ├── ethics.md                 # 伦理审查要点
│   ├── qualitative.md            # 质性研究方法
│   ├── reading-recommendation-table.md  # 文献阅读推荐表
│   └── preregistration-template.md     # 预注册模板
│
└── scripts/                  # 7 个 Python 脚本（纯标准库）
    ├── search_semantic_scholar.py  # Semantic Scholar API 检索
    ├── search_openalex.py          # OpenAlex API 检索
    ├── search_crossref.py          # CrossRef DOI 核验
    ├── paper_db.py                 # JSONL 合并去重
    ├── bibtex_manager.py           # BibTeX 生成与管理
    ├── power_calc.py               # 统计效力计算
    └── apa_check.py                # APA 7th 格式检查
```

---

## Design Principles 设计原则

1. **Self-Contained 自给自足**：所有检索、综述、写作、格式审查能力内置于 skill 和 scripts/ 中。不依赖外部 skill。
2. **Psychology-First 心理学优先**：通用能力（文献检索、综述合成、动机写作）之上叠加心理学专属判断层（PsycINFO 受控词表、构念区分、WEIRD 标注、4-bias 审查）。
3. **User Confirmation 用户确认**：涉及研究设计的所有实质性决策必须经用户确认。技术计算和格式检查可自动完成。
4. **Source Honesty 来源诚实**：不编造量表来源、信效度数据。所有推荐必须有可追溯的文献来源。
5. **Protocol-Based 协议驱动**：每个 Phase 有明确的 gate checklist，通过后方可进入下一阶段。

---

## What Makes This Different 与其他 Skill 的区别

与通用学术 skill（literature-search、literature-review、paper-spine、scientific-writing）相比：

| 维度 | 通用 Skill | 本 Skill |
|---|---|---|
| **领域知识** | 无 | 22 个心理学 reference 文件 |
| **构念澄清** | 无 | Phase 1a 强制构念辨析 |
| **量表评估** | 无 | 四路径检索 + 心理测量学审查 |
| **文献来源** | API 检索 | API + PsycINFO 受控词表 + 知网 + 核心期刊逐刊搜索 |
| **综述方法** | 通用多视角 | 5 个心理学分支专家 persona |
| **写作审查** | 通用逻辑检查 | 4-bias（构念混淆/方法-构念不匹配/统计归因错误/过度声明） |
| **格式标准** | 通用学术格式 | APA 7th + JARS + CSSCI 中文规范 |
| **文化意识** | 无 | WEIRD 样本标注 + 中国样本覆盖检查 |

---

## License 许可证

MIT © 2026 周鹏云 — see [LICENSE](LICENSE) for details.

---

## Related 相关项目

- [paper-spine](https://github.com/anthropics/claude-code) — 通用学术论文动机脊柱写作（16-gate 系统，更重更深）
- [deep-research](https://github.com/anthropics/claude-code) — 通用深度研究 skill（6-phase gate protocol）
- [literature-search](https://github.com/anthropics/claude-code) — 通用文献检索 skill
