# 分级检索策略

Phase 2 文献检索的详细执行指南。

---

## 检索前准备

在开始检索之前，从 Phase 1 获取以下信息：

1. **核心构念清单**（中英文）
2. **三组检索词**（自然语言、构念精确、中文）
3. **相关子领域**（从 `psychology-journals.md` 匹配核心期刊）
4. **近义词/上下位词/受控词表术语**

---

## Tier 1: 大型综合数据库扫面

**目的**：快速了解领域轮廓，建立初始文献池。

**工具**：Semantic Scholar + OpenAlex（通过 `literature-search` skill 调用）

```bash
# 宽泛检索
python semantic_scholar.py --query "[自然语言检索词]" --max-results 50 --output tier1_semantic.jsonl

# 精确检索
python semantic_scholar.py --query "[精确构念检索词]" --max-results 30 --output tier1_precise.jsonl

# 中文检索词在 Semantic Scholar 上的尝试
python semantic_scholar.py --query "[中文检索词英文翻译版]" --max-results 20
```

**筛选**：
- 排序方式：按引用量（找经典） + 按日期（找前沿）
- 限制：过去 10 年（经典综述可放宽至 20 年）
- 去重：与之前已保存的文献对比

---

## Tier 2: 学科数据库精准检索

**目的**：使用受控词表（Thesaurus）进行精准检索，提高查准率。

### PsycINFO (APA)

PsycINFO 的优势在于 Thesaurus of Psychological Index Terms，可以将日常语言映射到规范的索引术语。

通过 WebSearch 或 WebFetch 访问 PsycINFO 的检索界面（如机构有 Ovid/EBSCO/ProQuest 接口）：

```
检索式模板：
  (DE "[Thesaurus Term 1]") AND (DE "[Thesaurus Term 2]")
  (DE "[Thesaurus Term]") AND ([natural language keyword].mp)
  
筛选：
  - 文献类型：Peer Reviewed Journal
  - 语言：English + Chinese
  - 出版年份：近 10 年
  - 被试：Human
  - 年龄组：如适用
  - 方法：如适用（Empirical Study / Longitudinal / Qualitative）
```

### PubMed

```
检索式模板：
  ("[MeSH Term 1]"[MeSH Terms]) AND ("[MeSH Term 2]"[MeSH Terms])
  ("[construct]"[Title/Abstract]) AND ("Chinese"[Title/Abstract])
  
筛选：
  - 物种：Humans
  - 语言：English, Chinese
```

---

## Tier 3: 中文数据库检索

**目的**：覆盖中文本土研究、中文量表修订、中国样本特征研究。

### 知网 (CNKI)

通过 WebSearch 搜索知网检索入口，或通过 WebFetch 直接访问期刊主页。

```
核心检索式：
  "[构念中文名]" (主题)
  "[构念中文名] + 量表 + 信效度" (主题)
  "[构念中文名] + 修订 + 中文版" (主题)
  "[构念中文名] + [人群关键词]" (主题，如"中学生"/"大学生")
  "[量表英文缩写]" (全文，找中文引用的量表使用研究)
  
筛选：
  - 来源类别：CSSCI + 北大核心 + CSCD
  - 时间：近 10 年
  - 学科：心理学
```

### 万方 + 维普

作为知网检索的补充，覆盖可能被知网遗漏的文献。

---

## Tier 4: 核心期刊官网直搜

**目的**：发现最新未进入数据库的 online first 文章，捕捉领域前沿。

### 执行方式

对 Phase 1 锁定的 5-8 本核心期刊，逐刊检索：

1. 使用 WebFetch 访问期刊官网的搜索页面
2. 用核心构念的英文关键词进行站内搜索
3. 浏览最近 2-3 期的文章目录
4. 特别关注 advance online / online first / in press section

### 英文期刊官网搜索 URL 模板

| 出版社 | URL 模板 |
|---|---|
| APA (PsycNET) | `https://psycnet.apa.org/search/results?term=[keyword]&database=journal` |
| SAGE | `https://journals.sagepub.com/action/doSearch?AllField=[keyword]&SeriesKey=` |
| Elsevier | `https://www.sciencedirect.com/search?qs=[keyword]&pub=[journal-name]` |
| Springer | `https://link.springer.com/search?query=[keyword]&facet-discipline=%22Psychology%22` |
| Wiley | `https://onlinelibrary.wiley.com/action/doSearch?AllField=[keyword]` |
| Taylor & Francis | `https://www.tandfonline.com/action/doSearch?AllField=[keyword]` |

### 中文期刊检索方式

| 期刊 | 检索入口 |
|---|---|
| 心理学报 | http://journal.psych.ac.cn → 站内搜索 |
| 心理科学 | http://www.psysci.org → 搜索 |
| 中国临床心理学杂志 | 知网 → 期刊导航 → 本刊检索 |
| 心理发展与教育 | http://www.devpsy.com.cn → 搜索 |
| 其他中文期刊 | 知网期刊导航 + 万方期刊检索 |

---

## 检索后整理

### 文献去重流程

1. 将所有检索结果的标题归一化（去空格、小写）
2. 按标题 + 第一作者 + 年份三要素去重
3. 对于疑似重复（标题相似度 > 0.80），人工判断

### 文献分级标注

| 标注 | 含义 | 如何使用 |
|---|---|---|
| **必读** | 与自己的研究问题直接相关 | 全文细读，提取方法和发现 |
| **方法参考** | 使用了相似的实验设计或统计方法 | 关注方法和分析策略 |
| **理论框架** | 提供了研究的理论基础 | 提取理论论述和关键定义 |
| **背景** | 提供领域背景但不直接相关 | 扫描摘要，存为综述材料 |
| **中国样本** | 使用中国/华人被试 | 特别标注——这些是跨文化适用性的关键参考 |

### 缺口记录

检索结束后，记录：
- 哪些关键词检索效果不佳？是否需要调整？
- 哪些子领域的研究很少？这是研究缺口还是检索不充分？
- 哪些重要论文无法获取全文？是否需要通过其他渠道获取？
- 哪些核心期刊没有检索到任何相关文章？是否属于合理预期？

---

## 检索效率提示

1. **从高引用到低引用**：先找出被引最多的 3-5 篇，然后查其引用文献（参考列表）和其后引用（citation tracking）
2. **前向引用追踪**：在 Semantic Scholar 中查看经典论文的"被引"列表（Citations），找到新近研究
3. **后向引用追踪**：从新近研究的参考列表中回溯经典文献
4. **语义搜索**：Semantic Scholar 的语义搜索比传统关键词搜索更能找到概念相关的文献
5. **作者追踪**：如果领域有核心学者，直接在 Google Scholar 上搜其近期发表

---

## 相关文件
- [[psychology-journals.md]] — 中英文心理学期刊分级清单
- [[systematic-review.md]] — 元分析的系统检索策略扩展
- [[common-pitfalls.md]] — 只检索英文数据库的陷阱（陷阱 #3）
