---
name: meta-analysis-screening
description: "Design and document dual independent screening for imaging AI meta-analyses. Apply eligibility criteria at title/abstract and full-text stages, construct PRISMA 2020 flow diagrams, resolve conflicts by discussion and third reviewer, and report inter-reviewer agreement. Use when the user asks about screening process, PRISMA flow diagram, dual review, conflict resolution, \"筛选流程怎么做？\", \"PRISMA流程图怎么画？\", or needs to document screening for AMSTAR-2 compliance. Produces a screening protocol with PRISMA flow diagram template and agreement statistics. Never invents screening counts or kappa values."
---

# Study Selection & Screening (研究筛选)

## Overview

Use this skill to design and document the study selection process -- from deduplication
through title/abstract screening, full-text review, and PRISMA flow diagram construction.
Dual independent screening is the minimum standard per AMSTAR-2 and Cochrane; single
reviewer screening is a critical weakness.

## Core stance

- **Dual independent screening is non-negotiable.** AMSTAR-2 item 5 rates single-reviewer
  screening as a critical flaw. At minimum, two reviewers screen independently, conflicts
  resolved by discussion with third reviewer if needed.
- **Pilot before screening.** Both reviewers screen the same 50-100 records to calibrate
  eligibility criteria. Measure agreement; discuss discrepancies before the full set.
- **Exclusion reasons must be specific.** "Not relevant" is not a reason. Use specific
  categories: wrong population, wrong index test, wrong reference standard, wrong study
  design, wrong outcome, insufficient data, duplicate cohort, not original research.
- **PRISMA flow is not a diagram -- it is a Methods subsection.** Every number in the
  flow must be traceable to the screening records. No gaps, no rounding, no estimates.
- **Report inter-reviewer agreement.** Cohen's kappa (or agreement %) for both
  title/abstract and full-text stages. Low agreement suggests unclear eligibility criteria.
- **Integrity.** Never fabricate screening counts, exclusion numbers, or kappa values.

## When to use

- "Design my screening process for a DTA meta-analysis." / "帮我设计筛选流程。"
- "How do I construct a PRISMA 2020 flow diagram?" / "PRISMA流程图怎么做？"
- "What's the standard for dual independent screening?"
- "How do I handle screening conflicts between reviewers?"
- After search (from `meta-analysis-search`), before extraction.

## When to open extra files

| File | Open when |
|---|---|
| `references/screening.md` | Quick screening SOP and PRISMA flow template |
| `references/sources.md` | PRISMA 2020 flow diagram specification |

## Workflow

1. **Set up the screening team** -- two reviewers, one third reviewer for conflicts,
   screening platform (Covidence / Rayyan / DistillerSR / other).
2. **Pilot the eligibility criteria** -- both reviewers screen 50-100 records,
   calculate agreement, discuss discrepancies, refine criteria.
3. **Deduplicate** -- document deduplication method and tool. Report: records before
   deduplication, duplicates removed, records after deduplication.
4. **Title/abstract screening** -- both reviewers screen all records independently.
   Mark as include / exclude / maybe. Resolve conflicts. Record agreement.
5. **Full-text retrieval** -- retrieve all full-texts. Document inaccessible ones
   (contact authors, interlibrary loan).
6. **Full-text screening** -- both reviewers screen independently. Record specific
   exclusion reason for each excluded study. Resolve conflicts. Record agreement.
7. **Construct PRISMA flow** -- fill in all numbers: identified, screened, sought,
   assessed, excluded (with reasons), included in qualitative synthesis, included
   in quantitative synthesis (meta-analysis).
8. **Return** screening protocol + PRISMA flow + agreement statistics.

## Output contract

1. **`Screening protocol`** -- reviewers, platform, pilot process, eligibility criteria
   applied at each phase.
2. **`PRISMA 2020 flow diagram`** -- filled template with all available counts.
3. **`Inter-reviewer agreement`** -- phase 1 (title/abstract) kappa or %, phase 2
   (full-text) kappa or %, conflict resolution method.
4. **`Excluded studies list`** -- studies excluded at full-text with specific reason
   for each (supplement-ready).
5. **`Screening gaps`** -- missing information, unretrieved full-texts, author contacts.
6. **`Author input needed`** -- screening counts, agreement values, platform choice.

## Quality bar

A good screening protocol would pass an AMSTAR-2 audit: two reviewers, pilot phase,
specific exclusion reasons, a complete PRISMA flow where every number sums correctly,
and inter-reviewer agreement reported at both stages -- with no "maybe" pile left
unexplained.

## Handoffs

- Eligibility criteria → `meta-analysis-question`.
- Search results that feed screening → `meta-analysis-search`.
- Included studies that feed extraction → `meta-analysis-extraction`.
- PRISMA flow documentation → `meta-analysis-reporting`.
- Update screening for living review → `meta-analysis-update`.
- This skill designs screening processes; it does not screen on behalf of the author.
