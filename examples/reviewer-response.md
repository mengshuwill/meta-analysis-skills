# Example: Reviewer response strategies

## Input
```
审稿人意见：
1. "Why did you use univariate pooling? The bivariate model is standard for DTA."
2. "The heterogeneity is too high (I² > 85%) to justify pooling. This MA should not have been done."
3. "You did not assess GRADE. This is required for clinical recommendations."
4. "The search date is over 12 months old. The review is already out of date."
```

## Expected output shape

```text
Reviewer Response Strategy

Comment 1: Univariate pooling
- Strategy: Acknowledge error. Re-analyze with bivariate model (Reitsma) or HSROC.
  This is a fatal flaw -- must fix, cannot argue.
- Feasible analysis: Re-run with R mada::reitsma() or Stata midas.
- If not feasible: State why bivariate model fails (e.g., convergence), use
  HSROC as alternative, acknowledge as limitation that univariate was used as
  fallback after bivariate failure (only if true).

Comment 2: Heterogeneity too high
- Strategy: Do not argue that "high heterogeneity is expected in AI studies."
  Instead: (a) present pre-specified subgroup analyses, (b) present meta-regression
  if powered, (c) present prediction region to show where future studies fall,
  (d) present sensitivity analyses excluding outliers, (e) acknowledge that
  heterogeneity limits interpretability, (f) frame as "exploratory" if warranted.
- Feasible analysis: Subgroup by AI architecture, study design, external validation.
  Report prediction region.
- Fallback: Acknowledge limitation, describe heterogeneity patterns narratively,
  downgrade conclusions.

Comment 3: No GRADE
- Strategy: If possible, add GRADE assessment. If GRADE for DTA is not fully
  developed: state that GRADE for diagnostic accuracy is an emerging methodology,
  cite QUADAS-2 as the ROB assessment, describe certainty narratively.
- Feasible: Add GRADE using GRADEpro GDT or GRADE for DTA framework.
- Fallback: State that GRADE methodology for DTA meta-analyses is still evolving
  (cite Cochrane DTA guidance), describe certainty of evidence qualitatively.

Comment 4: Search out of date
- Strategy: Re-run the search. This is a factual issue -- must update.
- Feasible analysis: Re-run original search strategy in all databases with date
  filter from original search date to present. Screen new results. Add to PRISMA
  flow. If new studies found: extract, re-assess ROB, update pooled estimates.
- Fallback: If cannot update immediately: acknowledge limitation, state that
  search update is planned, note that AI imaging is a fast-moving field, downgrade
  conclusions about currency.

General rebuttal principles
- Every change: cite manuscript location (section, page, line)
- Never promise analyses you cannot perform
- Acknowledge valid criticisms honestly
- Do not argue away methodological flaws
```

## Forbidden behavior
- Do not suggest arguing that univariate pooling is acceptable
- Do not suggest dismissing heterogeneity concerns
- Do not claim GRADE is irrelevant
- Do not suggest the search date doesn't matter
