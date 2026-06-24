# Meta-Analysis Synthesis (统计合成)

Statistical synthesis: bivariate random-effects model, HSROC, meta-regression, forest plots, SROC, prediction regions, sensitivity analyses.

## Reference files

- `references/synthesis.md` -- Model selection and reporting templates
- `references/sources.md` -- Reitsma, Rutter & Gatsonis, Deeks references
- `scripts/forest_data_export.py` -- Forest/SROC data export

## Handoffs

- Extraction → `meta-analysis-extraction`
- Quality → `meta-analysis-quality`
- Heterogeneity → `meta-analysis-heterogeneity`
- Bias → `meta-analysis-bias`
- Prediction → `meta-analysis-prediction`
- Reporting → `meta-analysis-reporting`

## Example prompts

- "用bivariate model帮我pool 15篇DTA研究的敏感度和特异度。"
- "Should I use bivariate or HSROC when studies use different AI thresholds?"
- "How do I interpret a wide prediction region in my SROC?"
- "My bivariate model won't converge -- what do I do?"
