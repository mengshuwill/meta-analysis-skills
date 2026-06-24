---
name: meta-analysis-search
description: "Design and document a systematic search strategy for imaging AI meta-analyses. Build database-specific search strings (PubMed, EMBASE, Cochrane, Web of Science, IEEE Xplore), apply validated diagnostic accuracy search filters, search grey literature and trial registries, and peer-review the strategy with PRESS 2015. Use when the user asks about search strategy, PubMed syntax, database selection, grey literature, PRESS, \"检索策略怎么写？\", \"要检索哪些数据库？\", or needs a reproducible search for PROSPERO/PRISMA-S. Produces copy-pasteable search strategies with PRISMA-S documentation. Never invents search dates or record counts."
---

# Systematic Search Strategy (系统检索策略)

## Overview

Use this skill to design a systematic, reproducible search strategy for imaging AI
diagnostic accuracy or prediction model reviews. A search that is too narrow misses
eligible studies; too broad is unmanageable. This skill balances sensitivity and
precision, applies validated filters, and documents everything per PRISMA-S.

## Core stance

- **Minimum two databases: PubMed + EMBASE.** A single-database search is not a
  systematic review. Add Cochrane, Web of Science, IEEE Xplore for AI topics.
- **Three concept blocks.** Imaging modality + AI terms, target condition, diagnostic
  accuracy/prediction terms. Combined with AND. Each block optimized per database.
- **Validated filters over ad-hoc terms.** Use the Haynes diagnostic accuracy filters
  (PubMed Clinical Queries), Cochrane DTA Group EMBASE filter, and PRESS for peer
  review. Do not invent filters.
- **Grey literature is mandatory for imaging AI.** Conference proceedings (RSNA, MICCAI,
  ECR), preprint servers (arXiv, medRxiv), and trial registries (ClinicalTrials.gov)
  capture studies that may not appear in journals.
- **Reproducible and copy-pasteable.** The search strategy must be replicable. Provide
  the exact syntax per database, with line numbers, platform, and search date.
- **Integrity.** Never invent search dates, record counts, or database access. State
  what databases were actually searched.

## When to use

- "Build my PubMed/EMBASE search strategy for AI imaging meta-analysis." / "帮我写检索策略。"
- "What databases should I search for an imaging AI DTA review?"
- "Peer-review my search strategy with PRESS 2015."
- "How do I search grey literature and conference proceedings?"
- "Is my search sensitive enough for a systematic review?"
- After protocol (from `meta-analysis-protocol`), before screening starts.

## When to open extra files

| File | Open when |
|---|---|
| `references/search.md` | Quick database checklist and search structure template |
| `references/sources.md` | Validated filter references (Haynes, PRESS) |

## Workflow

1. **Confirm eligibility criteria** -- reuse from `meta-analysis-question` or
   `meta-analysis-protocol`. The search is built from eligibility, not the reverse.
2. **Select databases** -- PubMed (required), EMBASE (required), Cochrane (required
   for DTA), Web of Science (recommended), IEEE Xplore (recommended for AI), arXiv
   (recommended for AI). Justify any omissions.
3. **Build the PubMed strategy** -- three concept blocks: (imaging + AI) AND (target
   condition) AND (diagnostic accuracy/prediction). Apply Haynes filter. Use MeSH
   terms where available.
4. **Translate to other databases** -- adapt syntax, controlled vocabulary
   (MeSH -> Emtree for EMBASE), and field codes per database.
5. **Plan grey literature** -- conference proceedings, preprint servers, trial
   registries, citation searching.
6. **Apply PRESS peer review** -- have strategy reviewed against PRESS 2015 checklist
   by an information specialist or second reviewer.
7. **Document per PRISMA-S** -- for each database: platform, search date, date range,
   search string, records retrieved. Provide copy-pasteable syntax.
8. **Return** search strategies + PRISMA-S documentation + PRESS assessment.

## Output contract

1. **`Database coverage`** -- all databases with platform, justification, and any
   omissions with reason.
2. **`PubMed search strategy`** -- copy-pasteable, with line numbers, MeSH terms,
   filters applied, search date.
3. **`EMBASE search strategy`** -- copy-pasteable, with Emtree terms, filters.
4. **`Additional database strategies`** -- Cochrane, Web of Science, IEEE Xplore, etc.
5. **`Grey literature plan`** -- conference proceedings, preprint servers, trial
   registries, citation searching.
6. **`PRESS assessment`** -- reviewer, checklist results, changes made.
7. **`PRISMA-S documentation`** -- per-database summary ready for manuscript Methods.
8. **`Author input needed`** -- database access, platform preferences, librarian
   availability, search date confirmation.

## Quality bar

A good search strategy is a PRISMA-S-compliant Methods section waiting to be written:
it uses three concept blocks with validated filters, covers the minimum database set
plus AI-specific sources, is peer-reviewed by PRESS, and can be copy-pasted by another
researcher who will get the same results on the same day.

## Handoffs

- Confirm eligibility criteria → `meta-analysis-question`.
- Confirm protocol pre-specifications → `meta-analysis-protocol`.
- Screening the retrieved records → `meta-analysis-screening`.
- Update the search before submission → `meta-analysis-update`.
- PRISMA-S documentation feeds into → `meta-analysis-reporting`.
- This skill designs searches; it does not execute them on behalf of the author.
