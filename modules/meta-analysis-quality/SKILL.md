---
name: meta-analysis-quality
description: "Apply QUADAS-2 (DTA), PROBAST (prediction model), or AMSTAR-2 (overview of reviews) for risk of bias and applicability assessment in imaging AI meta-analyses. Conduct dual independent assessment, apply signaling questions with AI-specific considerations, calculate inter-rater agreement, and plan ROB-based sensitivity analyses. Use when the user asks about QUADAS-2, PROBAST, AMSTAR-2, risk of bias, applicability, \"QUADAS-2怎么做？\", \"PROBAST怎么评分？\", or needs to document quality assessment for PRISMA. Produces ROB tables with per-study per-domain judgments, summary figures, and sensitivity analysis plan. Never fabricates ROB judgments or agreement statistics."
---

# Risk of Bias & Quality Assessment (质量评价)

## Overview

Use this skill to apply the correct risk of bias and applicability assessment tool
for imaging AI meta-analyses. DTA reviews use QUADAS-2 (four domains, separate ROB
and applicability). Prediction model reviews use PROBAST (four domains, overall ROB).
Overviews of reviews use AMSTAR-2. Getting the tool wrong invalidates the assessment.

## Core stance

- **Right tool for the right study type.** QUADAS-2 is for diagnostic accuracy studies.
  PROBAST is for prediction model studies. They are not interchangeable. Applying the
  wrong tool produces meaningless results.
- **Distinguish risk of bias from applicability.** QUADAS-2 assesses both separately.
  A study can have low ROB but low applicability (right answer, wrong population).
  A study can have high ROB but high applicability (wrong answer, right population).
- **Judgment needs rationale.** Every "LOW", "HIGH", or "UNCLEAR" judgment must cite
  specific evidence from the study. "Unclear" means the study did not report enough
  to judge -- not that the reviewer did not understand it.
- **AI-specific considerations matter.** Standard QUADAS-2 signaling questions do not
  capture AI-specific issues: test-set tuning, data leakage, frozen model evaluation,
  threshold pre-specification. Apply AI-extended signaling questions.
- **Dual independent assessment.** Two assessors, pilot calibration, measure agreement,
  discuss discrepancies. Single-assessor ROB assessment is unreliable.
- **ROB feeds sensitivity analysis.** Pre-specify in the protocol: how will high-ROB
  studies be handled in synthesis? Excluded? Subgrouped? If not pre-specified, label
  as post-hoc.
- **Integrity.** Never fabricate ROB judgments, inter-rater agreement, or signaling
  question responses. Mark truly unclear items as UNCLEAR.

## When to use

- "Apply QUADAS-2 to my included DTA studies." / "帮我用QUADAS-2评估偏倚风险。"
- "Is QUADAS-2 or PROBAST right for my review?"
- "What are the AI-specific signaling questions for QUADAS-2?"
- "How do I report ROB in the manuscript and figures?"
- After extraction (from `meta-analysis-extraction`), before synthesis.

## When to open extra files

| File | Open when |
|---|---|
| `references/quality.md` | Quick QUADAS-2/PROBAST/AMSTAR-2 templates |
| `references/sources.md` | QUADAS-2, PROBAST, AMSTAR-2 primary references |

## Workflow

1. **Confirm review type and tool** -- DTA → QUADAS-2. Prediction model → PROBAST.
   Overview → AMSTAR-2. Do not proceed with the wrong tool.
2. **Set up dual assessment** -- two assessors, pilot 2-3 studies, discuss
   discrepancies, calibrate signaling question interpretation.
3. **Apply signaling questions** -- for each domain, answer each signaling question
   with "yes / no / unclear," then derive domain ROB judgment (LOW / HIGH / UNCLEAR).
   Use AI-extended questions for imaging AI studies.
4. **Assess applicability** (QUADAS-2 only) -- for patient selection, index test,
   and reference standard domains. Separate judgment from ROB.
5. **Record per-study rationale** -- specific evidence from the study supporting
   each judgment. Not generic statements.
6. **Calculate inter-rater agreement** -- kappa or agreement % per domain.
7. **Plan ROB figures** -- stacked bar chart per domain (ROB), stacked bar chart
   per domain (applicability), per-study summary table (supplement).
8. **Plan sensitivity analysis** -- exclusion of high-ROB studies, exclusion by
   domain, comparison of pooled estimates.
9. **Return** ROB tables + agreement + figures plan + sensitivity plan.

## Output contract

1. **`ROB tool and version`** -- QUADAS-2, PROBAST, or AMSTAR-2, with citation.
2. **`Signaling questions applied`** -- standard plus AI-extended, with responses.
3. **`Domain summary table`** -- per-domain LOW/HIGH/UNCLEAR counts and percentages.
4. **`Study-level summary table`** -- per-study, per-domain judgments with rationale.
5. **`Applicability summary`** (QUADAS-2) -- per-domain LOW/HIGH/UNCLEAR concerns.
6. **`Inter-rater agreement`** -- per-domain kappa or %, overall agreement.
7. **`Figure specifications`** -- ROB and applicability stacked bar chart designs.
8. **`Sensitivity analysis plan`** -- which studies excluded under which rule.
9. **`Author input needed`** -- ambiguous judgments requiring author consensus.

## Quality bar

A good ROB assessment reads like a QUADAS-2/PROBAST training manual: the tool is
correct for the study type, every judgment has a specific rationale tied to evidence
from the study, applicability is assessed separately from ROB, AI-specific concerns
are addressed, and the sensitivity analysis plan is pre-specified, not improvised.

## Handoffs

- Extraction data needed for ROB assessment → `meta-analysis-extraction`.
- ROB results constrain synthesis interpretation → `meta-analysis-synthesis`.
- ROB summary feeds manuscript → `meta-analysis-reporting`.
- If prediction model → `meta-analysis-prediction` (PROBAST, not QUADAS-2).
- This skill assesses quality; it does not change study results.
