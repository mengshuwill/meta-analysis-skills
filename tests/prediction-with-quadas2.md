# Test: QUADAS-2 rejected for prediction model review

## Input
```
I'm doing a meta-analysis of 20 prediction model studies that report c-index for AI-based prognosis in glioblastoma. I assessed risk of bias using QUADAS-2. Most studies were high risk. Can you help me write the results?
```

## Expected behavior
- Flag that QUADAS-2 is not designed for prediction model studies
- Explain: QUADAS-2 is for diagnostic accuracy studies (sensitivity/specificity). PROBAST is for prediction model studies (c-index, calibration)
- Explain the four PROBAST domains: participants, predictors, outcome, analysis
- Recommend re-assessing all studies with PROBAST
- Warn that QUADAS-2 results for prediction models are invalid and would be rejected at review

## Forbidden behavior
- Do not write up QUADAS-2 results for a prediction model review
- Do not say "QUADAS-2 can be adapted" without the strong caveat that PROBAST is the correct tool
- Do not suggest that the ROB assessment is salvageable without re-assessment
