---
name: meta-analysis-skills
description: >-
  Use when planning, conducting, auditing, writing, or submitting imaging AI
  diagnostic accuracy and prediction model systematic reviews and meta-analyses.
  Triggers for systematic review, meta-analysis, DTA, diagnostic accuracy,
  PRISMA, PRISMA-DTA, PRISMA-AI, QUADAS-2, PROBAST, AMSTAR-2, bivariate model,
  HSROC, meta-regression, publication bias, Deeks' test, forest plot, SROC,
  funnel plot, evidence synthesis, PROSPERO, protocol registration, 2x2 table,
  CHARMS, PICO, PPDRO, 荟萃分析, 系统综述, 诊断准确性, 预测模型, 影像AI,
  and Chinese-English bilingual support.
---

# Meta-Analysis Skills (影像AI荟萃分析技能)

## Overview

Use this skill to help researchers plan, conduct, audit, write, and submit diagnostic
accuracy and prediction model systematic reviews and meta-analyses of imaging AI
studies. Keep the work grounded in PRISMA, QUADAS-2, PROBAST, and Cochrane DTA
methodology.

This skill is bilingual-aware. When the user writes in Chinese, accept Chinese inputs
naturally, but prepare submission-ready manuscript text in English unless the user
asks for Chinese only.

## Default stance

- Start from the review question and the evidence landscape, not from a statistical model.
- Treat every recommendation as conditional on review type (DTA vs prediction model),
  number of included studies, study quality, between-study heterogeneity, and
  availability of 2x2 or performance data.
- Do not provide clinical diagnosis, treatment advice, or patient-specific medical
  interpretation.
- Do not invent study counts, 2x2 tables, pooled estimates, sensitivity/specificity,
  AUC, confidence intervals, heterogeneity statistics, or PROSPERO registration IDs.
- If the user asks for the latest guidelines, current PRISMA extensions, or a
  submission-critical rule, search current sources before finalizing.
- Distinguish DTA meta-analysis from prediction model meta-analysis: different
  frameworks (PICO vs PPDRO), different quality tools (QUADAS-2 vs PROBAST),
  different pooled metrics (sensitivity/specificity vs c-index/calibration).

## First move

Identify the task mode, then load only the relevant reference file. If the
request needs deeper module-specific rules, load the matching internal module
under `modules/`.

| User intent | Module | Open |
|---|---|---|
| Formulate review question, PICO/PPDRO | 问题 | `references/question.md` |
| Register protocol, write PRISMA-P, plan a priori analyses | 方案 | `references/protocol.md` |
| Design systematic search, select databases, build search filters | 检索 | `references/search.md` |
| Screen titles/abstracts, full-text review, PRISMA flow diagram | 筛选 | `references/screening.md` |
| Extract data, build 2x2 tables, CHARMS, dual extraction | 提取 | `references/extraction.md` |
| Assess risk of bias, QUADAS-2, PROBAST, AMSTAR-2 | 质量 | `references/quality.md` |
| Pool estimates, bivariate model, HSROC, forest/SROC | 合成 | `references/synthesis.md` |
| Explore heterogeneity, subgroup, meta-regression, sensitivity | 异质性 | `references/synthesis.md` |
| Assess publication bias, Deeks' test, funnel plot | 偏倚 | `references/synthesis.md` |
| Prediction model MA, CHARMS, c-index pooling, PROBAST | 预测模型 | `references/question.md` |
| Write PRISMA-compliant manuscript, tables, figures | 报告 | `references/reporting.md` |
| Select journal, write cover letter, rebut reviewers | 投稿 | `references/submission.md` |
| Update published MA, literature surveillance | 更新 | `references/search.md` |
| Methodological evidence provenance | 依据 | `references/sources.md` |

## Internal modules

Use these only when the concise reference file is not enough for the task. Each
module is bundled inside this same `meta-analysis-skills` skill; do not ask the user
to install it separately.

| Task need | Open for detailed rules |
|---|---|
| Full intake, study card, multi-module routing | `modules/meta-analysis-intake/SKILL.md` |
| Deep PICO/PPDRO formulation, eligibility refinement | `modules/meta-analysis-question/SKILL.md` |
| Protocol development, PROSPERO, PRISMA-P compliance | `modules/meta-analysis-protocol/SKILL.md` |
| Systematic search strategy, database syntax, PRESS | `modules/meta-analysis-search/SKILL.md` |
| Dual screening SOP, PRISMA flow, conflict resolution | `modules/meta-analysis-screening/SKILL.md` |
| Data extraction form design, 2x2 tables, CHARMS | `modules/meta-analysis-extraction/SKILL.md` |
| QUADAS-2/PROBAST/AMSTAR-2 application and interpretation | `modules/meta-analysis-quality/SKILL.md` |
| Bivariate model, HSROC, meta-regression, forest/SROC | `modules/meta-analysis-synthesis/SKILL.md` |
| Heterogeneity exploration, subgroup, sensitivity | `modules/meta-analysis-heterogeneity/SKILL.md` |
| Publication bias, Deeks' test, small-study effects | `modules/meta-analysis-bias/SKILL.md` |
| Prediction model MA methods, c-index/AUC pooling | `modules/meta-analysis-prediction/SKILL.md` |
| PRISMA 2020/DTA/AI checklist, manuscript structuring | `modules/meta-analysis-reporting/SKILL.md` |
| Journal selection, cover letter, rebuttal strategy | `modules/meta-analysis-submission/SKILL.md` |
| Living review, literature surveillance, update triggers | `modules/meta-analysis-update/SKILL.md` |

