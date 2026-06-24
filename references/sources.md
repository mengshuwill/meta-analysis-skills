# 依据

Use this file as the methodological evidence provenance layer for the meta-analysis skill system. Every recommendation must be traceable to a named guideline, handbook, or seminal methods paper.

## Scope and status

This is a curated methodological reference set. It is not exhaustive and should be refreshed when guidelines are updated. State the verification date when citing.

Verification date: 2026-06-25.

## Core reporting guidelines

| Guideline | PMID / Reference | Use for |
|---|---|---|
| PRISMA 2020 | PMID 33782057 | Core reporting for all systematic reviews and meta-analyses |
| PRISMA-DTA 2018 | PMID 29367294 | PRISMA extension for diagnostic test accuracy reviews |
| PRISMA-AI | Search for current version | PRISMA extension for AI-intervention systematic reviews |
| PRISMA-P 2015 | PMID 25555855 | Protocol reporting standard |
| PRISMA-S 2021 | PMID 33764207 | Search reporting extension |
| PRISMA-Abstracts 2013 | PMID 23479457 | Structured abstract reporting |
| PRISMA 2020 flow diagram | PMID 33782057 | Standard flow diagram template |

## Quality and risk of bias tools

| Tool | PMID / Reference | Use for |
|---|---|---|
| QUADAS-2 (Whiting et al., 2011) | PMID 22007046 | Risk of bias and applicability for diagnostic accuracy studies |
| QUADAS-C (Yang et al., 2021) | PMID 34725005 | Comparative accuracy extension of QUADAS-2 |
| PROBAST (Wolff et al., 2019) | PMID 31027583 | Risk of bias for prediction model studies |
| PROBAST-AI | Search for current version | AI-specific extension of PROBAST |
| AMSTAR-2 (Shea et al., 2017) | PMID 28935701 | Quality assessment of systematic reviews |
| ROBIS (Whiting et al., 2016) | PMID 26719156 | Risk of bias in systematic reviews |

## DTA statistical methods

| Reference | PMID / Source | Use for |
|---|---|---|
| Cochrane DTA Handbook (Deeks et al.) | Cochrane Screening and Diagnostic Tests Methods Group | Definitive DTA methods reference |
| Bivariate random-effects model (Reitsma et al., 2005) | PMID 16168343 | Core statistical model for DTA meta-analysis |
| HSROC model (Rutter & Gatsonis, 2001) | PMID 11712937 | Alternative hierarchical summary ROC model |
| Deeks' funnel plot asymmetry test (Deeks et al., 2005) | PMID 16185136 | Publication bias assessment for DTA |
| Meta-regression in DTA (Lijmer et al., 2002) | PMID 11914348 | Exploring heterogeneity via study-level covariates |
| Joint confidence region for sensitivity/specificity | Reitsma et al., 2005 | Reporting summary point with uncertainty |
| Prediction region for SROC | Harbord et al., 2007 | Where a future study's true value is likely to lie |

## Prediction model methods

| Reference | PMID / Source | Use for |
|---|---|---|
| CHARMS checklist (Moons et al., 2014) | PMID 25304855 | Data extraction for prediction model systematic reviews |
| CHARMS-DTA extension | Search for current version | CHARMS adapted for diagnostic/prognostic model reviews |
| TRIPOD+AI (Collins et al., 2024) | Search for current version | Reporting for prediction model studies with AI |
| Riley minimum sample size (Riley et al., 2020) | PMID 32144440 | Minimum sample size for prediction model development |

## Heterogeneity and sensitivity

| Reference | PMID / Source | Use for |
|---|---|---|
| I-squared statistic (Higgins et al., 2003) | PMID 12958120 | Heterogeneity measure |
| Confidence intervals for I-squared (Thorlund et al., 2012) | PMID 22696334 | Uncertainty around I-squared |
| Cochran's Q test | Higgins & Thompson, 2002 | Formal test for heterogeneity |
| Baujat plot | Baujat et al., 2002 | Identifying influential studies |
| Leave-one-out sensitivity analysis | Cochrane Handbook | Influence of individual studies |

## Unit of analysis

| Reference | PMID / Source | Use for |
|---|---|---|
| Handling multiple thresholds per study | Cochrane DTA Handbook Ch. 10 | Per-study threshold selection |
| Per-lesion vs per-patient analysis | Cochrane DTA Handbook | Unit-of-analysis issues in imaging MA |
| Clustered data in MA (Hedges, 2007) | PMID 17872975 | Adjusting for within-study clustering |

## Imaging AI specific

| Reference | PMID / Source | Use for |
|---|---|---|
| CLAIM 2024 Update | PMID 38809149 | AI imaging study reporting checklist |
| STARD-AI | Search for current version | Diagnostic accuracy reporting for AI |
| METRICS 2024 | Search for current version | Radiomics quality scoring |
| CLEAR 2023 | Search for current version | Radiomics reporting guideline |
| IBSI (Zwanenburg et al., 2020) | PMID 32362533 | Image biomarker standardization |
| Liu et al. (2019) DTA MA of DL in imaging | PMID 31623078 | Exemplar DTA MA of deep learning |
| Aggarwal et al. (2021) quality of AI DTA reviews | PMID 33470877 | Methodological quality benchmark |

## Software references

| Tool | Purpose |
|---|---|
| R: `mada` package | Bivariate and HSROC models for DTA meta-analysis |
| R: `metafor` package | General meta-analysis and meta-regression |
| R: `meta` package | General meta-analysis with forest plots |
| R: `lme4` package | Generalized linear mixed models (bivariate model) |
| R: `PRISMA2020` package | PRISMA flow diagram generation |
| Stata: `metandi` | Bivariate meta-analysis of DTA |
| Stata: `midas` | Comprehensive DTA meta-analysis |
| Python: `statsmodels` | Meta-analysis functions |
| Python: `pymare` | Python meta-analysis regression |
| Review Manager (RevMan) 5/Web | Cochrane's systematic review software |
| Covidence / Rayyan | Systematic review screening platforms |

## Red lines for evidence use

- Do not cite a method as current without checking for updates.
- Do not claim a guideline is followed without auditing against its specific items.
- Do not present software defaults as methodological justification.
- Do not use this file as a substitute for reading the primary methods literature.
- State the search date and guideline version in all outputs.
