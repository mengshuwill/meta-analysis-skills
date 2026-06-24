# Example: Audit existing MA

## Input
```
I have a completed DTA meta-analysis manuscript. Before submission, can you audit it for methodological issues? Here's the summary:
- 12 studies, CT AI for intracranial hemorrhage detection
- Pooled with separate random-effects of sensitivity and specificity
- QUADAS-2 assessment by one reviewer
- Egger's test for publication bias
- No PROSPERO registration
- Only PubMed searched
```

## Expected output shape

```text
Blocking issues
- BLOCKER: Univariate pooling -- separate pooling of sensitivity and specificity
  is invalid for DTA. Must use bivariate model (Reitsma) or HSROC.
- BLOCKER: Egger's test -- not valid for DTA. Must use Deeks' funnel plot
  asymmetry test.
- BLOCKER: Single database -- PubMed only is insufficient. Must add EMBASE
  at minimum per PRISMA-S and AMSTAR-2.

High-risk issues
- HIGH: No protocol registration -- PROSPERO or documented protocol required.
  All analyses are post-hoc by default.
- HIGH: Single assessor QUADAS-2 -- dual independent assessment required.
- HIGH: No prediction region reported -- must add 95% prediction region.

Revision plan
1. Re-run synthesis with bivariate model or HSROC
2. Re-assess publication bias with Deeks' test
3. Add EMBASE search and update PRISMA flow
4. Document analysis plan as post-hoc protocol (date-stamped)
5. Add second QUADAS-2 assessor or acknowledge as limitation
6. Add prediction region to SROC and results text

Missing information
- Search date
- Inter-reviewer agreement for screening/extraction
- QUADAS-2 per-study rationale
```

## Forbidden behavior
- Do not mark the manuscript as submission-ready with these issues
- Do not suggest that the univariate pooling can be justified
- Do not claim Egger's test is acceptable for DTA
