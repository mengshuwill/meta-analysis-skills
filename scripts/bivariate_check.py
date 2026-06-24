#!/usr/bin/env python3
"""Validate 2x2 contingency tables for bivariate model meta-analysis.

Checks for: zero cells (continuity correction needed), impossible values,
extreme prevalence differences, and studies that cannot contribute to analysis.
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path
from typing import Any


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Validate 2x2 tables for bivariate model meta-analysis."
    )
    parser.add_argument("input", help="CSV or JSON file containing 2x2 tables.")
    parser.add_argument("--format", choices=["csv", "json"], default="csv",
                        help="Input format (default: csv).")
    parser.add_argument("--tp-col", default="TP", help="True Positive column name (CSV).")
    parser.add_argument("--fp-col", default="FP", help="False Positive column name (CSV).")
    parser.add_argument("--fn-col", default="FN", help="False Negative column name (CSV).")
    parser.add_argument("--tn-col", default="TN", help="True Negative column name (CSV).")
    parser.add_argument("--study-col", default="study", help="Study label column name (CSV).")
    parser.add_argument("--continuity", type=float, default=0.5,
                        help="Continuity correction value (default: 0.5).")
    parser.add_argument("--json", action="store_true", help="Output as JSON.")
    return parser.parse_args(argv)


def validate_study(
    study: str, tp: float, fp: float, fn: float, tn: float, continuity: float
) -> dict[str, Any]:
    flags: list[dict[str, str]] = []
    n_patients = tp + fp + fn + tn
    n_diseased = tp + fn
    n_nondiseased = fp + tn

    if n_patients <= 0:
        flags.append({"severity": "error", "issue": "zero_total",
                       "detail": f"Total patients is {int(n_patients)}."})
        return {"study": study, "flags": flags, "valid": False}

    if n_diseased <= 0:
        flags.append({"severity": "error", "issue": "zero_diseased",
                       "detail": "No diseased patients. Sensitivity cannot be computed."})

    if n_nondiseased <= 0:
        flags.append({"severity": "error", "issue": "zero_nondiseased",
                       "detail": "No non-diseased patients. Specificity cannot be computed."})

    zero_cells = []
    if tp == 0:
        zero_cells.append("TP")
    if fp == 0:
        zero_cells.append("FP")
    if fn == 0:
        zero_cells.append("FN")
    if tn == 0:
        zero_cells.append("TN")

    if zero_cells:
        flags.append({
            "severity": "warning",
            "issue": "zero_cells",
            "detail": f"Zero cells: {', '.join(zero_cells)}. Apply continuity correction ({continuity}).",
        })

    # Check for impossible values (sensitivity or specificity = 1.0 with zero cells)
    se = tp / n_diseased if n_diseased > 0 else None
    sp = tn / n_nondiseased if n_nondiseased > 0 else None

    if se is not None and se == 1.0 and fn != 0:
        flags.append({"severity": "warning", "issue": "impossible_se",
                       "detail": "Sensitivity = 1.0 but FN != 0. Check extraction."})
    if sp is not None and sp == 1.0 and fp != 0:
        flags.append({"severity": "warning", "issue": "impossible_sp",
                       "detail": "Specificity = 1.0 but FP != 0. Check extraction."})

    # Prevalence check
    prevalence = n_diseased / n_patients if n_patients > 0 else None
    if prevalence is not None:
        if prevalence < 0.05:
            flags.append({"severity": "info", "issue": "low_prevalence",
                           "detail": f"Prevalence is {prevalence:.3f}. May affect model stability."})
        if prevalence > 0.95:
            flags.append({"severity": "info", "issue": "high_prevalence",
                           "detail": f"Prevalence is {prevalence:.3f}. May affect model stability."})

    return {
        "study": study,
        "tp": int(tp), "fp": int(fp), "fn": int(fn), "tn": int(tn),
        "n": int(n_patients),
        "sensitivity": round(se, 4) if se is not None else None,
        "specificity": round(sp, 4) if sp is not None else None,
        "prevalence": round(prevalence, 4) if prevalence is not None else None,
        "zero_cells": zero_cells,
        "flags": flags,
        "valid": len([f for f in flags if f["severity"] == "error"]) == 0,
    }


def main(argv: list[str]) -> int:
    args = parse_args(argv)
    path = Path(args.input)

    if args.format == "json":
        studies_raw = json.loads(path.read_text(encoding="utf-8-sig"))
        if not isinstance(studies_raw, list):
            print("JSON input must be a list of study objects.", file=sys.stderr)
            return 2
        rows = studies_raw
    else:
        rows = list(csv.DictReader(path.open(newline="", encoding="utf-8-sig")))

    if not rows:
        print("No studies found.", file=sys.stderr)
        return 2

    results = []
    for row in rows:
        study = str(row.get(args.study_col, row.get("study", f"study_{len(results)+1}")))
        try:
            tp = float(row.get(args.tp_col, row.get("TP", 0)))
            fp = float(row.get(args.fp_col, row.get("FP", 0)))
            fn = float(row.get(args.fn_col, row.get("FN", 0)))
            tn = float(row.get(args.tn_col, row.get("TN", 0)))
        except (ValueError, TypeError):
            results.append({"study": study, "flags": [{"severity": "error",
                           "issue": "parse_error", "detail": "Could not parse numeric values."}],
                           "valid": False})
            continue
        results.append(validate_study(study, tp, fp, fn, tn, args.continuity))

    # Summary
    n_total = len(results)
    n_valid = sum(1 for r in results if r["valid"])
    n_zero_cells = sum(1 for r in results if r.get("zero_cells"))
    n_errors = sum(1 for r in results if any(f["severity"] == "error" for f in r["flags"]))

    if args.json:
        output = {
            "summary": {"total": n_total, "valid": n_valid, "zero_cell_studies": n_zero_cells,
                        "error_studies": n_errors},
            "continuity_correction": args.continuity,
            "studies": results,
        }
        print(json.dumps(output, indent=2, ensure_ascii=False))
    else:
        print("# 2x2 Table Validation Report")
        print("")
        print(f"- Total studies: {n_total}")
        print(f"- Valid (no errors): {n_valid}")
        print(f"- Studies with zero cells: {n_zero_cells}")
        print(f"- Studies with errors: {n_errors}")
        print(f"- Continuity correction: {args.continuity}")
        print("")
        print("| Study | TP | FP | FN | TN | N | Se | Sp | Prevalence | Zero cells | Status |")
        print("|---|---|---|---|---|---|---|---|---|---|---|")
        for r in results:
            se_str = f"{r['sensitivity']:.4f}" if r.get("sensitivity") is not None else "N/A"
            sp_str = f"{r['specificity']:.4f}" if r.get("specificity") is not None else "N/A"
            prev_str = f"{r['prevalence']:.4f}" if r.get("prevalence") is not None else "N/A"
            zc = ", ".join(r["zero_cells"]) if r.get("zero_cells") else "-"
            status = "OK" if r["valid"] else "ERROR"
            print(f"| {r['study']} | {r.get('tp','?')} | {r.get('fp','?')} | "
                  f"{r.get('fn','?')} | {r.get('tn','?')} | {r.get('n','?')} | "
                  f"{se_str} | {sp_str} | {prev_str} | {zc} | {status} |")
        print("")
        if any(f for r in results for f in r["flags"]):
            print("## Flags")
            print("")
            for r in results:
                for f in r["flags"]:
                    print(f"- **{r['study']}** [{f['severity']}] {f['issue']}: {f['detail']}")

    return 0 if n_errors == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
