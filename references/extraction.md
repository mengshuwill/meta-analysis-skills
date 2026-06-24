# 提取

Use this file to design data extraction forms, construct 2x2 contingency tables for DTA meta-analysis, apply CHARMS/CHARMS-DTA for prediction model reviews, and ensure dual extraction quality.

## Extraction form design

### Study-level characteristics (all review types)

```text
Study characteristics
- First author, year:
- Study design: [retrospective / prospective / RCT]
- Country / region:
- Number of centers:
- Sample size (patients):
- Sample size (lesions, if applicable):
- Age (mean/median, range):
- Sex (% female):
- Disease prevalence in sample:
- Inclusion criteria:
- Exclusion criteria:
- Data source: [internal / public database / registry]
```

### Index test characteristics (imaging AI)

```text
AI model details
- Model type: [CNN / Transformer / radiomics / hybrid / other]
- Architecture: [specific name if applicable]
- Input: [2D / 3D / 2.5D / multimodal]
- Imaging modality: [CT / MRI / PET/CT / ultrasound / X-ray]
- Imaging protocol: [contrast / non-contrast / specific sequences]
- Pretraining: [ImageNet / self-supervised / none]
- Transfer learning: [yes / no, source]
- External validation: [yes / no, center/time separated]
- Threshold selection method: [Youden / pre-specified / optimal from data]
```

### Reference standard characteristics

```text
Reference standard
- Type: [pathology / expert consensus / follow-up / composite]
- Blinding to index test: [yes / no / unclear]
- Time between index test and reference: [days/months]
- Known limitations:
```

## 2x2 contingency table construction (DTA)

For each study and each reported operating point:

```text
Study: [author, year]
Threshold: [if multiple, select or document all]

|                     | Reference positive | Reference negative | Total |
|---------------------|-------------------|--------------------|-------|
| Index test positive | TP =              | FP =               |       |
| Index test negative | FN =              | TN =               |       |
| Total               |                   |                    |       |

Derived metrics
- Sensitivity: TP / (TP + FN) = [value] (95% CI: [lower, upper])
- Specificity: TN / (FP + TN) = [value] (95% CI: [lower, upper])
- Prevalence: (TP + FN) / N = [value]
```

### Handling multiple thresholds per study

| Strategy | When to use | How to report |
|---|---|---|
| Select most commonly reported threshold across studies | Homogeneous threshold reporting | State the chosen threshold in Methods |
| Select threshold closest to Youden index | Most studies report ROC | Report threshold selection rule |
| Include all thresholds with robust variance estimation | Many studies, many thresholds | Complex; consult statistician |
| HSROC to model threshold variation | Primary analysis when thresholds vary | HSROC beta parameter captures threshold effect |
| Contact authors for specific threshold | Missing data | Document attempt |

### Handling zero cells

| Situation | Recommended action |
|---|---|
| One zero cell | Add 0.5 continuity correction to all cells in that study |
| Two zero cells in same row/column | Flag as potentially unreliable study |
| Many zero cells | Consider whether study should be included in MA |
| All studies have zero cells in one direction | Bivariate model may fail; consult statistician |

## CHARMS extraction (prediction model reviews)

For prediction model systematic reviews:

```text
CHARMS domains (per Moons et al., 2014)
- Source of data:
- Participants:
- Outcome(s) to be predicted:
- Candidate predictors:
- Sample size:
- Missing data:
- Model development:
- Model performance:
- Model evaluation:
- Results:
- Interpretation and discussion:
```

## Dual extraction quality assurance

```text
Extraction quality
- Extractor 1:
- Extractor 2:
- Pilot extraction: [n studies, agreement assessment]
- Discrepancy resolution: [discussion -> third extractor]
- Agreement for 2x2 cells: [kappa / ICC / % agreement]
- Agreement for continuous variables: [ICC / mean difference]
```

## Common extraction pitfalls

| Pitfall | Consequence | Prevention |
|---|---|---|
| Single extractor | High risk of error per AMSTAR-2 | Dual independent extraction |
| Extracting per-lesion sensitivity as per-patient | Inflated estimates, unit-of-analysis error | Separate per-patient and per-lesion data |
| Extracting from abstract only | Incomplete or inflated results | Use full-text, supplement, contact authors |
| Not handling multiple publications of same cohort | Double-counting patients | Identify and link overlapping cohorts |
| Ignoring verification bias (partial reference standard) | Biased sensitivity/specificity | Flag studies with incomplete verification |
| Extracting test-set results when model selected on test set | Optimistic bias | Flag studies with test-set tuning |

## Output

```text
Extraction Protocol
- Review type: [DTA / prediction model]
- Extraction form: [CHARMS / CHARMS-DTA / custom]
- Extractors: [n, roles]
- Pilot agreement:

2x2 Table Summary
| Study | TP | FP | FN | TN | Sensitivity (95% CI) | Specificity (95% CI) | Threshold |

Extraction quality
- Dual extraction: [yes / no]
- Agreement:
- Discrepancy resolution method:

Data gaps
- [studies with missing data, contact attempts]

Extraction pitfalls identified
- [unit-of-analysis issues, verification bias, overlapping cohorts]

Author input needed
- [ambiguous data requiring author clarification, contact attempts]
```
