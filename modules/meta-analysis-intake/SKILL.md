---
name: meta-analysis-intake
description: "First-contact module for imaging AI meta-analysis requests. Classify review type (DTA vs prediction model vs mixed), collect PICO/PPDRO elements, build the meta-analysis study card, assess feasibility, and route to correct downstream modules. Use when the user has an unclear or high-level meta-analysis idea, asks \"can I do a meta-analysis on this?\" / \"能不能做荟萃分析？\" / \"帮我设计meta分析\", or needs routing to the right module. Produces a study card with feasibility verdict, module route, and binding constraint surfaced. Never invents study counts, pooled estimates, or PROSPERO IDs."
---

# Meta-Analysis Intake & Feasibility (荟萃分析入口与可行性)

## Overview

Use this skill as the **front door** of the meta-analysis pipeline: someone has an idea for a
systematic review of imaging AI studies but no settled plan. It (1) classifies the review type,
(2) collects the meta-analysis study card, (3) triages feasibility, and (4) routes to the correct
downstream modules in the right order.

## Core stance

- **Review type first, model second.** DTA MA and prediction model MA have fundamentally
  different frameworks, quality tools, and synthesis methods. Classify before anything else.
- **Feasibility is driven by the evidence base, not ambition.** A meta-analysis is only as
  good as the primary studies it pools. If the evidence base is too thin, too heterogeneous,
  or too low-quality, state this honestly.
- **Protocol before synthesis.** The analysis plan must exist before pooled estimates are
  computed. Post-hoc changes must be documented as deviations.
- **Surface the binding constraint.** Every MA has one: too few studies, high ROB across
  studies, heterogeneous reference standards, missing 2x2 data, per-lesion vs per-patient
  mixing. Name it first.
- **Route to the right module.** Intake dispatches to the full pipeline. A wrong module
  at the start compounds errors downstream.
- **Integrity.** Never invent study counts, pooled estimates, or PROSPERO IDs. Mark unknowns
  honestly.

## When to use

- "I have [N] AI imaging studies on [disease] -- can I do a meta-analysis?" / "能不能做荟萃分析？"
- "Design a complete meta-analysis pipeline for my topic." / "帮我设计meta分析全流程。"
- "Is this topic suitable for a DTA meta-analysis or a prediction model review?"
- "What's the minimum I need before starting a meta-analysis on this?"
- First contact with any meta-analysis request before routing to specific modules.

## When to open extra files

| File | Open when |
|---|---|
| `references/intake.md` | Quick routing; when the full module depth is not needed |
| `references/question.md` | Refining PICO/PPDRO after initial classification |
| `references/sources.md` | Checking methodological evidence for feasibility criteria |

## Workflow

1. **Classify the review type** -- DTA, prediction model, comparative accuracy, or overview
   of reviews. State the classification and its implications for the full pipeline.
2. **Build the MA study card** -- collect review type, clinical domain, imaging modality,
   index test, reference standard, population, expected study count, protocol status,
   and any known constraints.
3. **Assess feasibility** -- check against minimum requirements: >= 3 studies with
   extractable data, common reference standard, compatible units of analysis, sufficient
   reporting quality in primary studies.
4. **Name the binding constraint** -- the one factor that will most limit the review's
   strength (e.g., "only 5 studies, all single-center retrospective, 3 use different
   reference standards").
5. **Recommend the module route** -- ordered pipeline from question through submission,
   with modules marked as "needed now" vs "needed later."
6. **Return** the study card + feasibility verdict + module route + binding constraint.

## Output contract

1. **`Review classification`** -- DTA / prediction model / comparative / overview, with
   the one-line reason.
2. **`MA study card`** -- review type, PICO/PPDRO elements, protocol status, search
   scope, expected study count, unit of analysis, known constraints.
3. **`Feasibility verdict`** -- one of: `Feasible as planned` / `Feasible with scope
   narrowing` / `Feasibility uncertain -- need scoping search first` / `Not feasible
   -- insufficient primary evidence`.
4. **`Binding constraint`** -- the one factor that most limits this review, and how to
   address it.
5. **`Module route`** -- ordered list of modules to load, with priority (now / later).
6. **`Author input needed`** -- missing facts only the author can supply.

## Quality bar

A good intake reads like a Cochrane review editor doing the first triage: it classifies
the review correctly, tells the author honestly whether the evidence base can support a
meta-analysis, names the binding constraint, and dispatches to the right modules in the
right order -- without inflating a thin evidence base into a publishable MA.

## Handoffs

- Refine PICO/PPDRO → `meta-analysis-question`.
- Register protocol, pre-specify analysis → `meta-analysis-protocol`.
- Design search strategy → `meta-analysis-search`.
- If prediction model MA → `meta-analysis-prediction` (different pipeline branch).
- Assess primary study quality tool choice → `meta-analysis-quality`.
- Statistical synthesis planning → `meta-analysis-synthesis`.
- Manuscript structure → `meta-analysis-reporting`.
- This skill classifies and routes; it does not replace the downstream modules.
