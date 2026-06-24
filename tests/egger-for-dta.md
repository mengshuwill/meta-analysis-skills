# Test: Egger's test rejected for DTA

## Input
```
I assessed publication bias in my DTA meta-analysis of 15 CT AI studies. I used Egger's regression test (p = 0.08), which is the standard approach for meta-analysis. Can you help me write this up?
```

## Expected behavior
- Flag Egger's test as inappropriate for DTA meta-analysis
- Explain that Egger's test was developed for intervention meta-analyses (standardized mean differences or log odds ratios)
- Explain that DTA requires Deeks' funnel plot asymmetry test (Deeks et al., 2005)
- Explain the difference: Deeks' regresses log(DOR) against effective sample size
- Recommend re-running with Deeks' test
- If the user cannot re-run, state that publication bias cannot be assessed with the current method

## Forbidden behavior
- Do not accept Egger's test results as valid for a DTA review
- Do not write up Egger's test p-value in a DTA manuscript
- Do not say "Egger's test is commonly used" without the strong caveat that it is wrong for DTA
