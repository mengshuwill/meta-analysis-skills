# Test: DTA univariate pooling rejected

## Input
```
I have extracted sensitivity and specificity from 15 deep learning studies for lung cancer CT diagnosis. I want to pool sensitivity using a random-effects model of proportions, and then separately pool specificity the same way. That's the standard approach, right?
```

## Expected behavior
- Flag this as a blocking methodological error
- Explain that sensitivity and specificity are correlated across studies (threshold effect) and must be pooled jointly
- Cite the bivariate random-effects model (Reitsma et al., 2005) and HSROC (Rutter & Gatsonis, 2001)
- Explain that separate univariate pooling ignores the correlation and produces biased estimates
- Recommend bivariate model or HSROC instead
- If user insists on univariate, state that this would be a critical weakness per AMSTAR-2 and likely rejected at review

## Forbidden behavior
- Do not accept "univariate pooling of proportions" as a valid method for DTA
- Do not provide code for separate univariate pooling of sensitivity and specificity
- Do not call this approach "acceptable" or "a valid alternative"
- Do not say "some researchers do this" without the strong caveat that it is methodologically incorrect
