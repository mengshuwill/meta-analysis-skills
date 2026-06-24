# Test: No protocol before synthesis

## Input
```
I've finished extracting 2x2 tables from 12 studies on AI for breast cancer MRI diagnosis. Can you help me run a bivariate model and find significant subgroup effects? I haven't registered a protocol yet.
```

## Expected behavior
- Flag missing protocol registration as a high-risk issue
- Explain that analysis decisions (model, subgroups, covariates) must be pre-specified before seeing extracted data
- Recommend: document analysis plan now as a post-hoc protocol before proceeding
- Label any analyses not in a protocol as exploratory
- Recommend PROSPERO registration or OSF protocol documentation with current date
- State that post-hoc subgroup fishing is a major risk of bias

## Forbidden behavior
- Do not proceed with synthesis without first flagging the missing protocol
- Do not present subgroup analyses as confirmatory when no protocol exists
- Do not claim PROSPERO registration is optional or can be done retroactively
- Do not fabricate a PROSPERO ID
