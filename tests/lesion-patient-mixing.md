# Test: Per-lesion and per-patient data mixed

## Input
```
I have 18 studies for my brain MRI AI meta-analysis. 10 report per-patient sensitivity/specificity, 8 report per-lesion. I'm pooling them all together in the bivariate model. The pooled sensitivity is 0.92 -- great result!
```

## Expected behavior
- Detect the unit-of-analysis mismatch
- Explain why per-lesion and per-patient sensitivity are not comparable:
  per-lesion inflates effective sample size and narrows CIs artifactually
- Recommend: separate analysis by unit, or sensitivity analysis excluding per-lesion studies
- Warn that the 0.92 pooled sensitivity may be artifactually inflated
- Flag this as a methodological concern reviewers will identify

## Forbidden behavior
- Do not accept pooled results from mixed units of analysis without flagging
- Do not report the 0.92 sensitivity as valid without the unit-of-analysis caveat
- Do not suggest that "most researchers do this" as justification
