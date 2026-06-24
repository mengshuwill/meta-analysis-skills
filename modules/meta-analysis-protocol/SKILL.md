---
name: meta-analysis-protocol
description: "Develop a PRISMA-P-compliant meta-analysis protocol and register it on PROSPERO. Pre-specify all analysis decisions (synthesis model, heterogeneity exploration, subgroup/meta-regression, sensitivity analyses, publication bias method) before seeing extracted data. Use when the user asks about PROSPERO registration, PRISMA-P, protocol writing, a priori analysis plan, \"怎么注册PROSPERO？\", \"protocol怎么写？\", or needs to lock the analysis plan before starting screening. Produces a protocol summary with PRISMA-P compliance audit, a priori analysis plan, and a protocol deviations log template. Never invents PROSPERO IDs or claims registration when not done."
---

# Protocol Development & Registration (方案制定与注册)

## Overview

Use this skill to develop a protocol that turns a review question into a pre-specified,
reproducible analysis plan, and to register it on PROSPERO. The protocol is the contract
between the review team and readers: it declares what was planned before seeing data and
makes post-hoc changes transparent.

## Core stance

- **Protocol before data.** Every analysis decision -- synthesis model, subgroup variables,
  sensitivity analyses, publication bias method -- must be declared before seeing extracted
  data. Post-hoc analyses are allowed only if labeled as exploratory.
- **PROSPERO registration is the standard.** For DTA and prediction model MAs, register on
  PROSPERO before screening begins. If PROSPERO does not accept the topic (e.g., scoping
  review), document the protocol elsewhere (OSF, institutional repository).
- **Pre-specify the primary analysis.** One model, one metric, one set of covariates.
  Everything else is secondary or exploratory. Without a primary analysis, there is no
  protection against fishing.
- **Plan for heterogeneity.** Assume there will be heterogeneity. Pre-specify how you will
  explore it (subgroup, meta-regression, sensitivity) and what you will do if pooling is
  not appropriate.
- **Document deviations honestly.** Any change from the protocol goes in the deviations log
  with date, rationale, and impact. This is not a failure -- it is transparency.
- **Integrity.** Never fabricate a PROSPERO ID, claim registration when not done, or
  present post-hoc decisions as a priori.

## When to use

- "Write a PROSPERO protocol for my imaging AI DTA meta-analysis." / "帮我写PROSPERO注册方案。"
- "Is my protocol PRISMA-P compliant?"
- "What should I pre-specify in my analysis plan?"
- "How do I document protocol deviations?" / "方案改了怎么记录？"
- After question formulation (from `meta-analysis-question`), before screening starts.

## When to open extra files

| File | Open when |
|---|---|
| `references/protocol.md` | Quick PRISMA-P template and a priori analysis plan structure |
| `references/sources.md` | PRISMA-P, PROSPERO, Cochrane DTA Handbook references |
| `references/synthesis.md` | Pre-specifying the synthesis model and heterogeneity plan |
| `references/quality.md` | Pre-specifying the ROB tool and sensitivity analyses |

## Workflow

1. **Confirm the review question** -- reuse PICO/PPDRO from `meta-analysis-question` or
   build it if not yet done.
2. **Draft PROSPERO registration** -- title, review team, PICO, eligibility, search plan,
   ROB tool, synthesis plan, subgroup/sensitivity analyses, publication bias method.
3. **Audit PRISMA-P compliance** -- check each of the 17 PRISMA-P items against the
   protocol. Flag missing pre-specifications.
4. **Write the a priori analysis plan** -- primary model, heterogeneity measures,
   pre-specified subgroup variables (with rationale), meta-regression covariates (if
   n >= 10), sensitivity analyses (at minimum: ROB exclusion), publication bias method.
5. **Set up the deviations log** -- template with date, original plan, change, rationale,
   impact columns.
6. **Flag gaps** -- what is not yet pre-specified that must be before data extraction.
7. **Return** protocol summary + PRISMA-P audit + analysis plan + deviations log.

## Output contract

1. **`PROSPERO registration summary`** -- title, team, PICO, methods, status (registered
   / submitted / in preparation / not applicable), PROSPERO ID if available.
2. **`PRISMA-P compliance`** -- per-item audit: PRESENT / PARTIAL / MISSING, with fix
   for each gap.
3. **`A priori analysis plan`** -- primary synthesis model, heterogeneity assessment,
   subgroup analyses (with rationale), meta-regression (with covariates and rationale),
   sensitivity analyses (with rule), publication bias method.
4. **`Protocol deviations log`** -- template ready for use, with columns.
5. **`Protocol gaps`** -- missing pre-specifications that must be addressed before
   data extraction.
6. **`Author input needed`** -- review team details, PROSPERO account status, access
   to databases, statistical software preferences.

## Quality bar

A good protocol reads like a PROSPERO submission a methods reviewer would approve without
revision: the question is specific, the methods are pre-specified, the analysis plan is
complete, and there are no vague "we will explore heterogeneity" statements -- every
analysis has a named method, a rationale, and a decision rule.

## Handoffs

- Finalize the review question → `meta-analysis-question`.
- Design the search strategy from eligibility criteria → `meta-analysis-search`.
- Confirm ROB tool selection and sensitivity → `meta-analysis-quality`.
- Confirm synthesis model choice → `meta-analysis-synthesis`.
- If prediction model MA → `meta-analysis-prediction`.
- PRISMA-P feeds into PRISMA-DTA/PRISMA at reporting → `meta-analysis-reporting`.
- This skill develops protocols; it does not register them on behalf of the author.
