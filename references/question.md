# 问题

Use this file to formulate a clear, answerable systematic review question for imaging AI diagnostic accuracy or prediction model meta-analyses.

## Review type classification

| Type | Question framework | What is being pooled | Primary tools |
|---|---|---|---|
| Diagnostic accuracy (DTA) | PICO: Population, Index test, Comparator/Reference standard, Outcome | Sensitivity, specificity, DOR, AUC | PRISMA-DTA, QUADAS-2, bivariate/HSROC |
| Prediction model | PPDRO: Population, Predictive model, Diagnostic/Prognostic outcome, Reference standard, Outcome measures | c-index, AUC, calibration slope, O:E ratio | PRISMA (modified), PROBAST, CHARMS |
| Comparative accuracy | PICOC: + Comparator test | Relative sensitivity/specificity, RDOR | QUADAS-C, bivariate with covariate |
| Overview of reviews | Broad PICO | Summary of existing SRs | AMSTAR-2, ROBIS, PRISMA 2020 |

## PICO formulation for DTA

```text
Population (P):
- Disease / clinical presentation:
- Setting (screening / diagnosis / staging / surveillance):
- Key inclusion criteria:
- Key exclusion criteria:

Index test (I):
- AI model type (CNN / Transformer / radiomics / foundation model):
- Imaging modality (CT / MRI / PET/CT / ultrasound / X-ray / multimodal):
- Task (detection / classification / segmentation / triage):
- Model input (2D / 3D / clinical variables / multi-modal):
- AI operating point (threshold, if applicable):

Reference standard (C):
- Type (pathology / expert consensus / follow-up / composite):
- Quality (blinding, independence from index test):
- Known limitations (sampling error, inter-reader variability):

Outcome (O):
- Primary: [sensitivity & specificity / AUC / DOR]
- Secondary: [PPV/NPV / likelihood ratios / subgroup performance]
- Clinical utility: [if calibration/DCA available]
```

## PPDRO formulation for prediction model MA

```text
Population (P):
- Target population and setting:
- Intended moment of model use:

Predictive model (P):
- Model type (regression / ML / DL / radiomics):
- Predictors used:
- Model output (risk score / probability / classification):

Diagnostic/Prognostic outcome (D):
- Outcome definition:
- Time horizon (if prognostic):

Reference standard (R):
- How outcome is determined:

Outcome measures (O):
- Discrimination: [c-index / AUC]
- Calibration: [calibration slope / O:E ratio / calibration plot]
- Clinical utility: [net benefit / decision curve]
```

## Question quality checklist

Before finalizing the question, verify:

- [ ] The question is answerable with existing published evidence
- [ ] The index test (AI model) is sufficiently homogeneous to pool
- [ ] The reference standard is consistent across expected studies
- [ ] The population is defined narrowly enough to interpret pooled estimates
- [ ] The outcome is reported in a way that enables meta-analysis (2x2 tables or AUC+CI)
- [ ] There are enough expected studies (rough estimate: >= 5 for simple MA, >= 10 for meta-regression)
- [ ] The review type is clearly DTA or prediction model (not both pooled together)

## Common pitfalls

| Pitfall | Why it matters | How to avoid |
|---|---|---|
| Pooling studies with different reference standards | Sensitivity/specificity defined against different truths | Require common reference standard or analyze subgroups |
| Mixing per-patient and per-lesion analysis | Inflates sample size, narrows CIs artifactually | Separate analyses or explicitly handle unit |
| Ignoring threshold variation | Sensitivity and specificity trade off; naive pooling confounds | Use HSROC or subgroup by threshold type |
| Overly broad population | Heterogeneity makes pooled estimate uninterpretable | Pre-specify subgroups, use narrow eligibility |
| Pooling different AI architectures as one test | Different model families have different performance profiles | Subgroup by architecture type |
| Including studies without usable 2x2 data | Cannot contribute to primary DTA synthesis | Document in PRISMA flow, contact authors |

## Output

```text
Review Question
- Review type: [DTA / prediction model / comparative / overview]
- Framework: [PICO / PPDRO / PICOC]

Population
- [detailed]

Index test / Predictive model
- [detailed]

Reference standard / Outcome
- [detailed]

Primary outcome
- [detailed with metric]

Eligibility criteria
- Inclusion:
- Exclusion:

Feasibility check
- Expected studies:
- Major heterogeneity concern:
- Minimum viable study count:
- Recommendation: [proceed / narrow scope / reconsider as scoping review]

Author input needed
- [missing facts only the author can supply]
```
