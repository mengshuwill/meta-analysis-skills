---
name: meta-analysis-bias
description: "Assess publication bias and small-study effects in imaging AI meta-analyses. Apply Deeks' funnel plot asymmetry test for DTA reviews, contour-enhanced funnel plots, trim-and-fill sensitivity analysis, and selective reporting assessment. Use when the user asks about publication bias, Deeks' test, funnel plot, small-study effects, \"发表偏倚怎么评估？\", \"为什么不能用Egger's test？\", \"Deeks' test怎么做？\", or needs to report publication bias per PRISMA. Produces publication bias assessment with test results, funnel plot specification, and interpretation. Never fabricates test statistics or funnel plot data."
---

# Publication Bias & Small-Study Effects (发表偏倚)

## Overview

Use this skill to assess publication bias and small-study effects in imaging AI
meta-analyses. The methods differ fundamentally between DTA and prediction model
reviews. Using the wrong test -- especially Egger's test for DTA -- produces
invalid results.

## Core stance

- **Deeks' test for DTA, not Egger's.** Egger's regression test was developed for
  intervention meta-analyses and performs poorly for DTA. Deeks' funnel plot
  asymmetry test (Deeks et al., 2005) is the validated method for diagnostic
  accuracy reviews.
- **Funnel plot asymmetry has multiple causes.** Publication bias (small negative
  studies unpublished), small-study effects (small studies use better methods or
  simpler cases), and genuine heterogeneity can all produce asymmetry. Do not
  attribute asymmetry solely to publication bias.
- **Low power when studies are few.** Deeks' test and funnel plots have low power
  with < 10 studies. A non-significant test does not rule out publication bias.
  State the limited power explicitly.
- **Selective reporting is separate from publication bias.** Within-study selective
  reporting (reporting the best threshold, omitting calibration results) is assessed
  during ROB (QUADAS-2/PROBAST), not during publication bias analysis.
- **Contour-enhanced funnel plots add information.** Standard funnel plots show
  asymmetry. Contour-enhanced plots show whether asymmetry is in regions of
  statistical significance -- suggestive of publication bias, though not definitive.
- **Integrity.** Never fabricate Deeks' test p-values, funnel plot data, or
  trim-and-fill results.

## When to use

- "Assess publication bias in my DTA meta-analysis." / "帮我评估发表偏倚。"
- "Should I use Deeks' test or Egger's test?" / "为什么DTA不能用Egger's test？"
- "How do I interpret an asymmetric funnel plot?"
- "What if I have fewer than 10 studies for publication bias assessment?"
- After synthesis, before reporting.

## When to open extra files

| File | Open when |
|---|---|
| `references/synthesis.md` | Publication bias methods and reporting templates |
| `references/sources.md` | Deeks' test, funnel plot references |

## Workflow

1. **Select the method** -- DTA: Deeks' funnel plot asymmetry test. Prediction model:
   standard funnel plot of c-index with Egger-type test (use with caution). State
   the method and its limitations.
2. **Check study count** -- if < 10 studies, warn about low power. If < 5 studies,
   state that publication bias cannot be meaningfully assessed.
3. **Run Deeks' test** -- regress log(DOR) against effective sample size. Report
   p-value. p < 0.10 suggests funnel plot asymmetry (not p < 0.05, per Deeks).
4. **Generate funnel plot** -- x-axis: log(DOR), y-axis: 1/root(effective sample
   size). Add contour enhancement (shading for p=0.01, p=0.05, p=0.10 regions).
5. **Run sensitivity analysis** -- trim-and-fill: estimate number of missing studies,
   adjusted pooled estimate. Compare to primary analysis.
6. **Interpret** -- is there evidence of asymmetry? If yes, what are alternative
   explanations (small-study effects, genuine heterogeneity)? How robust is the
   primary result to potential missing studies?
7. **Return** publication bias assessment + test results + funnel plot spec +
   interpretation.

## Output contract

1. **`Publication bias method`** -- Deeks' test (DTA) or alternative, with citation
   and rationale.
2. **`Study count and power`** -- n studies, power statement, limitations if < 10.
3. **`Deeks' test results`** -- p-value, interpretation (p < 0.10 threshold).
4. **`Funnel plot specification`** -- axes, contour shading, data points.
5. **`Sensitivity analysis`** -- trim-and-fill: estimated missing studies, adjusted
   pooled estimate, comparison to primary.
6. **`Interpretation`** -- asymmetry assessment, alternative explanations, impact
   on conclusions.
7. **`Author input needed`** -- confirm test results, provide software output.

## Quality bar

A good publication bias assessment reads like a Cochrane DTA bias section: it uses
the correct test (Deeks' for DTA), reports p < 0.10 threshold, shows a
contour-enhanced funnel plot, tests sensitivity with trim-and-fill, states power
limitations honestly, and does not attribute asymmetry solely to publication bias
without considering alternative explanations.

## Handoffs

- Synthesis results (DOR, effective sample size) → `meta-analysis-synthesis`.
- Heterogeneity results inform alternative explanations → `meta-analysis-heterogeneity`.
- ROB assessment (selective reporting domain) → `meta-analysis-quality`.
- Bias results feed manuscript Discussion → `meta-analysis-reporting`.
- This skill assesses publication bias; it does not guarantee absence of bias.
