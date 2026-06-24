#!/usr/bin/env python3
"""Export meta-analysis synthesis results for forest/SROC plotting tools.

Takes study-level and pooled estimates as JSON input and exports formatted data
for R meta/mada/metafor or Python statsmodels plotting.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Export synthesis results for forest/SROC plotting."
    )
    parser.add_argument("--input", help="Path to JSON file with synthesis results.")
    parser.add_argument("--json-input", help="Inline JSON with synthesis results.")
    parser.add_argument("--format", choices=["csv", "json", "both"], default="both",
                        help="Output format (default: both).")
    parser.add_argument("--output-dir", help="Directory to write output files (default: stdout).")
    return parser.parse_args(argv)


TEMPLATE = {
    "review_type": "DTA",
    "synthesis_model": "bivariate",
    "studies": [
        {
            "study": "Author 2024",
            "tp": 0, "fp": 0, "fn": 0, "tn": 0,
            "sensitivity": 0.0, "sensitivity_ci_lower": 0.0, "sensitivity_ci_upper": 0.0,
            "specificity": 0.0, "specificity_ci_lower": 0.0, "specificity_ci_upper": 0.0,
            "weight": 0.0,
        }
    ],
    "pooled": {
        "sensitivity": 0.0, "sensitivity_ci_lower": 0.0, "sensitivity_ci_upper": 0.0,
        "specificity": 0.0, "specificity_ci_lower": 0.0, "specificity_ci_upper": 0.0,
        "prediction_region_sens_lower": 0.0, "prediction_region_sens_upper": 0.0,
        "prediction_region_spec_lower": 0.0, "prediction_region_spec_upper": 0.0,
        "i2_sensitivity": 0.0, "i2_specificity": 0.0, "tau2": 0.0,
    },
}


def export_forest_csv(data: dict) -> str:
    """Export study-level data as CSV for forest plot tools."""
    lines = ["study,tp,fp,fn,tn,sensitivity,se_ci_low,se_ci_high,specificity,sp_ci_low,sp_ci_high,weight"]
    for s in data.get("studies", []):
        lines.append(
            f"{s['study']},{s.get('tp','')},{s.get('fp','')},{s.get('fn','')},{s.get('tn','')},"
            f"{s.get('sensitivity','')},{s.get('sensitivity_ci_lower','')},{s.get('sensitivity_ci_upper','')},"
            f"{s.get('specificity','')},{s.get('specificity_ci_lower','')},{s.get('specificity_ci_upper','')},"
            f"{s.get('weight','')}"
        )
    return "\n".join(lines)


def export_sroc_json(data: dict) -> dict:
    """Export SROC data points and summary in structured format."""
    pooled = data.get("pooled", {})
    return {
        "studies": [
            {
                "study": s["study"],
                "fpr": round(1 - s.get("specificity", 0), 4),
                "sensitivity": s.get("sensitivity"),
                "size": s.get("tp", 0) + s.get("fp", 0) + s.get("fn", 0) + s.get("tn", 0),
            }
            for s in data.get("studies", [])
        ],
        "summary": {
            "sensitivity": pooled.get("sensitivity"),
            "specificity": pooled.get("specificity"),
            "fpr": round(1 - pooled.get("specificity", 0), 4),
        },
        "confidence_region": {
            "sens_lower": pooled.get("sensitivity_ci_lower"),
            "sens_upper": pooled.get("sensitivity_ci_upper"),
            "spec_lower": pooled.get("specificity_ci_lower"),
            "spec_upper": pooled.get("specificity_ci_upper"),
        },
        "prediction_region": {
            "sens_lower": pooled.get("prediction_region_sens_lower"),
            "sens_upper": pooled.get("prediction_region_sens_upper"),
            "spec_lower": pooled.get("prediction_region_spec_lower"),
            "spec_upper": pooled.get("prediction_region_spec_upper"),
        },
        "heterogeneity": {
            "i2_sensitivity": pooled.get("i2_sensitivity"),
            "i2_specificity": pooled.get("i2_specificity"),
            "tau2": pooled.get("tau2"),
        },
    }


def export_pooled_summary(data: dict) -> str:
    """Export pooled estimates as a summary line."""
    pooled = data.get("pooled", {})
    lines = ["# Pooled Estimates Summary", ""]
    lines.append(f"Model: {data.get('synthesis_model', 'unknown')}")
    lines.append(f"Review type: {data.get('review_type', 'unknown')}")
    lines.append(f"Studies: {len(data.get('studies', []))}")
    lines.append("")
    lines.append("| Parameter | Estimate | 95% CI Lower | 95% CI Upper |")
    lines.append("|---|---|---|---|")
    lines.append(f"| Sensitivity | {pooled.get('sensitivity', 'N/A')} | "
                 f"{pooled.get('sensitivity_ci_lower', 'N/A')} | "
                 f"{pooled.get('sensitivity_ci_upper', 'N/A')} |")
    lines.append(f"| Specificity | {pooled.get('specificity', 'N/A')} | "
                 f"{pooled.get('specificity_ci_lower', 'N/A')} | "
                 f"{pooled.get('specificity_ci_upper', 'N/A')} |")
    lines.append("")
    lines.append("| Heterogeneity | Value |")
    lines.append("|---|---|")
    lines.append(f"| I² (sensitivity) | {pooled.get('i2_sensitivity', 'N/A')} |")
    lines.append(f"| I² (specificity) | {pooled.get('i2_specificity', 'N/A')} |")
    lines.append(f"| τ² | {pooled.get('tau2', 'N/A')} |")
    return "\n".join(lines)


def main(argv: list[str]) -> int:
    args = parse_args(argv)

    if args.input:
        data = json.loads(Path(args.input).read_text(encoding="utf-8-sig"))
    elif args.json_input:
        data = json.loads(args.json_input)
    else:
        print(json.dumps(TEMPLATE, indent=2, ensure_ascii=False))
        return 0

    csv_data = export_forest_csv(data)
    sroc_data = export_sroc_json(data)
    summary_text = export_pooled_summary(data)

    if args.output_dir:
        out = Path(args.output_dir)
        out.mkdir(parents=True, exist_ok=True)
        (out / "forest_data.csv").write_text(csv_data, encoding="utf-8")
        (out / "sroc_data.json").write_text(json.dumps(sroc_data, indent=2, ensure_ascii=False), encoding="utf-8")
        (out / "pooled_summary.md").write_text(summary_text, encoding="utf-8")
        print(f"Files written to {out}/")
    else:
        if args.format in ("csv", "both"):
            print(csv_data)
            if args.format == "both":
                print("\n---\n")
        if args.format in ("json", "both"):
            print(json.dumps(sroc_data, indent=2, ensure_ascii=False))
            if args.format == "both":
                print("\n---\n")
        print(summary_text)

    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
