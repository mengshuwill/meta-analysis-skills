---
name: meta-analysis-extraction
description: "Design data extraction forms, construct 2x2 contingency tables for DTA meta-analysis, apply CHARMS/CHARMS-DTA for prediction model reviews, handle multiple thresholds and zero cells, and ensure dual extraction quality. Use when the user asks about data extraction, 2x2 tables, CHARMS, dual extraction, handling zero cells, multiple thresholds per study, \"2x2表怎么提取？\", \"CHARMS是什么？\", \"zero cell怎么处理？\", or needs extraction forms for PROSPERO/PRISMA. Produces extraction protocol with 2x2 table templates and data quality checks. Never fabricates 2x2 cell values or study data."
---

# Data Extraction & 2x2 Table Construction (数据提取)

## Overview

Use this skill to design data extraction forms and construct analyzable data from
primary studies -- the most error-prone step in any meta-analysis. For DTA reviews,
this means extracting or reconstructing 2x2 contingency tables (TP/FP/FN/TN) and
handling multiple thresholds and zero cells. For prediction model reviews, this means
applying CHARMS and extracting discrimination and calibration metrics.

## Core stance

- **Dual independent extraction is non-negotiable.** AMSTAR-2 rates single-extractor
  reviews as critically low quality. Two extractors, pilot calibration, independent
  extraction, reconciliation by discussion.
- **The 2x2 table is the fundamental unit of DTA meta-analysis.** Every pooled estimate
  traces back to these four numbers. Extraction errors propagate directly to the
  synthesis. Validate every table.
- **Zero cells need explicit handling.** A zero in any cell (TP, FP, FN, or TN) makes
  logit transformation undefined. Pre-specify continuity correction (usually 0.5) or
  alternative handling in the protocol.
- **Multiple thresholds per study: choose one per analysis.** A study reporting
  sensitivity/specificity at 5 thresholds contributes 5 data points but only 1 should
  enter the primary analysis. Pre-specify the selection rule.
- **Per-lesion is not per-patient.** Pooling per-lesion sensitivity with per-patient
  sensitivity inflates effective sample size and narrows CIs artifactually. Document
  the unit of analysis for every study.
- **Integrity.** Never fabricate 2x2 cell values, reconstruct tables from memory, or
  guess missing data without flagging it.

## When to use

- "Design my data extraction form for a DTA meta-analysis." / "帮我设计数据提取表。"
- "How do I extract 2x2 tables from primary studies?" / "2x2表怎么提取？"
- "How do I handle zero cells in 2x2 tables?" / "zero cell怎么处理？"
- "A study reports sensitivity/specificity at 5 thresholds -- which do I use?"
- "What's the difference between CHARMS and CHARMS-DTA?"
- After screening (from `meta-analysis-screening`), before quality assessment.

## When to open extra files

| File | Open when |
|---|---|
| `references/extraction.md` | Quick extraction form templates and 2x2 table construction |
| `references/sources.md` | CHARMS, CHARMS-DTA, Cochrane DTA Handbook references |
| `scripts/bivariate_check.py` | Validating extracted 2x2 tables for bivariate model issues |

## Workflow

1. **Design the extraction form** -- study characteristics, index test details, reference
   standard, 2x2 table (for DTA) or CHARMS domains (for prediction model). Pilot with
   2-3 studies.
2. **Set up dual extraction** -- two extractors, pilot calibration, measure agreement
   on pilot, refine form, independent extraction of all studies.
3. **Extract 2x2 tables** -- for each study: TP, FP, FN, TN. Record the threshold
   used. If multiple thresholds, apply the pre-specified selection rule.
4. **Handle zero cells** -- apply continuity correction (pre-specified in protocol).
   Flag studies with multiple zero cells as potentially unreliable.
5. **Reconcile discrepancies** -- compare extraction results, discuss differences,
   third extractor if needed. Report extraction agreement.
6. **Validate with script** -- run `scripts/bivariate_check.py` on the extracted
   2x2 tables. Flag studies with impossible values, zero cells, or extreme prevalence.
7. **Return** extraction protocol + 2x2 table summary + data quality report.

## Output contract

1. **`Extraction form`** -- all fields with definitions, extraction rules, and coding
   scheme.
2. **`2x2 table summary`** -- per-study: TP, FP, FN, TN, sensitivity (95% CI),
   specificity (95% CI), threshold, unit of analysis, prevalence.
3. **`Extraction quality`** -- dual extraction status, pilot agreement, full extraction
   agreement (kappa/ICC per field), discrepancy resolution method.
4. **`Data flags`** -- studies with zero cells, multiple thresholds, unclear unit of
   analysis, missing data, author contact attempts.
5. **`CHARMS summary`** (if prediction model) -- per-domain extraction with missing
   data flagged.
6. **`Author input needed`** -- ambiguous data, inaccessible full-texts, author
   contact outcomes.

## Quality bar

A good extraction package is auditable: another researcher can open the same studies
and reproduce every 2x2 table, every threshold selection, and every continuity
correction -- because the extraction rules are explicit, the forms are piloted, and
every discrepancy is documented with its resolution.

## Handoffs

- Included studies from screening → `meta-analysis-screening`.
- ROB assessment uses extracted study characteristics → `meta-analysis-quality`.
- 2x2 tables feed synthesis → `meta-analysis-synthesis`.
- CHARMS data feeds prediction model MA → `meta-analysis-prediction`.
- Extraction methods documented in manuscript → `meta-analysis-reporting`.
- This skill designs extraction; it does not extract data on behalf of the author.
