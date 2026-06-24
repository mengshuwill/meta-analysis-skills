---
name: meta-analysis-heterogeneity
description: "Explore between-study heterogeneity in imaging AI meta-analyses. Conduct pre-specified subgroup analyses, meta-regression with study-level covariates, sensitivity analyses (ROB exclusion, leave-one-out, alternate model), and Baujat plot for influential studies. Use when the user asks about heterogeneity, subgroup analysis, meta-regression, I-squared, sensitivity analysis, \"异质性很大怎么办？\", \"亚组分析怎么做？\", \"meta-regression怎么做？\", or needs to explain heterogeneity to reviewers. Produces heterogeneity exploration plan with subgroup/meta-regression results and sensitivity analysis. Never fabricates heterogeneity statistics or invents post-hoc explanations."
---

# Heterogeneity Exploration & Sensitivity Analysis (异质性探索)

## Overview

Use this skill to explore, explain, and assess the robustness of between-study
heterogeneity. Heterogeneity is expected in imaging AI meta-analyses -- different
populations, scanners, model architectures, and thresholds produce genuine variation.
The goal is not to eliminate heterogeneity but to understand it and bound the
conclusions accordingly.

## Core stance

- **Heterogeneity is information, not noise.** Between-study variation in diagnostic
  performance tells you about generalizability. Explore it, don't hide it.
- **Visual before statistical.** Start with the forest plot and SROC. Are there
  visible outliers? Does the SROC show a clear threshold effect? Is heterogeneity
  in sensitivity or specificity or both?
- **Pre-specified subgroups, not post-hoc fishing.** Subgroup analyses and
  meta-regression covariates must be declared in the protocol. Post-hoc exploration
  is allowed but must be labeled as exploratory.
- **10 studies per covariate minimum for meta-regression.** With fewer, the risk of
  overfitting and spurious findings is high. Report meta-regression with < 10 studies
  only as hypothesis-generating.
- **Sensitivity analysis tests robustness, not correctness.** Excluding high-ROB
  studies, changing continuity correction, using an alternate model -- these show
  whether the primary result is fragile. A fragile result needs honest reporting.
- **Integrity.** Never fabricate heterogeneity statistics, subgroup differences, or
  sensitivity results. Never present post-hoc findings as pre-specified.

## When to use

- "My I-squared is 90% -- what do I do?" / "异质性很大怎么办？"
- "How do I run subgroup analysis for my DTA meta-analysis?"
- "Can I do meta-regression with 8 studies?"
- "What sensitivity analyses should I report?"
- After primary synthesis (from `meta-analysis-synthesis`), before reporting.

## When to open extra files

| File | Open when |
|---|---|
| `references/synthesis.md` | Heterogeneity reporting templates and sensitivity analysis designs |
| `references/sources.md` | I-squared, Cochran's Q, meta-regression references |

## Workflow

1. **Characterize the heterogeneity** -- I² for sensitivity, I² for specificity,
   tau², between-study correlation, SROC prediction region width. Visual inspection
   of forest and SROC.
2. **Run pre-specified subgroup analyses** -- for each pre-specified variable:
   separate bivariate model per subgroup, report summary estimates with CIs, test
   for subgroup differences (likelihood ratio test or meta-regression).
3. **Run pre-specified meta-regression** -- if >= 10 studies per covariate: bivariate
   model with covariate on sensitivity, specificity, or both. Report coefficient,
   95% CI, p-value, residual I².
4. **Run sensitivity analyses** -- (a) exclude high-ROB studies, (b) exclude
   outlier studies (visually identified), (c) alternate continuity correction,
   (d) leave-one-out, (e) alternate model (HSROC if bivariate primary).
5. **Assess influence** -- Baujat plot to identify studies that contribute
   disproportionately to heterogeneity and to the pooled estimate.
6. **Interpret** -- what drives heterogeneity? Is the primary result robust to
   sensitivity analyses? What cannot be explained with available covariates?
7. **Return** heterogeneity characterization + subgroup/meta-regression results +
   sensitivity analyses + interpretation.

## Output contract

1. **`Heterogeneity characterization`** -- I² per parameter, tau², prediction
   region description, visual assessment.
2. **`Subgroup analyses`** -- per pre-specified variable: n studies per subgroup,
   summary sensitivity/specificity, test for difference.
3. **`Meta-regression`** (if applicable) -- covariates, coefficients, 95% CI,
   p-values, residual I², with warning if < 10 studies per covariate.
4. **`Sensitivity analyses`** -- per analysis: n studies, summary estimates,
   comparison to primary analysis, conclusion about robustness.
5. **`Influential study assessment`** -- Baujat plot interpretation.
6. **`Interpretation`** -- what drives heterogeneity, what remains unexplained,
   implications for conclusions.
7. **`Author input needed`** -- confirm subgroup variable definitions, verify
   covariate extraction, adjudicate borderline cases.

## Quality bar

A good heterogeneity exploration reads like a Cochrane DTA results section: it starts
with visual inspection, reports pre-specified subgroups with tests of interaction,
uses meta-regression only when adequately powered, tests robustness with multiple
sensitivity analyses, and honestly states what heterogeneity remains unexplained --
without fishing for significant subgroup effects.

## Handoffs

- Primary synthesis results → `meta-analysis-synthesis`.
- ROB results for sensitivity analysis → `meta-analysis-quality`.
- Subgroup/meta-regression variables from protocol → `meta-analysis-protocol`.
- Heterogeneity discussion feeds manuscript → `meta-analysis-reporting`.
- This skill explores heterogeneity; it does not eliminate it.
