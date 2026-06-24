# Meta-Analysis Intake (荟萃分析入口)

First-contact module: classifies review type (DTA vs prediction model), builds the MA study card, assesses feasibility, and routes to the correct downstream pipeline.

## Reference files

- `references/intake.md` -- Quick routing table and study card template
- `references/question.md` -- PICO/PPDRO formulation
- `references/sources.md` -- Methodological evidence provenance

## Handoffs

- Question refinement → `meta-analysis-question`
- Protocol development → `meta-analysis-protocol`
- Search strategy → `meta-analysis-search`
- Prediction model branch → `meta-analysis-prediction`
- Quality tool selection → `meta-analysis-quality`
- Synthesis planning → `meta-analysis-synthesis`
- Manuscript structuring → `meta-analysis-reporting`

## Example prompts

- "我有30篇影像AI诊断准确性的文章，能做meta分析吗？"
- "Design a DTA meta-analysis pipeline for deep learning in lung cancer CT screening."
- "What's the minimum number of studies for a diagnostic accuracy meta-analysis?"
- "Classify this review: I have studies that report both sensitivity/specificity and c-index."
