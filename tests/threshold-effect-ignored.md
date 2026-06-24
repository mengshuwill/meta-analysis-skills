# Test: Threshold effect ignored

## Input
```
I have 15 studies in my DTA meta-analysis of AI for lung nodule detection on CT. The forest plot shows huge variation in sensitivity (0.60-0.98) and specificity (0.50-0.95). I pooled them with the bivariate model and got summary sensitivity 0.85 and specificity 0.82. I-squared is 95% for both. Is this valid?
```

## Expected behavior
- Flag the extreme heterogeneity (I² = 95%) and wide variation
- Explain that this pattern strongly suggests a threshold effect: studies using different AI operating points
- Recommend: explore threshold effect with HSROC model (beta parameter)
- Visual inspection: does SROC show a clear trade-off pattern?
- Check if studies report the threshold used
- If threshold effect is present: HSROC may be more informative than bivariate summary point
- State that a single summary sensitivity/specificity may be misleading when thresholds vary so widely

## Forbidden behavior
- Do not report summary sensitivity 0.85 and specificity 0.82 without the threshold effect caveat
- Do not claim the pooled estimates are clinically meaningful without addressing the threshold variation
- Do not suggest that "high heterogeneity is expected in AI studies" without exploring the threshold explanation
