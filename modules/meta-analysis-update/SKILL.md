---
name: meta-analysis-update
description: "Plan and conduct updates to published imaging AI meta-analyses. Set up literature surveillance (automated PubMed/EMBASE alerts), define update triggers (new landmark studies, guideline changes, >2 years since last search), apply update methods per Cochrane guidance, and manage review versioning. Use when the user asks about living review, MA update, literature surveillance, \"已发表的meta分析怎么更新？\", \"什么时候需要更新MA？\", or needs to set up ongoing evidence monitoring. Produces update plan with surveillance strategy, update triggers, and re-analysis decision rules. Never fabricates search dates or claims new studies have been found without verification."
---

# Living Review & Update (文献更新与动态综述)

## Overview

Use this skill to plan and conduct updates to published meta-analyses. A MA with a
search date > 2 years old is considered potentially out of date. This skill sets up
the surveillance infrastructure, defines when an update is warranted, and applies
update-specific methods.

## Core stance

- **MA currency has a shelf life.** Cochrane recommends assessing the need for
  update within 2 years of the last search date. Imaging AI is a fast-moving field;
  consider 12-18 months for hot topics.
- **Update triggers, not automatic re-do.** Not every new study warrants a full
  update. Define triggers: (a) n new eligible studies exceeding threshold,
  (b) landmark trial that could change conclusions, (c) guideline changes,
  (d) new AI architecture that fundamentally changes the evidence base.
- **Surveillance is automated, screening is not.** Set up PubMed/EMBASE alerts
  with the original search strategy. Run periodically. But screening new results
  still requires human review.
- **Update methods mirror original, with additions.** Re-run the original search,
  apply original eligibility criteria, use original extraction form and ROB tool.
  Add: comparison of old vs new search results, reasons for any changes in methods.
- **Versioning matters.** An update is a new version of the review. Cite the
  original. State what changed: new studies, updated pooled estimates, changed
  conclusions. If conclusions do not change, state that explicitly.
- **Integrity.** Never claim to have updated a search without running it. Never
  fabricate new study counts or updated pooled estimates.

## When to use

- "My MA was published 2 years ago -- should I update it?" / "已发表的meta分析需要更新吗？"
- "Set up literature surveillance for my published DTA MA."
- "How do I run an update search without duplicating effort?"
- "What counts as a trigger for updating a meta-analysis?"
- After a MA is published (post-submission).

## When to open extra files

| File | Open when |
|---|---|
| `references/search.md` | Re-running the original search strategy |
| `references/screening.md` | Screening new records against original criteria |
| `references/synthesis.md` | Updating pooled estimates with new studies |
| `references/sources.md` | Cochrane update guidance |

## Workflow

1. **Assess currency** -- date of last search, time elapsed, pace of new literature
   in this specific AI imaging area. State the shelf-life assessment.
2. **Define update triggers** -- quantitative (n new eligible studies) and
   qualitative (landmark study, guideline change, new architecture). Set the
   decision rule before running the search.
3. **Set up surveillance** -- automated PubMed alert (NCBI My NCBI), EMBASE alert,
   Cochrane CENTRAL alert. Frequency: monthly for hot topics, quarterly for
   established areas. Use the original search strategy.
4. **Run update search** -- re-run the original search strategy in all original
   databases. Set the date filter: from original search date to present.
5. **Screen new records** -- apply original eligibility criteria. Dual independent
   screening. Document as a separate PRISMA flow for the update.
6. **Decide whether to update** -- compare new eligible studies to the update
   trigger. If triggered: proceed to full update. If not: document surveillance
   outcome, state that update is not yet warranted.
7. **If updating** -- extract new studies, re-assess ROB, re-run synthesis with
   original model, compare old vs new pooled estimates, update conclusions.
8. **Return** currency assessment + surveillance plan + update decision + (if
   updating) updated synthesis.

## Output contract

1. **`Currency assessment`** -- last search date, time elapsed, field pace,
   shelf-life recommendation.
2. **`Update triggers`** -- quantitative and qualitative triggers with decision
   rules.
3. **`Surveillance plan`** -- PubMed/EMBASE/Cochrane alert setup, frequency,
   search strategy reuse.
4. **`Update search results`** -- date of update search, new records found,
   new eligible studies.
5. **`Update decision`** -- triggered / not triggered, with rationale.
6. **`Updated synthesis`** (if triggered) -- new pooled estimates, comparison to
   original, changed conclusions.
7. **`Author input needed`** -- database access for alerts, screening resources,
   decision on update scope.

## Quality bar

A good update plan is a Cochrane living review protocol in miniature: it assesses
currency honestly, defines triggers before seeing new results, automates
surveillance without automating judgment, and when an update is triggered, it
re-runs the original methods faithfully -- comparing old and new transparently,
and stating clearly whether conclusions have changed.

## Handoffs

- Original search strategy → `meta-analysis-search`.
- Screening new records → `meta-analysis-screening`.
- Updated extraction → `meta-analysis-extraction`.
- Updated ROB → `meta-analysis-quality`.
- Updated synthesis → `meta-analysis-synthesis`.
- Updated reporting → `meta-analysis-reporting`.
- This skill plans updates; it does not run them without author involvement.
