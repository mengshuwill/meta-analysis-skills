---
name: meta-analysis-synthesis
description: "Select and apply the correct statistical synthesis model for imaging AI meta-analyses. Bivariate random-effects model and HSROC for DTA reviews, random-effects pooling for prediction model reviews, meta-regression for heterogeneity exploration. Use when the user asks about statistical pooling, bivariate model, HSROC, forest plot, SROC, meta-regression, \"bivariate model怎么做？\", \"HSROC和bivariate有什么区别？\", \"怎么画SROC？\", or needs to pool extracted data. Produces synthesis specification with model choice rationale, software code template, and reporting guidance. Never fabricates pooled estimates, confidence intervals, or heterogeneity statistics."
---

# Statistical Synthesis (统计合成)

## Overview

Use this skill to select, apply, and report the correct statistical model for imaging
AI meta-analyses. The model choice is determined by the review type (DTA vs prediction
model), the number of studies, the heterogeneity pattern, and the unit of analysis.
Applying the wrong model -- especially univariate pooling of sensitivity and specificity
separately for DTA -- produces invalid results.

## Core stance

- **Bivariate model or HSROC for DTA. Never univariate.** Sensitivity and specificity
  are correlated across studies (the threshold effect). Pooling them separately
  ignores this correlation and produces biased estimates. The bivariate random-effects
  model (Reitsma et al., 2005) or HSROC (Rutter & Gatsonis, 2001) is required.
- **Model choice depends on the question.** Use bivariate when the primary interest is
  summary sensitivity and specificity. Use HSROC when the primary interest is the
  SROC curve and threshold variation. They are mathematically equivalent in many
  cases but parameterize differently.
- **Random-effects, not fixed-effect.** Between-study heterogeneity is the expectation
  in imaging AI meta-analyses. A fixed-effect model assumes all studies estimate the
  same true value -- almost never true for AI studies with different populations,
  scanners, and model architectures.
- **Prediction regions, not just confidence intervals.** The 95% confidence region
  describes where the summary point is likely to be. The 95% prediction region
  describes where a future study's true value is likely to fall. Report both.
- **Meta-regression requires enough studies.** Rule of thumb: >= 10 studies per
  covariate. With fewer, label as exploratory and do not draw strong conclusions.
- **When the model fails, say so.** Bivariate models can fail to converge with too
  few studies, too many zero cells, or extreme values. If the model fails, try
  HSROC, or fall back to a univariate DOR with clear limitations stated.
- **Integrity.** Never fabricate pooled estimates, confidence intervals, prediction
  regions, or heterogeneity statistics.

## When to use

- "Pool my extracted 2x2 tables with a bivariate model." / "用bivariate model帮我pool数据。"
- "Should I use bivariate or HSROC for my DTA meta-analysis?"
- "How do I run a bivariate model in R/Stata?"
- "What is a prediction region and when do I report it?"
- "How many studies do I need for meta-regression?"
- After extraction and quality assessment, before reporting.

## When to open extra files

| File | Open when |
|---|---|
| `references/synthesis.md` | Quick model selection guide and reporting templates |
| `references/sources.md` | Reitsma, Rutter & Gatsonis, Deeks references |
| `scripts/forest_data_export.py` | Exporting synthesis results for plotting |

## Workflow

1. **Confirm review type and extracted data** -- DTA (2x2 tables) or prediction
   model (c-index, calibration). Number of studies, unit of analysis, heterogeneity
   pattern from visual inspection.
2. **Select the model** -- bivariate or HSROC for DTA. Random-effects of transformed
   c-index for prediction model. State the rationale.
3. **Choose software** -- R (`mada`, `lme4`, `metafor`) or Stata (`midas`, `metandi`,
   `megrlogit`). Provide runnable code template.
4. **Run primary analysis** -- pooled sensitivity and specificity with 95% CI, joint
   confidence region, prediction region, between-study correlation, I², tau².
5. **Generate forest plot and SROC** -- specification for figures. Forest: per-study
   sensitivity/specificity + summary. SROC: studies + summary + confidence +
   prediction region.
6. **Run pre-specified subgroup/meta-regression** -- if >= 10 studies. Report
   coefficients, CIs, residual heterogeneity. If < 10, describe exploratory.
7. **Run sensitivity analyses** -- exclude high-ROB, alternate continuity correction,
   leave-one-out, alternate model specification.
8. **Return** synthesis results + code + figure specifications + interpretation.

## Output contract

1. **`Model specification`** -- model type, software, package, version, rationale.
2. **`Primary synthesis`** -- summary sensitivity (95% CI), summary specificity
   (95% CI), joint confidence region, prediction region, between-study correlation,
   I², tau².
3. **`Forest plot specification`** -- study-level data, summary, formatting.
4. **`SROC plot specification`** -- data points, summary point, confidence region,
   prediction region, HSROC curve (if applicable).
5. **`Meta-regression results`** (if applicable) -- covariates, coefficients, CIs,
   p-values, residual heterogeneity.
6. **`Sensitivity analyses`** -- per-analysis results, comparison to primary.
7. **`Code template`** -- runnable R or Stata code with placeholders for data.
8. **`Interpretation`** -- what the results mean, bounded by heterogeneity and ROB.
9. **`Author input needed`** -- confirm model choice, verify extracted data, provide
   specific software access.

## Quality bar

A good synthesis reads like a Cochrane DTA statistical methods section: the model is
correct for the data type, the code is reproducible, both confidence and prediction
regions are reported, heterogeneity is explored with pre-specified methods, sensitivity
analyses confirm robustness, and conclusions are bounded by the remaining uncertainty.

## Handoffs

- Extracted data → `meta-analysis-extraction`.
- ROB results constrain interpretation → `meta-analysis-quality`.
- Heterogeneity exploration → `meta-analysis-heterogeneity`.
- Publication bias assessment → `meta-analysis-bias`.
- Prediction model pooling → `meta-analysis-prediction`.
- Synthesis results feed manuscript → `meta-analysis-reporting`.
- This skill guides synthesis; it does not replace a statistician for complex models.
