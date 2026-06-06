# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What This Repo Is

A Claude Code skill for full-pipeline psychology research. The skill is defined in a single SKILL.md file with supporting Python scripts and reference documents. It is NOT a Python package or application — it's a skill definition consumed by Claude Code's skill system.

## Architecture

```
SKILL.md (953 lines)          ← Main skill: 6-phase pipeline + meta-analysis path
references/ (22 files)        ← Psychology domain knowledge, loaded on-demand
scripts/ (7 files)            ← Pure Python stdlib tools for search/check/calc
```

### SKILL.md Structure

- **Frontmatter** (lines 1-5): name, description, argument-hint
- **Core Design Principles** (lines 11-41): hybrid coaching/assistant mode, psychology-specific rigor, user-confirmation rules
- **Router** (lines 43-73): Phase detection table + micro-task routing table — how the skill decides which phase to enter
- **Phase 1a-6** (lines 77-830): The main pipeline. Each phase has Steps → Output → Gate Checklist
- **Meta-Analysis Path** (lines 835-878): Parallel path for systematic review/meta-analysis
- **Red Card Warnings** (lines 880-908): Fatal error conditions that halt the pipeline
- **Output Structure** (lines 880-908): Expected `psychology_project/` directory tree
- **Reference Index** (lines 910-937): When to load each reference file
- **Capability Boundary** (lines 939-953): Self-sufficiency declaration vs external skills

### Phase Design Pattern

Every phase follows this pattern:
1. **Goal statement** — what this phase produces
2. **Entry condition** — previous phase gate must pass
3. **Steps** — numbered, each producing a specific artifact
4. **Output files** — written to `psychology_project/`
5. **Gate checklist** — must be 100% checked before proceeding

### Scripts (scripts/)

All scripts use Python stdlib only (`urllib`, `json`, `re`, `csv`, `argparse`). No pip install needed.

| Script | Purpose | Key Flags |
|---|---|---|
| `search_semantic_scholar.py` | Semantic Scholar API search | `--query`, `--max-results`, `--peer-reviewed-only`, `--min-citations` |
| `search_openalex.py` | OpenAlex API search (no key needed) | `--query`, `--max-results`, `--min-citations` |
| `search_crossref.py` | CrossRef DOI lookup + BibTeX | `--doi`, `--query`, `--bibtex` |
| `paper_db.py` | Merge/dedup JSONL results | `merge --inputs ... --output ...` |
| `bibtex_manager.py` | BibTeX generation from JSONL | `--jsonl`, `--output` |
| `power_calc.py` | Statistical power calculations | Various power analysis modes |
| `apa_check.py` | APA 7th format compliance check | `manuscript.tex --venue [name]` |

Scripts output to the working directory by default. Users invoke them via bash commands embedded in SKILL.md — the skill provides the commands, the user's shell runs them.

### References (references/)

22 markdown files forming an interconnected knowledge base via `[[cross-references]]`. Key clusters:

- **Search**: search-strategy.md, psychology-journals.md, scale-retrieval.md
- **Review**: multi-perspective-review.md, reading-recommendation-table.md, systematic-review.md
- **Design**: method-decision.md, power-analysis.md, paradigms.md, psychometrics.md, ethics.md, qualitative.md, preregistration-template.md
- **Writing**: writing-audit.md, apa7-jars.md, venue-guide.md, submission-guide.md, exemplar-learning.md, figures-guide.md
- **Meta**: concept-thesaurus.md, common-pitfalls.md, analysis-templates.md

Cross-references use `[[filename.md]]` syntax. When updating one file, check if the other files it references still match.

## Key Conventions

1. **Chinese-first, English-supplemented**: User-facing text is Chinese. Technical terms, file names, commands are English. API calls and code are English.
2. **No delegation language**: SKILL.md must NOT say "调用 X skill" — all capabilities are self-contained. The capability boundary table (line 939) explains relationship to external skills.
3. **User confirmation gate**: Any substantive research decision requires user confirmation. Technical calculations and format checks are auto-approved.
4. **Source honesty**: Never fabricate scale sources, reliability data, or citations. If uncertain, flag for manual verification.
5. **Step renumbering**: When inserting/removing steps, renumber downstream steps and check all cross-references (Phase gate checklists, micro-task routing table, output structure).

## Common Editing Tasks

### Adding a new reference file
1. Create the file in `references/`
2. Add cross-references to related files using `[[filename.md]]`
3. Add entry to the reference index table in SKILL.md (line ~910)
4. If it replaces a capability from an external skill, update the capability boundary table

### Adding a new script
1. Write it in pure Python stdlib (no pip dependencies)
2. Add usage example (bash command block) to the relevant SKILL.md phase step
3. Update README.md script table if needed

### Inserting a new phase step
1. Insert at the right position, number accordingly
2. Renumber ALL subsequent steps in that phase
3. Update the phase gate checklist
4. Update micro-task routing table (line ~59) if step addresses a micro-task
5. Update output structure if step produces a new file
6. Grep for old step numbers to find stale references

### Updating the capability boundary table
The table at line 939 is the single source of truth for "what this skill does vs. delegates." After any phase modification, verify it still accurately reflects capabilities.

## Validation Checklist

After any edit to SKILL.md:
- [ ] `grep "调用.*skill" SKILL.md` returns only references in the capability boundary section (lines 939-953)
- [ ] All step numbers are sequential within each phase
- [ ] Phase gate checklists include all new steps
- [ ] Micro-task routing table references are correct
- [ ] Cross-references (`references/xxx.md`) in text match actual files
- [ ] Output structure section includes all produced files
