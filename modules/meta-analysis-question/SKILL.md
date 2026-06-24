---
name: meta-analysis-question
description: "Formulate a precise, answerable systematic review question for imaging AI meta-analyses. Distinguish DTA reviews (PICO framework, sensitivity/specificity) from prediction model reviews (PPDRO framework, c-index/calibration). Define index test, reference standard, target condition, population, and outcomes with eligibility criteria. Use when the user asks about PICO, PPDRO, review question formulation, eligibility criteria, \"我的问题是什么框架？\", \"怎么定义纳入排除标准？\", or needs to refine a vague review idea into a protocol-ready question. Produces a structured review question with feasibility check and eligibility criteria. Never invents a review question that the evidence base cannot support."
---

# Review Question Formulation (综述问题构建)

## Overview

Use this skill to turn "I want to do a meta-analysis of AI in imaging" into a precise,
answerable, protocol-ready systematic review question. It distinguishes DTA from prediction
model frameworks, applies PICO or PPDRO, defines eligibility criteria, and checks whether
the question is feasible given the expected evidence base.

## Core stance

- **Framework before question.** DTA reviews use PICO (Population, Index test, Comparator
  reference standard, Outcome). Prediction model reviews use PPDRO (Population, Predictive
  model, Diagnostic/prognostic outcome, Reference standard, Outcome measures). Using the
  wrong framework produces the wrong review.
- **Specificity over breadth.** A question that is "AI for cancer diagnosis" is unanswerable.
  Narrow by disease, modality, model type, reference standard, and outcome until the pooled
  estimate means something clinically interpretable.
- **The reference standard defines the ceiling.** If the reference standard is imperfect
  (biopsy sampling error, inter-reader variability, incomplete verification), pooled
  sensitivity and specificity are biased. Acknowledge this in the question formulation.
- **Eligibility criteria are the contract.** What goes in and what stays out must be
  explicit and reproducible. Vague eligibility produces unreproducible reviews.
- **Feasibility is part of question formulation.** A perfectly formulated question with 2
  eligible studies is not a viable MA. Adjust scope or acknowledge descriptive-only.
- **Integrity.** Never fabricate a PICO that does not match the evidence. Never claim a
  reference standard is gold-standard when it is not.

## When to use

- "Formulate a PICO for my AI imaging meta-analysis." / "帮我构建PICO问题。"
- "Is this a DTA review or a prediction model review?" / "这是诊断准确性还是预测模型MA？"
- "What should my eligibility criteria be?"
- "My question is too broad -- help me narrow it." / "我的问题太宽了怎么缩小范围？"
- Before writing a PROSPERO protocol (handoff to `meta-analysis-protocol`).

## When to open extra files

| File | Open when |
|---|---|
| `references/question.md` | Quick PICO/PPDRO templates and feasibility checklist |
| `references/sources.md` | Checking methodological references for DTA vs prediction model distinctions |

## Workflow

1. **Classify the review type** -- DTA, prediction model, comparative accuracy, or overview.
   If the user is unsure, walk through the decision tree.
2. **Build the PICO or PPDRO** -- population, index test/predictive model, reference
   standard/outcome, primary outcome. Fill each element concretely.
3. **Define eligibility criteria** -- inclusion and exclusion, with rationale. Study
   designs, language, date range, publication status.
4. **Check feasibility** -- rough estimate of eligible studies, major heterogeneity
   concerns, minimum viable study count.
5. **Refine scope** -- if too broad, narrow by disease, modality, model type, or
   reference standard. If too narrow, consider broadening one dimension.
6. **Return** structured question + eligibility criteria + feasibility assessment.

## Output contract

1. **`Review type`** -- DTA / prediction model / comparative / overview, with rationale.
2. **`Structured question (PICO/PPDRO)`** -- each element fully specified.
3. **`Eligibility criteria`** -- inclusion and exclusion, with rationale for each.
4. **`Feasibility assessment`** -- expected studies, major heterogeneity concern,
   minimum viable count, recommendation (proceed / narrow scope / reconsider).
5. **`Refinement suggestions`** -- if scope needs adjustment, with concrete changes.
6. **`Author input needed`** -- missing facts only the author can supply.

## Quality bar

A good question formulation sounds like a Cochrane information specialist reviewing a
title registration: it uses the correct framework, names the specific index test and
reference standard, defines replicable eligibility criteria, and honestly assesses
whether the question is answerable with existing evidence -- without letting enthusiasm
override feasibility.

## Handoffs

- Register the protocol with the finalized question → `meta-analysis-protocol`.
- Design the search from eligibility criteria → `meta-analysis-search`.
- If prediction model review → `meta-analysis-prediction` (different framework applies).
- Intake classification if not yet done → `meta-analysis-intake`.
- This skill formulates questions; it does not conduct the review.
