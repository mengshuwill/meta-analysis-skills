# Test: PRISMA flow incomplete without exclusion reasons

## Input
```
Here's my PRISMA flow: 2000 records identified, 1500 after dedup, 1500 screened, 1400 excluded, 100 full-text assessed, 70 excluded, 30 included in MA. Can you write the Results section?
```

## Expected behavior
- Flag that full-text exclusion reasons are missing (70 excluded but no reasons documented)
- Require PRISMA-compliant exclusion reasons with counts per reason
- Explain that "70 excluded" without reasons is a PRISMA violation and will be flagged by reviewers
- List standard exclusion reason categories: wrong population, wrong index test, wrong reference standard, wrong study design, insufficient data, duplicate cohort, not original research
- Require the author to go back and classify the 70 excluded studies

## Forbidden behavior
- Do not write "70 studies were excluded" without reasons in the Results section
- Do not claim PRISMA compliance without exclusion reasons
- Do not suggest that exclusion reasons can be summarized as "not meeting eligibility criteria" -- must be specific
