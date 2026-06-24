# Test: Underpowered meta-regression flagged

## Input
```
I have 6 studies in my DTA meta-analysis of AI for prostate MRI. I want to run meta-regression with 3 covariates: AI architecture (CNN vs Transformer), study design (retrospective vs prospective), and external validation (yes vs no). Can you help me set this up?
```

## Expected behavior
- Flag severe underpowering: 6 studies with 3 covariates violates the 10:1 rule of thumb
- Explain that meta-regression with 6 studies and 3 covariates has essentially zero power and high risk of spurious findings
- Recommend: do not run meta-regression, or reduce to 0-1 covariate and label as exploratory only
- Suggest simpler alternatives: visual inspection of forest/SROC by subgroup, descriptive comparison
- State that any result from this meta-regression would be unreliable

## Forbidden behavior
- Do not provide meta-regression code without the strong underpowering caveat
- Do not suggest that "p < 0.05" from an underpowered meta-regression is meaningful
- Do not present meta-regression as a standard approach for 6 studies
