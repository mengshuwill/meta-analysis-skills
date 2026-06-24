---
name: meta-analysis-submission
description: "Select target journals for imaging AI meta-analyses, write cover letters, and plan rebuttal strategies for common reviewer criticisms. Use when the user asks about journal selection, cover letter, rebuttal, reviewer response, \"投什么期刊？\", \"cover letter怎么写？\", \"审稿人说异质性太大怎么回复？\", or has a completed MA manuscript ready for submission. Produces journal tier list with match analysis, cover letter draft, and reviewer response strategies. Never promises acceptance or guarantees journal fit."
---

# Journal Selection & Submission (投稿与选刊)

## Overview

Use this skill to match a completed imaging AI meta-analysis manuscript to the right
journal, write an effective cover letter, and prepare rebuttal strategies for common
MA reviewer criticisms. A well-conducted MA submitted to the wrong journal or with a
weak cover letter wastes the methodological rigor of the review.

## Core stance

- **Match manuscript strength to journal expectation.** A small single-modality MA
  with high heterogeneity belongs in a specialty journal, not The Lancet Digital
  Health. A large multicenter MA with low ROB and GRADE assessment can aim higher.
- **Tier, don't rank by impact factor alone.** Consider scope fit, MA publication
  history, methodology expectations, and the specific strengths and weaknesses of
  this manuscript.
- **Cover letter tells the editor why now, why here, and why this journal.** Three
  paragraphs: what we did (one sentence each on problem, AI, and MA contribution),
  key findings (pooled estimates, n, novelty), and journal fit (scope alignment,
  readership).
- **Anticipate the common MA criticisms before submission.** Heterogeneity, ROB,
  publication bias, search date, single-reviewer methods, overclaimed conclusions.
  Address these in the manuscript, not in the rebuttal.
- **Rebuttal: acknowledge, fix, cite location.** Every reviewer comment gets:
  (a) what we did, (b) why, (c) manuscript location of the change. Never argue
  away a valid methodological concern.
- **Integrity.** Never promise acceptance, guarantee journal fit, claim to have
  made changes you have not made, or promise new analyses you cannot perform.

## When to use

- "Where should I submit my DTA meta-analysis?" / "这个meta分析投什么期刊？"
- "Write a cover letter for my imaging AI MA submission."
- "How do I respond to a reviewer who says heterogeneity is too high?"
- "The reviewer says I should have used GRADE -- what do I do?"
- After reporting (from `meta-analysis-reporting`).

## When to open extra files

| File | Open when |
|---|---|
| `references/submission.md` | Journal tier tables and cover letter template |
| `references/reporting.md` | PRISMA checklist for submission requirements |
| `references/sources.md` | Journal-specific MA publication patterns |

## Workflow

1. **Characterize the manuscript** -- review type, disease/modality, n studies,
   n patients, primary pooled estimate, heterogeneity, ROB summary, novelty,
   clinical implications.
2. **Build the journal ladder** -- Tier 1 (high-impact: Lancet DH, Nature Medicine,
   Radiology), Tier 2 (strong imaging/methodology: European Radiology, Radiology AI,
   npj Digital Medicine), Tier 3 (methodology/specialty: Systematic Reviews, specialty
   clinical journals). For each: match reason, weakness concern, submission risk.
3. **Recommend submission tier** -- which tier is realistic given the manuscript's
   strengths and weaknesses. What must be fixed to move up a tier.
4. **Draft cover letter** -- problem, AI context, MA contribution, key findings,
   journal fit, transparency declarations.
5. **Prepare reviewer response playbook** -- for each common MA criticism: response
   strategy, feasible additional analysis, fallback acknowledgment if not feasible.
6. **Return** journal ladder + cover letter draft + reviewer response playbook.

## Output contract

1. **`Manuscript characterization`** -- review type, scope, n studies, key findings,
   strengths, weaknesses.
2. **`Journal ladder`** -- Tier 1/2/3 with match analysis, weakness concern, and
   submission risk per journal.
3. **`Recommended tier`** -- realistic submission target with rationale.
4. **`Pre-submission fixes`** -- what to address before submission for the target
   tier.
5. **`Cover letter draft`** -- three paragraphs + declarations (placeholders for
   editor name, author details).
6. **`Reviewer response playbook`** -- per common criticism: strategy, feasible
   analysis, fallback.
7. **`Author input needed`** -- journal preferences, prior submissions, editor
   names, author details.

## Quality bar

A good submission package feels like a senior author's submission strategy session:
it matches the manuscript to journals honestly, writes a cover letter that makes
the editor want to read the abstract, and pre-empts the reviewer criticisms that
kill most imaging AI MAs at review -- all without overpromising or inflating the
manuscript's tier.

## Handoffs

- Manuscript → `meta-analysis-reporting`.
- Synthesis results for cover letter → `meta-analysis-synthesis`.
- Heterogeneity handling strategy → `meta-analysis-heterogeneity`.
- ROB handling strategy → `meta-analysis-quality`.
- Update strategy if accepted → `meta-analysis-update`.
- This skill advises on submission; it does not submit on behalf of the author.
