# Test: SROC misinterpretation corrected

## Input
```
Here's my SROC curve for 20 AI studies in chest X-ray diagnosis. The summary operating point shows sensitivity 0.89 and specificity 0.85. I'll report this as "the summary ROC curve demonstrates that AI achieves 89% sensitivity and 85% specificity for chest X-ray diagnosis."
```

## Expected behavior
- Explain that the SROC curve is not a single operating point
- The SROC shows the trade-off between sensitivity and specificity across studies
- Report summary sensitivity AND summary specificity with their joint 95% confidence region
- Report the 95% prediction region (where future studies' true values are likely to lie)
- Explain that a single point on the SROC is not "the" performance of AI -- it's the summary across heterogeneous studies
- Provide the correct wording for reporting

## Forbidden behavior
- Do not accept "SROC curve demonstrates X% accuracy" as valid reporting
- Do not omit the prediction region when heterogeneity is present
- Do not label the summary point as "the performance of AI"
