# 投稿

Use this file to select target journals for imaging AI meta-analyses, write cover letters, and plan reviewer response strategies.

## Journal tiers for imaging AI meta-analyses

### Tier 1: High-impact general and specialty journals

| Journal | Best fit | MA requirements |
|---|---|---|
| The Lancet Digital Health | High-impact AI, clinical impact | Large n, multicenter, GRADE, reader/clinical validation |
| Nature Medicine | Transformative AI, clinical implementation | Prospective evidence, real-world impact |
| The Lancet Oncology | Oncology imaging AI | Oncologic endpoint, clinical guidelines impact |
| Radiology | Imaging methods and clinical translation | Strong methodology, multicenter, ROB well-handled |
| JAMA / The BMJ | Clinical impact, guideline-changing | Large MA, GRADE, clinical practice implications |

### Tier 2: Strong imaging and methodology journals

| Journal | Best fit | MA requirements |
|---|---|---|
| European Radiology | General radiology, imaging AI | Well-conducted DTA MA |
| Radiology: Artificial Intelligence | Imaging AI focus | AI-specific methodology, CLAIM compliance |
| npj Digital Medicine | Digital health, AI in medicine | Strong methodology, data/code sharing |
| eClinicalMedicine | Clinical AI, broad scope | Clinical focus, open access |
| Cell Reports Medicine | Imaging-biology connection | Radio-genomics/omics link (if applicable) |
| European Journal of Radiology | Focused radiology | Smaller MA, single modality |
| Academic Radiology | Educational, methodological | Methods-focused MA |

### Tier 3: Methodology and specialty journals

| Journal | Best fit | MA requirements |
|---|---|---|
| Systematic Reviews | MA methodology focus | Methods innovation, comprehensive |
| BMJ Open | Broad scope, open access | Protocol adherence, transparent |
| Diagnostic and Prognostic Research | DTA/prognostic focus | Methods rigor |
| PLOS ONE | Broad, inclusive | Technically sound regardless of impact |
| Specialty clinical journals | Disease-specific | Clinically relevant, disease experts |

## Journal selection logic

```text
Journal positioning
- Article type: [DTA MA / prediction model MA / overview of reviews]
- Core strength: [large n / multicenter / novel AI topic / strong methodology /
  clinical impact / guideline implications]
- Main weakness: [small n / single-center primary studies / high ROB /
  substantial heterogeneity / no GRADE / limited search]

Journal tiers
| Tier | Journal | Match reason | Weakness concern | Submission risk |
|---|---|---|---|
| 1 | [journal] | [why fits] | [what might cause rejection] | [high/medium/low] |
| 2 | [journal] | [why fits] | [what might cause rejection] | [high/medium/low] |
| 3 | [journal] | [why fits] | [what might cause rejection] | [high/medium/low] |

投稿前补强
- [what to fix before submission for each tier]
```

## Cover letter structure

```text
[Date]

Dear Editor,

Paragraph 1: What we did
- One sentence on the clinical problem
- One sentence on the AI technology being reviewed
- One sentence on what this meta-analysis adds
- Statement that this is a PRISMA-DTA/PRISMA-compliant systematic review

Paragraph 2: Key findings
- Pooled sensitivity and specificity with 95% CI
- Number of studies and patients
- Key heterogeneity or subgroup finding
- What is novel compared to existing reviews

Paragraph 3: Why this journal
- How this MA fits the journal's scope
- Why the readership will care about these findings
- If applicable: reference recent similar MAs published in this journal

Paragraph 4: Transparency and declarations
- PROSPERO registration ID
- PRISMA checklist submitted
- Data/code availability
- No prior publication or simultaneous submission
- All authors approved the manuscript

Sincerely,
[Corresponding author]
```

## Common MA reviewer criticisms and response strategies

| Reviewer criticism | Response strategy |
|---|---|
| "Why another meta-analysis on this topic?" | Cite previous MAs, state what is new (new studies, new AI methods, different scope), show why update is needed |
| "Search is incomplete" | Show PRISMA-S documentation, databases searched, grey literature, PRESS review. If true limitation: acknowledge |
| "Heterogeneity is too high to pool" | Show pre-specified subgroup/meta-regression results, sensitivity analyses, prediction region. Acknowledge if heterogeneity limits interpretability |
| "QUADAS-2/PROBAST assessment is wrong" | Re-assess with dual reviewers, document signaling questions, provide rationale per study per domain |
| "No GRADE assessment" | If possible: add GRADE. If not: state why (GRADE for DTA is developing), acknowledge limitation |
| "Per-lesion and per-patient data mixed" | If true error: re-analyze with separate subgroups. If not: clarify unit of analysis in Methods |
| "Univariate pooling used" | Re-analyze with bivariate model or HSROC. If bivariate fails to converge: explain and use HSROC |
| "No prediction regions reported" | Add prediction regions. If heterogeneity is low, report this explicitly |
| "Overclaiming clinical utility" | Tone down Discussion: "meta-analysis summarizes existing evidence, does not replace prospective validation" |
| "Single reviewer screening/extraction" | If true: acknowledge as limitation, justify if resources constrained. Ideally: re-do with second reviewer |

## Rebuttal letter structure

```text
Dear Editor,

Thank you for the opportunity to revise our manuscript. We have addressed all
reviewer comments point-by-point below. Changes in the manuscript are
highlighted [in red / using track changes].

Reviewer 1

Comment 1: [quote reviewer]
Response: [what we did and why]
Manuscript change: [section, page, line]

Comment 2: [quote reviewer]
Response: [what we did and why]
Manuscript change: [section, page, line]

[repeat for each reviewer]

We believe these revisions have strengthened the manuscript. We hope it is now
suitable for publication in [journal].

Sincerely,
[Corresponding author]
```

## Rebuttal red lines

- Do not promise analyses you cannot perform
- Do not claim to have added GRADE if you have not
- Do not claim to have re-extracted data if you have not
- Do not claim to have updated the search if you have not
- Acknowledge real limitations honestly; do not argue them away
- Cite exact manuscript locations for every change

## Output

```text
Journal Selection
- Article type:
- Core strength:
- Main weakness:

Journal tiers
| Tier | Journal | Match reason | Weakness concern | Risk |

投稿前修改建议
- [priority ordered: what to fix before submission]

Cover letter draft
[draft only when sufficient facts are supplied; use placeholders for missing info]

Reviewer response strategy (if applicable)
| Reviewer comment | Strategy | Feasible analysis | If not feasible |

Author input needed
- [journal preferences, previous submissions, author agreement]
```
