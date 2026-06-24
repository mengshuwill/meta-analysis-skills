# 报告

Use this file to structure a PRISMA-compliant manuscript for imaging AI diagnostic accuracy or prediction model systematic reviews and meta-analyses.

## PRISMA checklist selection

| Review type | Primary checklist | Additional checklists |
|---|---|---|
| DTA systematic review | PRISMA-DTA 2018 (27 items) | PRISMA 2020 (core), PRISMA-Abstracts |
| Prediction model SR | PRISMA 2020 (27 items) | TRIPOD+AI (primary study reporting) |
| DTA + AI specific | PRISMA-DTA 2018 + PRISMA-AI | CLAIM 2024 (primary study context) |
| Overview of reviews | PRISMA 2020 | AMSTAR-2 (quality), ROBIS (risk of bias) |
| Update of SR | PRISMA 2020 | PRISMA-S (search update documentation) |

## PRISMA 2020 core items (selected critical items)

| Item | Section | Critical check |
|---|---|---|
| Title (#1) | Title | Identify as systematic review, meta-analysis, or both |
| Abstract (#2) | Abstract | Structured per PRISMA 2020 abstract checklist |
| Rationale (#3) | Introduction | Explicit rationale in context of existing knowledge |
| Objectives (#4) | Introduction | Explicit statement of objectives including PICO |
| Eligibility criteria (#5) | Methods | Inclusion and exclusion criteria |
| Information sources (#6) | Methods | All databases, registers, websites, citation searching |
| Search strategy (#7) | Methods | Full search strategy for at least one database |
| Selection process (#8) | Methods | How many reviewers, independent screening, conflict resolution |
| Data collection (#9) | Methods | Extraction method, dual extraction, pilot, missing data |
| Data items (#10) | Methods | All variables for which data were sought |
| Study risk of bias (#11) | Methods | ROB tool, number of assessors, domains |
| Effect measures (#12) | Methods | For each outcome: metric, method of synthesis |
| Synthesis methods (#13) | Methods | Model, heterogeneity, sensitivity, publication bias |
| Certainty assessment (#15) | Methods | GRADE or similar approach |
| Study selection (#16) | Results | PRISMA flow diagram |
| Study characteristics (#17) | Results | Table 1 equivalent |
| Risk of bias (#18) | Results | Per-study and per-domain ROB |
| Results of syntheses (#20) | Results | All planned syntheses, heterogeneity, sensitivity |
| Reporting biases (#21) | Results | Publication bias assessment |
| Certainty of evidence (#22) | Results | GRADE summary |
| Discussion (#23) | Discussion | Summary of evidence, limitations, implications |
| Registration (#24) | Other | PROSPERO ID and any amendments |
| Support (#25) | Other | Funding |
| Competing interests (#26) | Other | Declaration |
| Data/code availability (#27) | Other | Where data and code can be accessed |

## PRISMA-DTA additional items

| Item | Section | DTA-specific check |
|---|---|---|
| DTA #1 | Title/Abstract | Identify as DTA meta-analysis |
| DTA #4 | Objectives | State index test, reference standard, target condition |
| DTA #5 | Eligibility | DTA-specific: study designs, index test threshold |
| DTA #9 | Data items | 2x2 table data, threshold, unit of analysis |
| DTA #11 | ROB | QUADAS-2 with signaling questions stated |
| DTA #12 | Synthesis | Bivariate model or HSROC specified |
| DTA #19 | Study results | Sensitivity, specificity, CIs per study |
| DTA #20 | Synthesis | Summary sensitivity/specificity, SROC, prediction region |
| DTA #27 | Abstract | Sensitivity, specificity, CIs in abstract |

## Manuscript structure

```text
Title
- Identify as: "systematic review and meta-analysis"
- Include: index test, reference standard, target condition
- Example: "Diagnostic Accuracy of Deep Learning for [condition] on [modality]:
  A Systematic Review and Meta-Analysis"

Abstract (structured per PRISMA-DTA)
- Background: 1-2 sentences
- Methods: databases, search date, eligibility, ROB tool, synthesis model
- Results: studies, patients, pooled sensitivity (95% CI), pooled specificity
  (95% CI), key heterogeneity findings
- Conclusions: bounded to evidence level
- Registration: PROSPERO ID

Introduction
- Clinical context and burden of target condition
- Current diagnostic pathway and limitations
- AI as index test: rationale and evidence gap
- Objective: explicit PICO question

Methods
- Protocol and registration
- Eligibility criteria
- Information sources and search strategy
- Study selection (screening process)
- Data extraction (items, process)
- Risk of bias assessment (QUADAS-2/PROBAST)
- Statistical analysis (synthesis model, heterogeneity, sensitivity, bias)

Results
- Study selection (PRISMA flow)
- Study characteristics (Table 1)
- Risk of bias (per-domain figure, per-study supplement)
- Primary synthesis (sensitivity, specificity, SROC)
- Heterogeneity exploration (subgroup, meta-regression)
- Sensitivity analyses
- Publication bias
- Certainty of evidence (GRADE, if applicable)

Discussion
- Summary of main findings
- Comparison with existing literature
- Strengths of this review
- Limitations (search, ROB, heterogeneity, small-study effects)
- Implications for clinical practice (bounded)
- Implications for future research

Other sections
- Funding
- Registration (PROSPERO ID)
- Data/code availability
- Author contributions
- Competing interests
- Acknowledgments
```

## Table design

### Table 1: Study characteristics

| Column | Content |
|---|---|
| Study | First author, year |
| Country | Country/region |
| Design | Retrospective / prospective / RCT |
| Patients (n) | Sample size |
| Prevalence | Disease prevalence (%) |
| Modality | CT / MRI / PET/CT / etc. |
| AI model | CNN / Transformer / radiomics / etc. |
| Input | 2D / 3D / multimodal |
| Reference standard | Pathology / consensus / follow-up |
| Sensitivity (%) | With 95% CI |
| Specificity (%) | With 95% CI |
| ROB | Overall QUADAS-2 / PROBAST judgment |

### Table 2: Synthesis results

| Analysis | Studies (n) | Sensitivity (95% CI) | Specificity (95% CI) | I² | Notes |
|---|---|---|---|---|---|

### Table 3: Subgroup/meta-regression

| Subgroup | Studies (n) | Sensitivity (95% CI) | Specificity (95% CI) | p for difference |

## Figure design

| Figure | Type | Contents |
|---|---|---|
| Figure 1 | PRISMA flow diagram | Identification, screening, eligibility, included |
| Figure 2 | Forest plot | Per-study sensitivity/specificity + summary |
| Figure 3 | SROC plot | Studies + summary + confidence + prediction region |
| Figure 4 | QUADAS-2 summary | Stacked bar: ROB per domain |
| Figure 5 | QUADAS-2 applicability | Stacked bar: applicability per domain |
| Supplement | Funnel plot | Deeks' funnel plot asymmetry test |
| Supplement | Forest (subgroup) | Forest plots by subgroup |
| Supplement | Sensitivity | Leave-one-out forest plots |

## Common reporting pitfalls

| Pitfall | Fix |
|---|---|
| Abstract claims model is "highly accurate" without CIs | Report sensitivity, specificity, 95% CI |
| No PROSPERO ID | Register or state why not registered |
| PRISMA checklist not submitted | Attach completed checklist as supplement |
| SROC shown without prediction region | Add prediction region |
| Heterogeneity not explained | Report subgroup/meta-regression results |
| GRADE/Certainty assessment missing | Add GRADE or similar |
| Data availability statement missing | Add statement (even if restricted) |
| Limitations section too brief | Address ROB, heterogeneity, search coverage |

## Output

```text
PRISMA Compliance Audit
- Checklist: [PRISMA-DTA 2018 / PRISMA 2020]
- Overall: [n]/[total] items PRESENT

Blocking items (MISSING)
| Item # | Requirement | Fix |

Partial items
| Item # | What's missing | Completion needed |

Manuscript structure gaps
- [sections that need expansion or restructuring]

Table and figure gaps
- [missing tables or figures required by PRISMA]

Ready-to-use text
[Methods/Results paragraphs only when sufficient facts are supplied]

Author input needed
- [missing information only the author can provide]
```
