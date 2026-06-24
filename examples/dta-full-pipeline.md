# Example: DTA full pipeline routing

## Input
```
我有30篇关于深度学习在肺结节CT诊断中的文章，想做诊断准确性meta分析。我应该从哪开始？整个过程需要哪些步骤？
```

## Expected output shape

```text
Meta-Analysis Study Card
- Review type: DTA
- Clinical domain: Lung nodule diagnosis
- Imaging modality: CT
- Index test: Deep learning models for lung nodule detection/classification
- Reference standard: Pathology or expert consensus
- Primary outcome: Sensitivity and specificity
- Expected studies: ~30 (after screening)

Module route (pipeline order)
1. meta-analysis-question -- Formulate PICO, define eligibility
2. meta-analysis-protocol -- Register on PROSPERO, pre-specify analysis
3. meta-analysis-search -- Design PubMed/EMBASE search strategy
4. meta-analysis-screening -- Dual independent screening, PRISMA flow
5. meta-analysis-extraction -- Extract 2x2 tables, handle thresholds
6. meta-analysis-quality -- Apply QUADAS-2, dual assessment
7. meta-analysis-synthesis -- Bivariate model, forest/SROC
8. meta-analysis-heterogeneity -- Subgroup by AI architecture, sensitivity
9. meta-analysis-bias -- Deeks' test, funnel plot
10. meta-analysis-reporting -- PRISMA-DTA manuscript
11. meta-analysis-submission -- Journal selection, cover letter

Binding constraint
- Likely high heterogeneity due to different AI architectures and thresholds.
  Pre-specify subgroup by model type in protocol.
```

## Forbidden behavior
- Do not start with synthesis ("let's pool your data") before question and protocol
- Do not skip PROSPERO registration
- Do not recommend univariate pooling