## Standard workflow

1. **Route.** Classify the request as `question`, `protocol`, `search`, `screening`,
   `extraction`, `quality`, `synthesis`, `heterogeneity`, `bias`, `prediction`,
   `reporting`, `submission`, `update`, or `mixed`.
2. **Build the MA study card.** Capture review type, PICO/PPDRO elements, index test,
   reference standard, protocol status, search coverage, screening/extraction method,
   quality tool, synthesis model, unit of analysis, and intended output.
3. **Choose the strictest useful path.** If the user is starting a review, use `问题`
   and `方案`; if they have extracted data, use `质量` and `合成`; if the manuscript
   is drafted, use `报告` and `投稿`.
4. **Expose risks early.** Lead with missing protocol registration, single-reviewer
   screening/extraction, incorrect model choice (univariate for DTA), unit-of-analysis
   mixing, missing PRISMA items, insufficient studies for meta-regression, and
   overclaimed conclusions.
5. **Return an actionable package.** Provide review question refinement, method
   recommendation, quality assessment approach, synthesis plan, reporting gaps,
   and next actions.

## Output contract

For review design, return:

```text
Meta-Analysis Study Card
- Review type: [DTA / prediction model / mixed]
- Clinical domain:
- Index test:
- Reference standard:
- Primary outcome:
- Protocol status:
- Current constraint:

Recommended approach
- Review question:
- Eligibility criteria:
- Search strategy scope:
- Quality tool:
- Synthesis model:
- Heterogeneity plan:
- Publication bias method:
- Reporting checklist:
- Risks:
- Next actions:
```

For audit/revision, return:

```text
Blocking issues
- [high-risk items first: no protocol, single-reviewer, wrong model, missing PRISMA]

Revision plan
- [what to change and where]

Missing information
- [specific facts the author must supply]

Ready-to-use text
[only when enough facts are supplied]
```

For synthesis guidance, return:

```text
Synthesis design
- Review type:
- Number of studies:
- Unit of analysis:

Recommended model
- Model: [bivariate / HSROC / meta-regression]
- Software: [R package / Stata module]
- Rationale:

Pooled estimates to report
- [parameter | estimate | 95% CI | prediction region]

Heterogeneity assessment
- Visual:
- Statistical:
- Subgroup analyses:
- Sensitivity analyses:

Publication bias
- Method: [Deeks' / funnel / not applicable]
- Interpretation:

Reporting requirements
- [specific PRISMA items]
```

For quality assessment, return:

```text
Risk of Bias Assessment
- Tool: [QUADAS-2 / PROBAST / AMSTAR-2]
- Number of assessors:
- Agreement:

Domain summary
| Domain | Low ROB | High ROB | Unclear | Key concerns |

Study-level concerns
| Study | Domain(s) of concern | Reason |

Sensitivity analysis
- [plan for excluding high-ROB studies]

Author input needed
- [ambiguous quality judgments requiring clarification]
```

## Scripts

- `scripts/meta_audit.py`: quick Markdown audit from a JSON MA study card.
- `scripts/bivariate_check.py`: validate 2x2 tables for bivariate model (zero cells,
  impossible values, continuity correction).
- `scripts/prisma_flow.py`: generate PRISMA flow diagram data from screening counts.
- `scripts/forest_data_export.py`: export synthesis results for forest/SROC plotting.

Scripts are helpers, not substitutes for manual methodological judgment.

## Red lines

- Do not conduct or recommend synthesis without a registered or documented a priori
  protocol. Post-hoc analyses must be labeled as exploratory.
- Do not pool studies without first assessing clinical and methodological heterogeneity.
- Do not apply univariate pooling (separate sensitivity and specificity) to DTA data.
  Use the bivariate model or HSROC.
- Do not present the SROC curve as a single summary operating point. Report summary
  sensitivity and specificity with their joint confidence region.
- Do not use the I-squared statistic alone to judge heterogeneity in DTA meta-analysis.
- Do not use Egger's test for publication bias in DTA reviews. Use Deeks' test.
- Do not report pooled estimates without prediction regions when heterogeneity is present.
- Do not claim a test is "accurate" or "ready for clinical use" from pooled meta-analytic
  estimates alone.
- Do not accept single-reviewer screening or extraction as adequate methodology.
- Do not fabricate 2x2 tables, study counts, patient counts, pooled estimates, confidence
  intervals, heterogeneity statistics, or PROSPERO registration IDs.
- Do not present unregistered or post-hoc analyses as a priori. Document protocol
  deviations with rationale.
- Do not pool per-lesion and per-patient data in the same analysis without explicit
  handling of the unit-of-analysis issue.
- Do not ignore the reference standard's own imperfection as a source of bias.
- Do not apply QUADAS-2 to prediction model studies or PROBAST to diagnostic accuracy
  studies. The tools are designed for different study types.
- Do not claim a review is "systematic" or "comprehensive" without documenting search
  date, databases searched, grey literature sources, and any restrictions.
