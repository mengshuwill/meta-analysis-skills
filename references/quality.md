# 质量

Use this file to apply QUADAS-2 for DTA studies, PROBAST for prediction model studies, or AMSTAR-2 for overviews of reviews. Assess risk of bias and applicability.

## Tool selection

| Review type | Primary tool | When to also use |
|---|---|---|
| Diagnostic accuracy MA | QUADAS-2 | QUADAS-C if comparative accuracy |
| Prediction model MA | PROBAST | PROBAST-AI for AI-specific concerns |
| Overview of reviews | AMSTAR-2 | ROBIS for risk of bias of included SRs |
| Mixed (DTA + prediction) | QUADAS-2 for DTA, PROBAST for prediction | Do not apply one tool to the wrong study type |

## QUADAS-2 application

### Four domains

| Domain | Risk of bias questions | Applicability questions |
|---|---|---|
| Patient selection | Was a consecutive or random sample enrolled? Was a case-control design avoided? Were inappropriate exclusions avoided? | Do included patients match the review question? |
| Index test | Was the index test interpreted without knowledge of the reference standard? Was the threshold pre-specified? | Does the index test (AI model) match the review question? |
| Reference standard | Is the reference standard likely to correctly classify the target condition? Was the reference standard interpreted without knowledge of the index test? | Does the reference standard match the review question? |
| Flow and timing | Was the interval between index test and reference standard appropriate? Did all patients receive the same reference standard? Were all patients included in the analysis? | N/A |

### Signaling questions for imaging AI

Additional considerations beyond standard QUADAS-2:

| Domain | AI-specific signaling question |
|---|---|
| Patient selection | Was the AI model tested on a temporally or geographically separate cohort? Was test data used for model selection? |
| Index test | Was the AI model frozen before evaluation? Was the operating threshold pre-specified? Were the training data independent of test data? |
| Reference standard | Did the reference standard use AI-assisted interpretation without acknowledging it? |
| Flow and timing | Were patients excluded because the AI model failed to produce an output? |

### QUADAS-2 judgment

```text
QUADAS-2 Summary

Study: [author, year]

Risk of Bias
| Domain | Judgment | Rationale |
|---|---|---|
| Patient selection | LOW / HIGH / UNCLEAR | [specific reason] |
| Index test | LOW / HIGH / UNCLEAR | [specific reason] |
| Reference standard | LOW / HIGH / UNCLEAR | [specific reason] |
| Flow and timing | LOW / HIGH / UNCLEAR | [specific reason] |

Applicability
| Domain | Judgment | Rationale |
|---|---|---|
| Patient selection | LOW / HIGH / UNCLEAR | [specific reason] |
| Index test | LOW / HIGH / UNCLEAR | [specific reason] |
| Reference standard | LOW / HIGH / UNCLEAR | [specific reason] |
```

## PROBAST application

### Four domains for prediction model studies

| Domain | Key questions |
|---|---|
| Participants | Were appropriate data sources used? Were inclusions/exclusions appropriate? |
| Predictors | Were predictors defined and assessed similarly? Were predictors assessed without knowledge of outcome? |
| Outcome | Was the outcome determined appropriately? Was the outcome pre-specified? |
| Analysis | Were there a reasonable number of participants with the outcome? Were continuous predictors handled appropriately? Was missing data handled appropriately? Was overfitting accounted for? |

### PROBAST judgment

```text
PROBAST Summary

Study: [author, year]

| Domain | ROB Judgment | Rationale |
|---|---|---|
| Participants | LOW / HIGH / UNCLEAR | |
| Predictors | LOW / HIGH / UNCLEAR | |
| Outcome | LOW / HIGH / UNCLEAR | |
| Analysis | LOW / HIGH / UNCLEAR | |

Overall ROB: LOW / HIGH / UNCLEAR
(Overall = HIGH if any domain is HIGH; LOW if all domains are LOW)
```

## AMSTAR-2 application (for overview of reviews)

### Critical domains

| # | Critical domain | Weakness |
|---|---|---|
| 2 | Protocol registered before conduct | No PROSPERO registration |
| 4 | Comprehensive literature search | Only PubMed searched |
| 7 | List of excluded studies with reasons | No exclusion reasons |
| 9 | Satisfactory ROB assessment | No ROB tool used |
| 11 | Appropriate meta-analysis methods | Wrong model or no heterogeneity |
| 13 | ROB accounted for in interpretation | ROB not discussed |
| 15 | Publication bias assessed | No publication bias assessment |

### AMSTAR-2 overall rating

| Rating | Criteria |
|---|---|
| High | No or one non-critical weakness |
| Moderate | More than one non-critical weakness |
| Low | One critical flaw |
| Critically low | More than one critical flaw |

## Inter-rater agreement for quality assessment

```text
Quality assessment agreement
- Assessor 1:
- Assessor 2:
- Pilot: [n studies, discuss disagreements]
- Domain-level agreement (kappa):
  - Patient selection: [value]
  - Index test: [value]
  - Reference standard: [value]
  - Flow and timing: [value]
- Overall ROB agreement: [kappa / %]
```

## Sensitivity analysis based on ROB

Pre-specify in protocol:

```text
Sensitivity analysis excluding high-ROB studies
- Primary analysis: all studies
- Sensitivity: exclude studies with HIGH ROB in any domain
- Sensitivity: exclude studies with HIGH ROB in >= 2 domains
- Compare direction and magnitude of pooled estimates
```

## Common quality assessment pitfalls

| Pitfall | Consequence | Prevention |
|---|---|---|
| Single assessor | Unreliable judgments | Dual independent assessment |
| No pilot | High disagreement, rework | Pilot 2-3 studies together |
| Judging reporting quality as ROB | Inflated ROB for poorly reported but well-conducted studies | Distinguish "unclear" from "high" |
| Ignoring applicability | Review may not apply to target population | Assess applicability separately from ROB |
| Wrong tool for study type | Invalid assessment | Verify review type -> tool mapping |
| Not documenting rationale | Cannot defend judgments to reviewers | Specific reasons for each judgment |

## Output

```text
Risk of Bias Assessment
- Tool: [QUADAS-2 / PROBAST / AMSTAR-2]
- Assessors: [n, roles]
- Pilot: [n studies]
- Agreement: [kappa or % per domain]

Domain Summary
| Domain | Low ROB (n/%) | High ROB (n/%) | Unclear (n/%) | Key concerns |

Study-Level Summary
| Study | Overall ROB | Critical domain(s) | Rationale summary |

Sensitivity Analysis
- Primary: [all studies, n]
- Sensitivity 1: [exclude HIGH ROB, n remaining]
- Sensitivity 2: [other exclusion rule]

Reporting
- ROB figure: [stacked bar chart per domain]
- Applicability figure: [stacked bar chart per domain]
- Study-level table: [supplement]

Author input needed
- [ambiguous judgments requiring author clarification]
```
