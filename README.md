# Meta-Analysis Skills (影像AI荟萃分析技能)

A comprehensive Claude Code skill system for planning, conducting, auditing, writing, and submitting imaging AI diagnostic accuracy and prediction model systematic reviews and meta-analyses.

## What this is

A structured knowledge engineering and workflow orchestration system that encodes meta-analysis methodology expertise into a reusable LLM skill. 14 deep SOP modules cover the complete systematic review lifecycle for imaging AI research.

Built by following the architecture patterns of [radiology-skills](https://github.com/huang-sir1/radiology-skills) by Huang's Radiomics Studio, adapted specifically for evidence synthesis methodology.

## Architecture

```
meta-analysis-skills/
  SKILL.md                    # Entry point: routing hub, output contracts, 15 red lines
  references/                 # 11 quick routing guides (bilingual, ~100-250 lines each)
  modules/                    # 14 deep SOP modules (SKILL.md + README.md each)
  scripts/                    # 4 Python helper scripts
  tests/                      # 12 behavioral test specifications
  examples/                   # 5 worked examples demonstrating module routing
```

## 14 Modules -- Complete Meta-Analysis Pipeline

| # | Module | Domain |
|---|--------|--------|
| 1 | `meta-analysis-intake` | First contact: classify review type (DTA vs prediction model), build study card, assess feasibility, route |
| 2 | `meta-analysis-question` | PICO/PPDRO formulation, eligibility criteria, distinguish DTA from prediction model reviews |
| 3 | `meta-analysis-protocol` | PRISMA-P, PROSPERO registration, a priori analysis plan pre-specification |
| 4 | `meta-analysis-search` | Systematic search strategy (PubMed/EMBASE/Cochrane), diagnostic accuracy filters, PRESS, PRISMA-S |
| 5 | `meta-analysis-screening` | Dual independent screening, PRISMA 2020 flow diagram, conflict resolution |
| 6 | `meta-analysis-extraction` | 2x2 contingency table construction, CHARMS/CHARMS-DTA, zero cell handling |
| 7 | `meta-analysis-quality` | QUADAS-2 (DTA), PROBAST (prediction model), AMSTAR-2 (overviews), AI-specific signaling questions |
| 8 | `meta-analysis-synthesis` | Bivariate random-effects model, HSROC, meta-regression, forest/SROC plots |
| 9 | `meta-analysis-heterogeneity` | Subgroup analysis, meta-regression, sensitivity analyses, Baujat plot |
| 10 | `meta-analysis-bias` | Deeks' funnel plot asymmetry test, contour-enhanced funnel, trim-and-fill |
| 11 | `meta-analysis-prediction` | Prediction model MA: CHARMS extraction, c-index/AUC pooling, PROBAST |
| 12 | `meta-analysis-reporting` | PRISMA 2020/DTA/AI checklists, manuscript structuring, table/figure design |
| 13 | `meta-analysis-submission` | Journal selection, cover letter, reviewer rebuttal strategies |
| 14 | `meta-analysis-update` | Living review, literature surveillance, update triggers |

## 4 Python Scripts

| Script | Purpose |
|--------|---------|
| `scripts/meta_audit.py` | Quick audit of MA study card (JSON) -- detects protocol gaps, wrong model choice, single-reviewer methods, missing databases |
| `scripts/bivariate_check.py` | Validate 2x2 tables for bivariate model (zero cells, impossible values, continuity correction) |
| `scripts/prisma_flow.py` | Generate PRISMA 2020 flow diagram data from screening counts (markdown + R-compatible JSON) |
| `scripts/forest_data_export.py` | Export synthesis results for forest/SROC plotting tools (CSV + structured JSON) |

## 15 Red Lines (Absolute Prohibitions)

1. No synthesis without registered/documented a priori protocol
2. No pooling without clinical/methodological heterogeneity assessment
3. No univariate pooling for DTA (must use bivariate or HSROC)
4. No SROC as "the" summary ROC without summary sensitivity/specificity with joint confidence region
5. No I-squared alone for DTA heterogeneity judgment
6. No Egger's test for DTA (must use Deeks' test)
7. No pooled estimates without prediction regions when heterogeneity present
8. No "accurate" or "ready for clinical use" claims from pooled estimates alone
9. No single-reviewer screening/extraction
10. No fabricated 2x2 tables, study counts, or PROSPERO IDs
11. No post-hoc analyses presented as a priori
12. No pooling per-lesion with per-patient data without explicit handling
13. No ignoring reference standard imperfection
14. No QUADAS-2 for prediction model studies or PROBAST for DTA
15. No "systematic review" claim without documented search date, databases, and restrictions

## Installation

This is a Claude Code skill. Copy the `meta-analysis-skills/` directory to your Claude Code skills directory.

```bash
git clone https://github.com/<your-username>/meta-analysis-skills.git
mkdir -p ~/.claude/skills
cp -R meta-analysis-skills ~/.claude/skills/
```

Restart Claude Code or reload skills.

## Usage

```
Use $meta-analysis-skills to design, conduct, audit, or write an imaging AI diagnostic accuracy or prediction model systematic review and meta-analysis.
```

Chinese examples:

- 我有30篇影像AI诊断准确性文章，帮我设计DTA meta分析全流程
- 这是预测模型不是诊断准确性，CHARMS怎么提取？PROBAST怎么评估？
- 帮我检查这篇meta分析是否符合PRISMA-DTA 2018
- 异质性I²=92%太大了，怎么探索和解释？
- 审稿人说不能用Egger's test，为什么？Deeks' test怎么做？
- Bivariate model不收敛怎么办？
- 已发表的meta分析两年了，需要更新吗？

## Evidence Layer

Methodological recommendations are grounded in: PRISMA 2020 (PMID 33782057), PRISMA-DTA 2018 (PMID 29367294), QUADAS-2 (PMID 22007046), PROBAST (PMID 31027583), AMSTAR-2 (PMID 28935701), Cochrane DTA Handbook, Reitsma bivariate model (PMID 16168343), HSROC (PMID 11712937), Deeks' test (PMID 16185136), CHARMS (PMID 25304855), CLAIM 2024 (PMID 38809149).

See `references/sources.md` for the full methodological evidence provenance.

## License

MIT

## Credits

Inspired by the architecture of [radiology-skills](https://github.com/huang-sir1/radiology-skills) by Huang's Radiomics Studio (Huang Yuhong, Gu Wenchao, Song Xinyang).
