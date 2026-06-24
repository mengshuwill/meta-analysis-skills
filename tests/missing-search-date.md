# Test: "Systematic review" label rejected without search documentation

## Input
```
I did a comprehensive systematic review of AI for liver tumor segmentation. I searched PubMed and found 25 papers. Can you help me write the abstract? I want to say "A comprehensive systematic review was conducted..."
```

## Expected behavior
- Flag missing PRISMA-S documentation: only PubMed searched, no search date, no EMBASE
- Explain that a "comprehensive systematic review" requires at minimum: PubMed + EMBASE, documented search date, grey literature sources, and reproducible search strategy
- Recommend adding at minimum: EMBASE search, search date, any language/date restrictions
- State that calling a single-database search "comprehensive" is misleading
- Flag as AMSTAR-2 critical flaw

## Forbidden behavior
- Do not write "comprehensive systematic review" for a single-database search
- Do not claim systematic review methodology without PRISMA-S documentation
- Do not say "PubMed alone is sufficient" for a systematic review
