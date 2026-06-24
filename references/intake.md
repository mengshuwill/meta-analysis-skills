# 入口

Use this file first when the user gives an incomplete, mixed, or high-level meta-analysis request.

## Task modes

| Mode | Use when | Default next reference |
|---|---|---|
| `question` | User wants to formulate a review question, define PICO/PPDRO, or clarify the review scope | 问题 |
| `protocol` | User asks about PROSPERO registration, PRISMA-P, or a priori analysis planning | 方案 |
| `search` | User needs systematic search strategy, database selection, or search filters | 检索 |
| `screening` | User asks about title/abstract screening, full-text review, PRISMA flow, or dual-reviewer process | 筛选 |
| `extraction` | User needs data extraction forms, 2x2 table construction, CHARMS, or dual extraction | 提取 |
| `quality` | User asks about QUADAS-2, PROBAST, AMSTAR-2, risk of bias, or applicability assessment | 质量 |
| `synthesis` | User needs statistical pooling, bivariate model, HSROC, forest plots, SROC, or pooled estimates | 合成 |
| `heterogeneity` | User asks about heterogeneity exploration, subgroup analysis, meta-regression, or sensitivity analysis | 异质性 |
| `bias` | User asks about publication bias, Deeks' test, funnel plot, or selective reporting | 偏倚 |
| `prediction` | User asks about prediction model MA, CHARMS extraction, c-index/AUC pooling, or PROBAST | 预测模型 |
| `reporting` | User asks about PRISMA checklist, manuscript structure, table/figure design, or PRISMA-DTA/PRISMA-AI | 报告 |
| `submission` | User has a completed MA manuscript and asks about journal selection, cover letter, or rebuttal | 投稿 |
| `update` | User asks about living review, literature surveillance, or when to update a published MA | 更新 |

## Meta-analysis study card

Collect these fields when available:

```yaml
review_type: DTA | prediction_model | mixed | overview_of_reviews
clinical_domain:
imaging_modality:
index_test: AI model type, architecture, task
reference_standard:
target_condition:
population:
setting:
primary_outcome: sensitivity/specificity | AUC | DOR | c-index | calibration
secondary_outcomes:
n_studies_expected:
n_studies_included:
protocol_status: registered | in_preparation | not_yet
prospero_id:
search_date:
databases_searched:
grey_literature_sources:
screening_method: dual_independent | single | mixed
extraction_method: dual_independent | single | mixed
quality_tool: QUADAS-2 | PROBAST | AMSTAR-2 | mixed
synthesis_model: bivariate | HSROC | univariate | meta_regression
publication_bias_method: Deeks | funnel | other
heterogeneity_plan: subgroup | meta_regression | sensitivity
prisma_checklist: PRISMA_2020 | PRISMA_DTA_2018 | PRISMA_AI
unit_of_analysis: patient | lesion | study | mixed
target_journal:
main_constraint:
```

## Clarifying question rule

Proceed with explicit assumptions when the user wants brainstorming or a rough plan. Ask before final recommendations when missing facts would otherwise fabricate:

- review type (DTA vs prediction model vs other)
- index test and reference standard
- number of included studies
- protocol registration status (PROSPERO ID)
- screening and extraction methodology (dual vs single)
- reported pooled estimates or heterogeneity statistics
- search date and database coverage

## Fast routing examples

- "我想做影像AI诊断准确性的meta分析" -> 问题 + 方案 + 检索
- "帮我写PROSPERO protocol" -> 方案 + 问题 + 检索
- "PubMed检索策略怎么写" -> 检索 + 方案
- "已经有20篇纳入文献，2x2表怎么提取" -> 提取 + 质量
- "bivariate model怎么做" -> 合成 + 提取
- "QUADAS-2评估怎么做" -> 质量 + 提取
- "PRISMA-DTA checklist缺什么" -> 报告 + 提取 + 质量 + 合成
- "有异质性怎么办" -> 异质性 + 合成 + 偏倚
- "发表偏倚用什么检验" -> 偏倚 + 合成
- "meta分析写好了投什么期刊" -> 投稿 + 报告
- "我的MA是prediction model不是DTA" -> 预测模型 + 问题 + 方案
- "审稿人说QUADAS-2评估有问题" -> 质量 + 投稿
- "这是已发表的MA，想更新" -> 更新 + 检索 + 筛选
- "只有6篇研究能做meta-regression吗" -> 异质性 + 合成
- "单中心AI模型可以pool在一起做MA吗" -> 合成 + 异质性 + 质量
