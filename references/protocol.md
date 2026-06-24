# 方案

Use this file to develop a meta-analysis protocol per PRISMA-P 2015, register on PROSPERO, and pre-specify all analysis decisions before seeing extracted data.

## Protocol development

```text
Protocol status
- PROSPERO registration: [submitted / registered / in preparation / not applicable]
- PROSPERO ID (if registered):
- PRISMA-P compliance: [audit summary]
- Protocol date:
- Any amendments: [date + rationale]

Review team
- Reviewer 1:
- Reviewer 2:
- Third reviewer (conflict resolution):
- Information specialist / librarian (search):
- Statistician (synthesis):
- Content expert:
```

## PRISMA-P key elements

| PRISMA-P section | What to pre-specify |
|---|---|
| Administrative | Title, registration, amendments, funding |
| Introduction | Rationale, objectives, review question (PICO/PPDRO) |
| Eligibility criteria | Study designs, participants, index test, reference standard, outcomes |
| Information sources | Databases, grey literature, trial registries, contact with authors |
| Search strategy | At least one full database strategy, PRESS peer review |
| Study records | Screening method, extraction method, data management |
| Outcomes | Primary and secondary, effect measures, metric |
| Risk of bias | Tool, number of assessors, how disagreements resolved |
| Synthesis | Model, heterogeneity measures, subgroup/meta-regression, sensitivity |
| Meta-bias | Publication bias method, selective reporting assessment |
| Confidence | GRADE or similar approach |

## A priori analysis plan

Must be declared before seeing extracted data:

```text
Primary synthesis
- Model: [bivariate random-effects / HSROC / other]
- Software and package:
- Metric: [sensitivity & specificity / DOR / AUC / c-index]
- Method for confidence intervals:
- Continuity correction (if zero cells): [0.5 / other / none]

Heterogeneity assessment
- Visual: [forest plot / SROC with prediction region]
- Statistical: [I-squared / tau-squared / Cochran's Q]
- Threshold effect: [HSROC beta / Spearman correlation / visual SROC]

Subgroup analyses (pre-specified)
- [variable 1]: [rationale and expected direction]
- [variable 2]: [rationale and expected direction]

Meta-regression (pre-specified, if n >= 10)
- [covariate 1]: [rationale]
- [covariate 2]: [rationale]

Sensitivity analyses (pre-specified)
- [exclude high-ROB studies]
- [exclude outlier studies]
- [alternate continuity correction]
- [alternate model specification]

Publication bias
- Method: [Deeks' funnel plot asymmetry test / contour-enhanced funnel / other]
- If >= 10 studies:
- If < 10 studies: state limited power
```

## Protocol deviations log

Document any post-hoc changes transparently:

```text
Protocol deviations
| Date | Original plan | Change | Rationale | Impact |
|---|---|---|---|---|
```

## Common protocol pitfalls

| Pitfall | Consequence | Prevention |
|---|---|---|
| Too many subgroup analyses | Multiple testing, false positives | Limit to 3-5, pre-specify, report all |
| Meta-regression with too few studies | Overfitting, spurious findings | Require >= 10 studies per covariate |
| No PROSPERO registration | Reviewers flag, journal may reject | Register before screening starts |
| Protocol too vague ("we will explore heterogeneity") | Cannot distinguish a priori from post-hoc | Pre-specify subgroup variables and direction |
| No sensitivity analyses | Cannot assess robustness | Plan at minimum: ROB exclusion + alternate model |
| Changing primary outcome after seeing data | Selective reporting, biased conclusions | Lock primary outcome in protocol |

## Output

```text
Protocol Summary
- Review title:
- PROSPERO ID: [if registered]
- PRISMA-P compliance: [summary of PRESENT/PARTIAL/MISSING]

Review question (PICO/PPDRO)
- [condensed from question module]

A priori analysis plan
- Primary synthesis model:
- Heterogeneity assessment:
- Subgroup analyses: [list]
- Meta-regression: [list, if applicable]
- Sensitivity analyses: [list]
- Publication bias method:

Protocol deviations
- [document any changes from original protocol]

Protocol gaps
- [missing pre-specifications that must be addressed]

Author input needed
- [missing facts only the author can supply]
```
