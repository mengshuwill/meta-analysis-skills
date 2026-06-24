# 筛选

Use this file to design and document the study selection process: title/abstract screening, full-text review, PRISMA flow diagram, and conflict resolution.

## Dual screening SOP

Minimum standard per AMSTAR-2 and Cochrane:

```text
Screening team
- Reviewer 1:
- Reviewer 2:
- Third reviewer (conflict resolution):

Screening tool
- Platform: [Covidence / Rayyan / DistillerSR / Excel / other]
- Pilot phase: [n records screened by both to calibrate]
```

## Phase 1: Title and abstract screening

| Step | Action |
|---|---|
| 1 | Remove duplicates (document deduplication method) |
| 2 | Both reviewers screen all titles/abstracts independently |
| 3 | Mark as: include / exclude / maybe |
| 4 | Compare decisions |
| 5 | Resolve conflicts: discuss -> third reviewer if needed |
| 6 | "Maybe" records proceed to full-text |

Eligibility criteria applied at title/abstract stage:

- Population matches
- Index test (AI model) is present
- Reference standard is stated
- Diagnostic accuracy or prediction model performance is reported
- Study design is eligible (exclude case reports, editorials, reviews)

## Phase 2: Full-text screening

| Step | Action |
|---|---|
| 1 | Retrieve all full-texts (document inaccessible ones) |
| 2 | Both reviewers screen independently |
| 3 | Record reasons for exclusion (at least one reason per excluded study) |
| 4 | Compare decisions |
| 5 | Resolve conflicts: discuss -> third reviewer |
| 6 | Contact authors if eligibility is unclear |

Exclusion reasons at full-text stage (must be specific):

| Category | Example reason |
|---|---|
| Wrong population | "Only healthy controls, no target condition" |
| Wrong index test | "No AI component; manual interpretation only" |
| Wrong reference standard | "No independent reference standard stated" |
| Wrong study design | "Case report (n=1)" |
| Wrong outcome | "No diagnostic accuracy metrics reported" |
| Insufficient data | "Sensitivity/specificity cannot be extracted; author contacted, no response" |
| Duplicate cohort | "Overlapping cohort with [study]; included larger cohort" |
| Not original research | "Review article" |
| Language | "Full text in [language], no translation available" |

## PRISMA 2020 flow diagram

```text
PRISMA 2020 Flow Diagram

Identification
- Records identified from databases (n = )
  - PubMed (n = )
  - EMBASE (n = )
  - Cochrane (n = )
  - Other databases (n = )
- Records identified from other sources (n = )
  - Grey literature (n = )
  - Citation searching (n = )
  - Author contact (n = )

Screening
- Records after duplicates removed (n = )
- Records screened (n = )
- Records excluded (n = )

Full-text assessment
- Full-texts sought for retrieval (n = )
- Full-texts not retrieved (n = )
- Full-texts assessed for eligibility (n = )
- Full-texts excluded (n = )
  - Reason 1 (n = )
  - Reason 2 (n = )
  - ...

Included
- Studies included in qualitative synthesis (n = )
- Studies included in quantitative synthesis (meta-analysis) (n = )
```

## Inter-reviewer agreement

```text
Title/abstract screening agreement
- Cohen's kappa:
- Agreement percentage:
- Conflicts resolved by discussion: [n]
- Conflicts resolved by third reviewer: [n]

Full-text screening agreement
- Cohen's kappa:
- Agreement percentage:
- Conflicts resolved by discussion: [n]
- Conflicts resolved by third reviewer: [n]
```

## Common screening pitfalls

| Pitfall | Consequence | Prevention |
|---|---|---|
| Single reviewer screens | AMSTAR-2 critical flaw, high ROB | Always dual independent screening |
| No pilot calibration | Low initial agreement, many conflicts | Pilot 50-100 records together |
| Vague exclusion reasons | Cannot reproduce, PRISMA non-compliant | Use specific exclusion categories |
| "Maybe" pile too large | Screening bottleneck | Clarify eligibility before full-text phase |
| Inaccessible full-texts not documented | PRISMA flow incomplete | Document retrieval failures, contact authors |

## Output

```text
Screening Protocol
- Reviewers: [n, roles]
- Tool: [platform]
- Pilot: [n records, agreement results]

Eligibility criteria (applied at each phase)
- Title/abstract:
- Full-text:

PRISMA flow diagram
[filled template with available counts]

Inter-reviewer agreement
- Phase 1 kappa:
- Phase 2 kappa:

Screening gaps
- [incomplete information to fix before manuscript]

Author input needed
- [missing counts, exclusion decisions requiring author confirmation]
```
