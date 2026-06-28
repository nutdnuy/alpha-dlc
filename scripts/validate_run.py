#!/usr/bin/env python3
"""Validate the minimal Alpha-DLC run artifact structure."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path
import sys


REQUIRED_FILES = [
    "00-charter.md",
    "01-source-log.md",
    "02-research-card.md",
    "03-candidate-pack.csv",
    "04-static-validation.md",
    "05-simulation-results.csv",
    "06-diagnostics.md",
    "07-repair-log.md",
    "08-portfolio-review.md",
    "09-decision-record.md",
    "registry-update.csv",
    "failure-memory.md",
]

REQUIRED_CSV_HEADERS = {
    "03-candidate-pack.csv": [
        "candidate_id",
        "hypothesis_id",
        "source_id",
        "candidate_type",
        "expression_or_code_path",
        "settings",
        "intended_test",
        "expected_failure_modes",
        "status",
    ],
    "05-simulation-results.csv": [
        "candidate_id",
        "run_id",
        "status",
        "primary_metric",
        "secondary_metric",
        "turnover",
        "drawdown",
        "failed_checks",
        "result_bucket",
        "notes",
    ],
    "registry-update.csv": [
        "candidate_id",
        "status",
        "source_id",
        "hypothesis_id",
        "final_expression_or_code_path",
        "settings",
        "last_result_bucket",
        "decision",
        "next_action",
        "last_updated",
    ],
}


def read_header(path: Path) -> list[str]:
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.reader(handle)
        return next(reader, [])


def validate(run_dir: Path) -> list[str]:
    errors: list[str] = []
    if not run_dir.exists():
        return [f"Run directory does not exist: {run_dir}"]
    if not run_dir.is_dir():
        return [f"Run path is not a directory: {run_dir}"]

    for filename in REQUIRED_FILES:
        path = run_dir / filename
        if not path.exists():
            errors.append(f"Missing required file: {filename}")
        elif path.stat().st_size == 0:
            errors.append(f"Required file is empty: {filename}")

    for filename, required_header in REQUIRED_CSV_HEADERS.items():
        path = run_dir / filename
        if not path.exists():
            continue
        header = read_header(path)
        if header != required_header:
            errors.append(
                f"{filename} header mismatch:\n"
                f"  expected: {','.join(required_header)}\n"
                f"  actual:   {','.join(header)}"
            )

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run_dir", type=Path, help="Path to alpha-dlc-docs run directory")
    args = parser.parse_args()

    errors = validate(args.run_dir)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1

    print(f"OK: {args.run_dir} is a valid Alpha-DLC run folder")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

