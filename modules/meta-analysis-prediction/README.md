# Meta-Analysis Prediction (预测模型荟萃分析)

Prediction model MA: CHARMS extraction, c-index/AUC pooling, calibration pooling, PROBAST assessment, PPDRO framework, predictor heterogeneity.

## Reference files

- `references/question.md` -- PPDRO formulation
- `references/extraction.md` -- CHARMS template
- `references/quality.md` -- PROBAST application
- `references/synthesis.md` -- Pooling methods
- `references/sources.md` -- CHARMS, PROBAST, TRIPOD+AI references

## Handoffs

- Question → `meta-analysis-question`
- Protocol → `meta-analysis-protocol`
- Screening → `meta-analysis-screening`
- Quality → `meta-analysis-quality`
- Synthesis → `meta-analysis-synthesis`
- Reporting → `meta-analysis-reporting`

## Example prompts

- "我的MA是预测模型pool AUC，不是诊断准确性，怎么做？"
- "How do I pool c-index values across 15 prediction model studies?"
- "Apply CHARMS to extract data from my included studies."
- "Should I use PROBAST for my prediction model MA?"
