#!/usr/bin/env python3
"""Quick Markdown audit for a meta-analysis study card."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any


TEMPLATE = {
    "review_type": "DTA | prediction_model | mixed | overview_of_reviews",
    "clinical_domain": "",
    "imaging_modality": "CT | MRI | PET/CT | ultrasound | X-ray | multimodal",
    "index_test": "",
    "reference_standard": "",
    "n_studies_included": 0,
    "n_patients": 0,
    "protocol_status": "registered | in_preparation | not_yet",
    "prospero_id": "",
    "search_date": "",
    "databases_searched": "PubMed, EMBASE, ...",
    "screening_method": "dual_independent | single | mixed",
    "extraction_method": "dual_independent | single | mixed",
    "quality_tool": "QUADAS-2 | PROBAST | AMSTAR-2 | mixed",
    "synthesis_model": "bivariate | HSROC | univariate | meta_regression | random_effects",
    "publication_bias_method": "Deeks | funnel | Egger | other | not_assessed",
    "prisma_checklist": "PRISMA_2020 | PRISMA_DTA_2018 | PRISMA_AI",
    "unit_of_analysis": "patient | lesion | study | mixed",
    "inter_reviewer_agreement_reported": False,
    "prediction_region_reported": False,
    "sensitivity_analyses_reported": False,
    "grade_assessed": False,
}


def as_bool(value: Any) -> bool:
    if isinstance(value, bool):
        return value
    if isinstance(value, str):
        return value.strip().lower() in {"1", "true", "yes", "y"}
    return bool(value)


def risk(level: str, item: str, reason: str, fix: str) -> dict[str, str]:
    return {"level": level, "item": item, "reason": reason, "fix": fix}


def audit(card: dict[str, Any]) -> list[dict[str, str]]:
    risks: list[dict[str, str]] = []
    review_type = str(card.get("review_type", "")).lower()
    n_studies = int(card.get("n_studies_included") or 0)
    synthesis_model = str(card.get("synthesis_model", "")).lower()
    bias_method = str(card.get("publication_bias_method", "")).lower()
    unit = str(card.get("unit_of_analysis", "")).lower()
    screening = str(card.get("screening_method", "")).lower()
    extraction = str(card.get("extraction_method", "")).lower()
    quality_tool = str(card.get("quality_tool", "")).lower()

    # Protocol
    if not card.get("protocol_status") or card.get("protocol_status") == "not_yet":
        risks.append(risk(
            "blocking",
            "Protocol registration",
            "No protocol is registered or documented.",
            "Register on PROSPERO before screening begins, or document protocol on OSF with date.",
        ))

    # Review type classification
    if review_type not in {"dta", "prediction_model", "mixed", "overview_of_reviews"}:
        risks.append(risk(
            "high",
            "Review type",
            f"Review type is `{review_type or 'unknown'}`, not clearly classified.",
            "Classify as DTA, prediction_model, mixed, or overview_of_reviews before proceeding.",
        ))

    # Model choice for DTA
    if "dta" in review_type and synthesis_model in {"univariate", "fixed_effect", "fixed-effects"}:
        risks.append(risk(
            "blocking",
            "Synthesis model (DTA)",
            f"DTA reviews must use bivariate model or HSROC, not `{synthesis_model}`.",
            "Use bivariate random-effects model (Reitsma) or HSROC (Rutter & Gatsonis). Separate univariate pooling is invalid for DTA.",
        ))

    # Bias method for DTA
    if "dta" in review_type and bias_method in {"egger", "egger's"}:
        risks.append(risk(
            "blocking",
            "Publication bias method (DTA)",
            "Egger's test is not valid for DTA meta-analysis. Use Deeks' funnel plot asymmetry test.",
            "Apply Deeks' test (Deeks et al., 2005). If Deeks' test is not possible, state limitation and use funnel plot descriptively.",
        ))

    # Tool for prediction model
    if "prediction" in review_type and "quadas" in quality_tool:
        risks.append(risk(
            "blocking",
            "ROB tool (prediction model)",
            "QUADAS-2 is for diagnostic accuracy studies, not prediction model studies. Use PROBAST.",
            "Apply PROBAST (Wolff et al., 2019) for prediction model studies. QUADAS-2 is not designed for this study type.",
        ))

    # Tool for DTA
    if "dta" in review_type and "probast" in quality_tool:
        risks.append(risk(
            "blocking",
            "ROB tool (DTA)",
            "PROBAST is for prediction model studies, not diagnostic accuracy studies. Use QUADAS-2.",
            "Apply QUADAS-2 (Whiting et al., 2011) for DTA studies. PROBAST is not designed for this study type.",
        ))

    # Dual screening
    if screening not in {"dual_independent", "dual"}:
        risks.append(risk(
            "high",
            "Screening method",
            f"Screening method is `{screening or 'unknown'}`, not dual independent. AMSTAR-2 rates single-reviewer screening as critical weakness.",
            "Use dual independent screening with conflict resolution by third reviewer. At minimum, have second reviewer check excluded full-texts.",
        ))

    # Dual extraction
    if extraction not in {"dual_independent", "dual"}:
        risks.append(risk(
            "high",
            "Extraction method",
            f"Extraction method is `{extraction or 'unknown'}`, not dual independent.",
            "Use dual independent extraction. Measure and report inter-extractor agreement.",
        ))

    # Study count
    if n_studies <= 0:
        risks.append(risk("high", "Study count", "Number of included studies is missing.", "Report number of studies included in quantitative synthesis."))
    elif n_studies < 3:
        risks.append(risk(
            "high",
            "Study count",
            f"{n_studies} studies is too few for meaningful meta-analysis.",
            "Consider descriptive synthesis only. Bivariate model may not converge with < 3 studies.",
        ))
    elif n_studies < 5:
        risks.append(risk(
            "medium",
            "Study count",
            f"{n_studies} studies is marginal for bivariate model.",
            "State that bivariate model may be unstable. Consider HSROC as alternative. Do not attempt meta-regression.",
        ))
    elif n_studies < 10:
        risks.append(risk(
            "medium",
            "Meta-regression power",
            f"{n_studies} studies is insufficient for meta-regression (rule of thumb: >= 10 per covariate).",
            "If meta-regression is planned, label as exploratory. Do not draw strong conclusions from underpowered meta-regression.",
        ))

    # Search coverage
    databases = str(card.get("databases_searched", "")).lower()
    if "pubmed" not in databases or "embase" not in databases:
        risks.append(risk(
            "high",
            "Search coverage",
            "PubMed and EMBASE are the minimum databases for a systematic review.",
            "Add EMBASE (if missing) or PubMed (if missing). Document all databases per PRISMA-S.",
        ))

    # Search date
    if not card.get("search_date"):
        risks.append(risk(
            "high",
            "Search date",
            "Search date is not documented.",
            "Report the exact date of the last search. Update search if > 6-12 months before submission.",
        ))

    # Unit of analysis
    if unit == "mixed":
        risks.append(risk(
            "high",
            "Unit of analysis",
            "Per-lesion and per-patient data are mixed without explicit handling.",
            "Separate per-patient and per-lesion analyses, or explicitly model the unit-of-analysis difference.",
        ))

    # Prediction region
    if not as_bool(card.get("prediction_region_reported")):
        risks.append(risk(
            "medium",
            "Prediction region",
            "95% prediction region is not reported.",
            "Add prediction region to SROC plot and results text. Prediction regions show where a future study's true value is likely to lie.",
        ))

    # Sensitivity analyses
    if not as_bool(card.get("sensitivity_analyses_reported")):
        risks.append(risk(
            "medium",
            "Sensitivity analyses",
            "No sensitivity analyses are reported.",
            "Add at minimum: ROB exclusion sensitivity, leave-one-out, and alternate continuity correction.",
        ))

    # Inter-reviewer agreement
    if not as_bool(card.get("inter_reviewer_agreement_reported")):
        risks.append(risk("low", "Inter-reviewer agreement", "Screening and extraction agreement is not reported.", "Report Cohen's kappa or agreement % for both screening and extraction phases."))

    # GRADE
    if not as_bool(card.get("grade_assessed")):
        risks.append(risk("low", "GRADE / Certainty", "Certainty of evidence is not assessed.", "Add GRADE assessment or state why GRADE was not applied (e.g., GRADE for DTA is developing)."))

    return risks


def render(card: dict[str, Any], risks: list[dict[str, str]]) -> str:
    lines = [
        "# Meta-Analysis Study Audit",
        "",
        "## Study card",
        "",
    ]
    for key in TEMPLATE:
        lines.append(f"- {key}: {card.get(key, '')}")
    lines.extend(["", "## Risks", ""])
    if not risks:
        lines.append("- No major risk detected by the quick audit. Manual methodological review is still required.")
    else:
        lines.append("| Level | Item | Reason | Suggested fix |")
        lines.append("|---|---|---|---|")
        for item in risks:
            lines.append(f"| {item['level']} | {item['item']} | {item['reason']} | {item['fix']} |")
    lines.extend(["", "## Note", "", "This script is a screening helper. It does not replace methodological review or PRISMA compliance audit."])
    return "\n".join(lines)


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Quick audit for meta-analysis study cards.")
    parser.add_argument("--input", help="Path to JSON study card.")
    parser.add_argument("--json", help="Inline JSON study card.")
    parser.add_argument("--template", action="store_true", help="Print a JSON template and exit.")
    return parser.parse_args(argv)


def main(argv: list[str]) -> int:
    args = parse_args(argv)
    if args.template:
        print(json.dumps(TEMPLATE, indent=2, ensure_ascii=False))
        return 0
    if args.input:
        card = json.loads(Path(args.input).read_text(encoding="utf-8-sig"))
    elif args.json:
        card = json.loads(args.json)
    else:
        print("Provide --input, --json, or --template.", file=sys.stderr)
        return 2
    print(render(card, audit(card)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
