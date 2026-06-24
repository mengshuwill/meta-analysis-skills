# 合成

Use this file to select and apply the correct statistical synthesis model for imaging AI meta-analyses. Covers bivariate model, HSROC, meta-regression, forest plots, SROC, and reporting of pooled estimates.

## Model selection

| Review type | Primary model | When to use alternative |
|---|---|---|
| DTA with >= 5 studies | Bivariate random-effects (Reitsma) | Use HSROC if threshold effect is the primary interest |
| DTA with >= 5 studies, varying thresholds | HSROC (Rutter & Gatsonis) | HSROC explicitly models threshold variation |
| DTA with < 5 studies | Bivariate or HSROC may not converge | Consider descriptive only; warn about model instability |
| DTA with comparative accuracy | Bivariate with covariate (test type) | QUADAS-C framework |
| Prediction model MA (AUC/c-index) | Random-effects meta-analysis of logit-transformed c-index | If calibration is the focus, pool calibration slopes |
| Prediction model MA (calibration) | Random-effects of observed:expected ratio or calibration slope | Different metrics, not pooled together |

## Bivariate random-effects model

The standard model for DTA meta-analysis (Reitsma et al., 2005):

```text
Bivariate model specification
- Models logit(sensitivity) and logit(specificity) simultaneously
- Accounts for within-study precision (binomial likelihood)
- Accounts for between-study correlation of sensitivity and specificity
- Produces: summary sensitivity, summary specificity, joint confidence region

When the model may fail
- Too few studies (< 4-5)
- Zero cells in many studies
- Sensitivity or specificity near 0 or 1 in all studies
- Extreme between-study heterogeneity
```

### Software options

| Software | Function/Package | Notes |
|---|---|---|
| R | `mada::reitsma()` | Standard implementation |
| R | `lme4::glmer()` | Manual GLMM specification |
| R | `metafor::rma.mv()` | Multivariate meta-analysis |
| R | `meta::metaprop()` | Univariate pooling only -- do NOT use for DTA |
| Stata | `midas` | Comprehensive DTA package |
| Stata | `metandi` | Bivariate model via `gllamm` |
| Stata | `megrlogit` | GLMM approach |
| Python | `statsmodels` | Limited DTA support; use R or Stata |

## HSROC model

Alternative to bivariate model when threshold variation is of primary interest (Rutter & Gatsonis, 2001):

```text
HSROC parameters
- Lambda (accuracy): overall test accuracy
- Theta (threshold): threshold parameter
- Beta (shape): asymmetry of SROC curve
- Sigma²_alpha (between-study variance in accuracy)
- Sigma²_theta (between-study variance in threshold)

Interpretation
- Beta = 0: symmetric SROC (sensitivity and specificity trade off equally)
- Beta > 0: SROC asymmetric (e.g., high sensitivity but low specificity region steeper)
- Large sigma²_theta: substantial threshold variation across studies
```

## Meta-regression

Explore heterogeneity by adding study-level covariates:

```text
Meta-regression covariates (pre-specified in protocol)
- Covariate 1: [e.g., AI architecture: CNN vs Transformer]
- Covariate 2: [e.g., external validation: yes vs no]
- Covariate 3: [e.g., study design: prospective vs retrospective]

Minimum studies
- Rule of thumb: >= 10 studies per covariate
- With < 10 studies: describe meta-regression as exploratory only
- With < 5 studies: do not attempt meta-regression
```

## Forest plot specification

For DTA meta-analysis:

```text
Forest plot contents
- Left panel: study label, TP/FP/FN/TN counts
- Right panel: sensitivity (95% CI) and specificity (95% CI)
- Bottom: summary sensitivity and specificity with 95% CI
- Annotations: n, prevalence per study
- Order: by sensitivity, by specificity, by weight, or by year

Optional additions
- Quality indicator (ROB color coding)
- Subgroup separators
- Heterogeneity statistics (I², tau²)
```

## SROC plot specification

```text
SROC plot contents
- X-axis: specificity (from 1.0 to 0.0) or false positive rate
- Y-axis: sensitivity (from 0.0 to 1.0)
- Each study: point proportional to study size
- Summary estimate: with 95% joint confidence region
- 95% prediction region (where future study's true value likely lies)
- HSROC curve (if HSROC used)

Do NOT
- Draw a single SROC curve through the summary point as if it's an operating curve
- Omit the prediction region when heterogeneity is present
- Label the SROC as "the summary ROC" -- it shows the trade-off, not a single point
```

## When NOT to pool

| Condition | Recommendation |
|---|---|
| Clinical heterogeneity too high (different populations, reference standards) | Do not pool; describe narratively |
| < 3 studies with usable data | Do not pool; describe individually |
| Different units of analysis mixed (patient vs lesion) | Separate analyses |
| Bivariate model fails to converge | Try HSROC; if still fails, consider univariate DOR or descriptive only |
| Studies use different reference standards | Subgroup by reference standard type; do not pool across |

## Reporting pooled estimates

```text
Required for DTA MA:
- Summary sensitivity (95% CI)
- Summary specificity (95% CI)
- Joint confidence region (or 95% CI for both)
- Prediction region (95%)
- Heterogeneity: I² for sensitivity, I² for specificity, tau²
- Correlation between logit(sensitivity) and logit(specificity) (from bivariate model)
- Number of studies and patients included

Required for prediction model MA:
- Summary c-index or AUC (95% CI)
- Prediction interval (95%)
- Heterogeneity: I², tau²
- If calibration pooled: summary calibration slope or O:E ratio (95% CI)

Required for meta-regression:
- Coefficient (95% CI) for each covariate
- p-value (or better: likelihood ratio test)
- Residual heterogeneity after adding covariate
- R² analog (proportion of between-study variance explained)

Template sentence:
"In the bivariate random-effects model, pooled sensitivity was [value] (95% CI:
[low, high]; I² = [value]%) and pooled specificity was [value] (95% CI: [low, high];
I² = [value]%). The 95% prediction region was [broad/narrow], indicating
[substantial/moderate/minimal] between-study heterogeneity."
```

## Output

```text
Synthesis Results
- Model: [bivariate / HSROC / meta-regression / random-effects]
- Software: [R/Stata package, version]
- Number of studies: [in quantitative synthesis]
- Number of patients:

Pooled estimates
| Parameter | Estimate | 95% CI | 95% Prediction region | I² | tau² |

Heterogeneity assessment
- Visual inspection: [forest plot description / SROC shape]
- Statistical: [I² values, Cochran's Q, between-study correlation]
- Threshold effect: [HSROC beta, visual SROC assessment]

Meta-regression (if applicable)
| Covariate | Coefficient | 95% CI | p | Residual I² |

Sensitivity analyses
| Analysis | Studies (n) | Sensitivity (95% CI) | Specificity (95% CI) |

Publication bias
- Method: [Deeks' / funnel / not assessed]
- Result:
- Interpretation:

Key limitations
- [e.g., small number of studies, wide prediction region, model convergence issues]

Ready-to-use text
[Results paragraph; only when sufficient data supplied]

Author input needed
- [confirm model choice, verify extracted data, interpret heterogeneity]
```
