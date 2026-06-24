---
name: meta-analysis-prediction
description: "Design and conduct prediction model systematic reviews and meta-analyses for imaging AI. Apply CHARMS extraction framework, pool discrimination (c-index/AUC) and calibration (O:E ratio, calibration slope) metrics, apply PROBAST for risk of bias, and handle predictor heterogeneity. Use when the user asks about prediction model MA, CHARMS, c-index pooling, calibration pooling, PROBAST, \"预测模型meta分析怎么做？\", \"AUC怎么pool？\", \"CHARMS是什么？\", or needs to distinguish prediction model reviews from DTA reviews. Produces prediction-model-specific extraction forms, pooling methods, and PROBAST assessment. Never fabricates c-index values or calibration metrics."
---

# Prediction Model Meta-Analysis (预测模型荟萃分析)

## Overview

Use this skill when the systematic review pools **prediction models** rather than
diagnostic accuracy studies. Prediction model MA differs fundamentally from DTA MA:
different question framework (PPDRO vs PICO), different extraction (CHARMS vs 2x2
tables), different pooled metrics (c-index/calibration vs sensitivity/specificity),
and different ROB tool (PROBAST vs QUADAS-2). Applying DTA methods to prediction
model studies is a fatal methodological error.

## Core stance

- **Prediction model MA is not DTA MA.** The pooled metric is discrimination (c-index,
  AUC) and/or calibration (O:E ratio, calibration slope), not sensitivity and
  specificity. Do not force prediction model studies into 2x2 tables.
- **CHARMS is the extraction standard.** CHARMS (CHecklist for critical Appraisal and
  data extraction for systematic Reviews of prediction Modelling Studies) defines the
  data to extract. CHARMS-DTA extends this for diagnostic/prognostic models.
- **PROBAST is the ROB standard.** QUADAS-2 does not apply to prediction model studies.
  PROBAST assesses four domains: participants, predictors, outcome, analysis. A study
  is HIGH overall ROB if any domain is HIGH.
- **Separate discrimination from calibration pooling.** These measure different things
  and should not be pooled together. Some MAs pool c-index across studies; others pool
  calibration slopes or O:E ratios. Rarely both in the same model.
- **Predictor heterogeneity is a major challenge.** Different models use different
  predictors. Pooling c-index from models with completely different inputs may not
  be meaningful. Assess predictor overlap as part of clinical heterogeneity.
- **Integrity.** Never fabricate c-index values, calibration slopes, or O:E ratios.

## When to use

- "I have prediction model studies, not DTA -- how do I pool them?" / "这是预测模型不是诊断准确性。"
- "How do I pool c-index/AUC across prediction model studies?"
- "Apply CHARMS to extract data from my included prediction model studies."
- "Should I use PROBAST or QUADAS-2 for my prediction model review?"
- Before extraction (diverges from DTA pipeline at this point).

## When to open extra files

| File | Open when |
|---|---|
| `references/question.md` | PPDRO formulation for prediction model reviews |
| `references/extraction.md` | CHARMS extraction template |
| `references/quality.md` | PROBAST application |
| `references/synthesis.md` | Random-effects pooling of c-index and calibration |
| `references/sources.md` | CHARMS, PROBAST, TRIPOD+AI references |

## Workflow

1. **Confirm review type** -- this is a prediction model MA, not DTA. Verify PPDRO
   framework. If the user is unsure, walk through the DTA vs prediction model
   decision tree.
2. **Design CHARMS extraction** -- 11 domains: source of data, participants, outcomes,
   candidate predictors, sample size, missing data, model development, model
   performance, model evaluation, results, interpretation.
3. **Define the pooled metric** -- discrimination (c-index/AUC) and/or calibration
   (O:E ratio, calibration slope). Pre-specify the primary metric in the protocol.
4. **Plan the pooling method** -- random-effects meta-analysis of logit-transformed
   c-index or AUC. For calibration slopes, random-effects with appropriate
   transformation. State software (R `metafor` or equivalent).
5. **Apply PROBAST** -- four domains: participants, predictors, outcome, analysis.
   Dual independent assessment, AI-extended signaling questions.
6. **Assess predictor heterogeneity** -- which predictors are common across studies?
   Are models comparable enough to pool?
7. **Return** CHARMS extraction form + pooling plan + PROBAST assessment.

## Output contract

1. **`Review classification`** -- prediction model MA, with PPDRO framework.
2. **`CHARMS extraction form`** -- 11 domains with fields and coding scheme.
3. **`Pooling plan`** -- primary metric (c-index/AUC or calibration), transformation,
   random-effects model, software, heterogeneity measures.
4. **`PROBAST assessment`** -- per-study, per-domain ROB with rationale.
5. **`Predictor heterogeneity assessment`** -- common predictors, comparability.
6. **`Key differences from DTA MA`** -- explicit statement of how this review differs.
7. **`Author input needed`** -- extracted c-index/calibration values, PROBAST
   judgments, predictor lists.

## Quality bar

A good prediction model MA protocol reads like a CHARMS-PROBAST methods primer: it
uses PPDRO, extracts with CHARMS, assesses with PROBAST, pools c-index or calibration
with appropriate transformations, and explicitly states why this is not a DTA review --
preventing the single most common fatal error in imaging AI systematic reviews.

## Handoffs

- PPDRO formulation → `meta-analysis-question`.
- Protocol and pre-specification → `meta-analysis-protocol`.
- CHARMS extraction feeds from screening → `meta-analysis-screening`.
- PROBAST assessment → `meta-analysis-quality` (confirm tool choice).
- Pooling methods → `meta-analysis-synthesis`.
- Reporting with TRIPOD+AI → `meta-analysis-reporting`.
- This skill plans prediction model MA; it does not replace a biostatistician for
  complex pooling methods.
