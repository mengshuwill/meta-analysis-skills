# Meta-Analysis Extraction (数据提取)

Data extraction: 2x2 contingency table construction, CHARMS/CHARMS-DTA forms, multiple threshold handling, zero cell correction, dual extraction QA.

## Reference files

- `references/extraction.md` -- Extraction templates
- `references/sources.md` -- CHARMS, Cochrane DTA references
- `scripts/bivariate_check.py` -- 2x2 table validation

## Handoffs

- Screening → `meta-analysis-screening`
- Quality → `meta-analysis-quality`
- Synthesis → `meta-analysis-synthesis`
- Prediction → `meta-analysis-prediction`
- Reporting → `meta-analysis-reporting`

## Example prompts

- "帮我设计DTA meta分析的2x2表提取表。"
- "A study reports sensitivity 0.90, specificity 0.85, n=200, prevalence 30% -- reconstruct the 2x2."
- "How do I handle a study with TP=0 in my bivariate model?"
- "This study reports 3 different AI operating points -- which threshold do I extract?"
