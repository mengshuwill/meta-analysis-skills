---
name: meta-analysis-reporting
description: "Structure a PRISMA-compliant manuscript for imaging AI diagnostic accuracy or prediction model systematic reviews and meta-analyses. Complete PRISMA 2020, PRISMA-DTA 2018, and PRISMA-AI checklists, design tables (study characteristics, synthesis results, subgroup) and figures (PRISMA flow, forest, SROC, ROB), and write structured abstract, Methods, Results, and Discussion sections. Use when the user asks about PRISMA checklist, manuscript writing, table design, figure design, \"PRISMA-DTA怎么写？\", \"论文结构怎么安排？\", or needs to audit a draft against PRISMA. Produces PRISMA compliance audit with PRESENT/PARTIAL/MISSING per item, table/figure specifications, and manuscript structure. Never fabricates checklist compliance or writes sections from invented data."
---

# Manuscript Reporting & PRISMA Compliance (报告撰写)

## Overview

Use this skill to structure a manuscript that meets PRISMA 2020, PRISMA-DTA 2018,
and PRISMA-AI reporting standards. A meta-analysis is only as credible as its
reporting: missing PRISMA items trigger desk rejection, incomplete Methods prevent
reproducibility, and overclaimed Discussions invite major revision.

## Core stance

- **PRISMA checklist is the contract with readers and reviewers.** Complete it
  item-by-item. Every PRESENT claim must cite the manuscript location (section,
  page, paragraph). MISSING items are blockers until fixed.
- **PRISMA-DTA for DTA, PRISMA 2020 for prediction models.** The DTA extension adds
  items specific to diagnostic accuracy reviews: DTA in the title, index test and
  reference standard in the abstract, SROC and prediction regions in results.
- **Tables and figures are not decoration -- they are required evidence.** PRISMA
  flow diagram (Figure 1), study characteristics table (Table 1), ROB summary
  figure, forest plot, SROC, and funnel plot are the minimum set for a DTA MA.
- **Abstract must be self-contained.** Per PRISMA-DTA: include pooled sensitivity
  and specificity with 95% CI, number of studies and patients, key heterogeneity
  findings, and PROSPERO registration ID.
- **Claims must match evidence level.** Meta-analysis summarizes existing evidence;
  it does not validate an AI system for clinical use. Every claim must be bounded
  by heterogeneity, ROB, and the limitations of pooled estimates.
- **Integrity.** Never fabricate checklist compliance, write Results from invented
  data, or claim PRISMA adherence without item-by-item audit.

## When to use

- "Audit my manuscript against PRISMA-DTA." / "帮我检查PRISMA-DTA清单。"
- "Structure my DTA meta-analysis manuscript." / "帮我安排论文结构。"
- "What tables and figures do I need for a DTA MA?"
- "Write the Methods section for my systematic review."
- After synthesis (from `meta-analysis-synthesis`), before submission.

## When to open extra files

| File | Open when |
|---|---|
| `references/reporting.md` | Quick PRISMA checklist templates and manuscript structure |
| `references/sources.md` | PRISMA 2020, PRISMA-DTA, PRISMA-AI primary references |

## Workflow

1. **Select the checklist** -- PRISMA-DTA 2018 for DTA reviews, PRISMA 2020 for
   prediction model reviews, plus PRISMA-AI if AI-specific items apply.
2. **Audit item-by-item** -- for each item: PRESENT (cite location) / PARTIAL
   (cite what's missing) / MISSING (state the fix) / NOT APPLICABLE (justify).
3. **Prioritize fixes** -- Blocker (desk rejection risk: missing registration,
   missing search date, missing flow diagram) / Should-fix (reviewer will ask:
   missing prediction region, missing GRADE) / Polish (optional improvements).
4. **Design tables** -- Table 1 (study characteristics), Table 2 (synthesis
   results), Table 3 (subgroup/meta-regression), supplement tables.
5. **Design figures** -- Figure 1 (PRISMA flow), Figure 2 (forest plot), Figure 3
   (SROC), Figure 4 (ROB summary), Figure 5 (funnel plot).
6. **Draft Methods sections** -- structured per PRISMA: protocol, eligibility,
   search, selection, extraction, ROB, synthesis. Use precise methodological
   language.
7. **Draft Results sections** -- study selection, study characteristics, ROB,
   primary synthesis, heterogeneity, sensitivity, publication bias.
8. **Draft Discussion** -- summary, comparison with literature, strengths,
   limitations, clinical implications (bounded), future research.
9. **Return** PRISMA compliance audit + table/figure specs + Methods/Results/
   Discussion drafts (where facts are supplied).

## Output contract

1. **`Checklist selection`** -- PRISMA-DTA 2018 / PRISMA 2020 / PRISMA-AI, with
   version.
2. **`Compliance audit`** -- per-item: PRESENT/PARTIAL/MISSING/NA with location
   and fix.
3. **`Compliance summary`** -- n PRESENT / n PARTIAL / n MISSING / n NA, overall
   readiness.
4. **`Prioritized fixes`** -- Blocker / Should-fix / Polish, each with reviewer
   risk and fix instructions.
5. **`Table specifications`** -- columns, data sources, formatting for each table.
6. **`Figure specifications`** -- type, contents, data sources for each figure.
7. **`Methods draft`** -- structured subsections (only when methods facts are
   supplied).
8. **`Results draft`** -- structured subsections (only when synthesis results are
   supplied).
9. **`Author input needed`** -- missing information for manuscript completion.

## Quality bar

A good manuscript package is submission-ready for a PRISMA-DTA-compliant journal:
the checklist is complete with manuscript locations, every missing item has a
concrete fix, tables and figures cover the full PRISMA requirement, the Methods
are reproducible, and the Discussion claims are bounded by the evidence.

## Handoffs

- Synthesis results → `meta-analysis-synthesis`.
- Heterogeneity results → `meta-analysis-heterogeneity`.
- Publication bias results → `meta-analysis-bias`.
- ROB results → `meta-analysis-quality`.
- Protocol/registration details → `meta-analysis-protocol`.
- Search documentation → `meta-analysis-search`.
- Screening flow → `meta-analysis-screening`.
- Journal selection after drafting → `meta-analysis-submission`.
- This skill structures manuscripts; it does not write sections from invented data.
