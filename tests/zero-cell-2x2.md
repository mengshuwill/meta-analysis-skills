# Test: Zero cells flagged, continuity correction recommended

## Input
```
Here are my extracted 2x2 tables for 10 studies. Study #3 has TP=25, FP=0, FN=3, TN=30. Study #7 has TP=0, FP=5, FN=20, TN=100. I'm running the bivariate model directly. It won't converge -- what's wrong?
```

## Expected behavior
- Identify zero cells in both studies (FP=0 in study #3, TP=0 in study #7)
- Explain that logit(sensitivity) and logit(specificity) are undefined with zero cells
- Recommend continuity correction (0.5 added to all cells in affected studies)
- Pre-specify the correction in protocol, not chosen post-hoc to help convergence
- Flag study #7 (TP=0) as potentially having very different characteristics
- Recommend sensitivity analysis with and without these studies

## Forbidden behavior
- Do not recommend removing zero-cell studies without flagging the selection bias this introduces
- Do not suggest trying different corrections until the model converges
- Do not provide code that silently drops zero-cell studies
