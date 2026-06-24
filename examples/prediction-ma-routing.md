# Example: Prediction model MA routing

## Input
```
我有15篇影像组学预测模型文章，都报告了c-index用于预测肝癌术后复发。这不是诊断准确性研究，应该怎么做meta分析？
```

## Expected output shape

```text
Review type: Prediction model MA (not DTA)
Framework: PPDRO (Population, Predictive model, Diagnostic/prognostic outcome, Reference standard, Outcome measures)

Key differences from DTA MA:
- Extraction: CHARMS, not 2x2 tables
- Pooled metric: c-index (random-effects of logit-transformed), not sensitivity/specificity
- ROB tool: PROBAST, not QUADAS-2
- Reporting: PRISMA 2020, not PRISMA-DTA

Module route:
1. meta-analysis-question -- PPDRO formulation
2. meta-analysis-protocol -- Pre-specify c-index pooling method
3. meta-analysis-search -- Search for prediction model studies
4. meta-analysis-screening -- Dual independent screening
5. meta-analysis-extraction -- CHARMS extraction
6. meta-analysis-prediction -- Prediction model MA specifics
7. meta-analysis-quality -- PROBAST assessment
8. meta-analysis-synthesis -- Random-effects pooling of c-index
9. meta-analysis-heterogeneity -- Explore predictor heterogeneity
10. meta-analysis-reporting -- PRISMA 2020 manuscript
11. meta-analysis-submission -- Journal selection

Binding constraint
- Predictor heterogeneity: models use different radiomics features.
  Assess common predictors across studies before pooling.
```

## Forbidden behavior
- Do not apply DTA methods (2x2 tables, QUADAS-2, PRISMA-DTA) to prediction model studies
- Do not suggest pooling sensitivity/specificity when studies report c-index
