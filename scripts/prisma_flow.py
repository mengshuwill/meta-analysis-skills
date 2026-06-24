#!/usr/bin/env python3
"""Generate PRISMA 2020 flow diagram data from screening counts.

Outputs a structured summary for manuscript Methods and a JSON structure
for flow-diagram plotting tools (PRISMA2020 R package format).
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generate PRISMA 2020 flow diagram data from screening counts."
    )
    parser.add_argument("--input", help="Path to JSON file with screening counts.")
    parser.add_argument("--json-input", help="Inline JSON with screening counts.")
    parser.add_argument("--format", choices=["markdown", "json", "both"], default="both",
                        help="Output format (default: both).")
    return parser.parse_args(argv)


PRISMA_TEMPLATE = {
    "databases": {
        "PubMed": 0,
        "EMBASE": 0,
        "Cochrane": 0,
        "Web of Science": 0,
        "other": 0,
    },
    "registers": 0,
    "other_sources": {
        "citation_searching": 0,
        "grey_literature": 0,
        "author_contact": 0,
    },
    "duplicates_removed": 0,
    "records_screened": 0,
    "records_excluded": 0,
    "full_text_sought": 0,
    "full_text_not_retrieved": 0,
    "full_text_assessed": 0,
    "exclusion_reasons": {},
    "studies_included_qualitative": 0,
    "studies_included_quantitative": 0,
}


def validate_counts(data: dict) -> list[str]:
    issues = []
    db_total = sum(data.get("databases", {}).values())
    other_total = data.get("registers", 0) + sum(data.get("other_sources", {}).values())
    total_identified = db_total + other_total

    records_after_dedup = total_identified - data.get("duplicates_removed", 0)
    screened = data.get("records_screened", 0)

    if records_after_dedup != screened and records_after_dedup > 0:
        issues.append(
            f"Records after dedup ({records_after_dedup}) != records screened ({screened}). "
            "These should be equal per PRISMA 2020."
        )

    excluded_at_title_abstract = data.get("records_excluded", 0)
    sought = data.get("full_text_sought", 0)
    if screened - excluded_at_title_abstract != sought and screened > 0:
        issues.append(
            f"Screened ({screened}) - excluded ({excluded_at_title_abstract}) != "
            f"full-texts sought ({sought}). Check counts."
        )

    not_retrieved = data.get("full_text_not_retrieved", 0)
    assessed = data.get("full_text_assessed", 0)
    if sought - not_retrieved != assessed and sought > 0:
        issues.append(
            f"Full-texts sought ({sought}) - not retrieved ({not_retrieved}) != "
            f"full-texts assessed ({assessed}). Check counts."
        )

    excluded_at_full_text = sum(data.get("exclusion_reasons", {}).values())
    included_qual = data.get("studies_included_qualitative", 0)
    if assessed - excluded_at_full_text != included_qual and assessed > 0:
        issues.append(
            f"Full-texts assessed ({assessed}) - excluded ({excluded_at_full_text}) != "
            f"included qualitative ({included_qual}). Check counts."
        )

    included_quant = data.get("studies_included_quantitative", 0)
    if included_quant > included_qual:
        issues.append(
            f"Studies in quantitative synthesis ({included_quant}) > "
            f"studies in qualitative synthesis ({included_qual}). Check counts."
        )

    return issues


def render_markdown(data: dict) -> str:
    db = data.get("databases", {})
    other_src = data.get("other_sources", {})
    reasons = data.get("exclusion_reasons", {})

    db_total = sum(db.values())
    other_total = data.get("registers", 0) + sum(other_src.values())

    lines = [
        "# PRISMA 2020 Flow Diagram",
        "",
        "## Identification",
        f"- Records identified from databases (n = {db_total})",
    ]
    for name, count in db.items():
        if count > 0:
            lines.append(f"  - {name} (n = {count})")
    if data.get("registers", 0) > 0:
        lines.append(f"- Records identified from registers (n = {data['registers']})")
    if other_total > 0:
        lines.append(f"- Records identified from other sources (n = {other_total})")
        for name, count in other_src.items():
            if count > 0:
                lines.append(f"  - {name.replace('_', ' ').title()} (n = {count})")

    lines.extend([
        "",
        "## Screening",
        f"- Records after duplicates removed (n = {db_total + other_total - data.get('duplicates_removed', 0)})",
        f"- Records screened (n = {data.get('records_screened', 0)})",
        f"- Records excluded at title/abstract (n = {data.get('records_excluded', 0)})",
        "",
        "## Full-text assessment",
        f"- Full-texts sought for retrieval (n = {data.get('full_text_sought', 0)})",
        f"- Full-texts not retrieved (n = {data.get('full_text_not_retrieved', 0)})",
        f"- Full-texts assessed for eligibility (n = {data.get('full_text_assessed', 0)})",
        f"- Full-texts excluded (n = {sum(reasons.values())})",
    ])

    if reasons:
        for reason, count in sorted(reasons.items(), key=lambda x: -x[1]):
            lines.append(f"  - {reason} (n = {count})")

    lines.extend([
        "",
        "## Included",
        f"- Studies included in qualitative synthesis (n = {data.get('studies_included_qualitative', 0)})",
        f"- Studies included in quantitative synthesis / meta-analysis (n = {data.get('studies_included_quantitative', 0)})",
    ])

    issues = validate_counts(data)
    if issues:
        lines.extend(["", "## Validation issues", ""])
        for issue in issues:
            lines.append(f"- {issue}")

    return "\n".join(lines)


def to_prisma_r_format(data: dict) -> dict:
    """Convert to format compatible with PRISMA2020 R package."""
    db = data.get("databases", {})
    other_src = data.get("other_sources", {})
    reasons = data.get("exclusion_reasons", {})

    return {
        "previous_studies": None,
        "databases": {k: v for k, v in db.items() if v > 0},
        "registers": {"Registers": data.get("registers", 0)} if data.get("registers", 0) > 0 else {},
        "other_sources": {k.replace("_", " ").title(): v for k, v in other_src.items() if v > 0},
        "duplicates_removed": data.get("duplicates_removed", 0),
        "records_excluded": data.get("records_excluded", 0),
        "full_text_not_retrieved": data.get("full_text_not_retrieved", 0),
        "exclusion_reasons": reasons,
        "studies_included_qualitative": data.get("studies_included_qualitative", 0),
        "studies_included_quantitative": data.get("studies_included_quantitative", 0),
    }


def main(argv: list[str]) -> int:
    args = parse_args(argv)

    if args.input:
        data = json.loads(Path(args.input).read_text(encoding="utf-8-sig"))
    elif args.json_input:
        data = json.loads(args.json_input)
    else:
        print(json.dumps(PRISMA_TEMPLATE, indent=2, ensure_ascii=False))
        return 0

    if args.format in ("markdown", "both"):
        print(render_markdown(data))
        if args.format == "both":
            print("\n---\n")

    if args.format in ("json", "both"):
        print(json.dumps(to_prisma_r_format(data), indent=2, ensure_ascii=False))

    issues = validate_counts(data)
    return 1 if issues else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
