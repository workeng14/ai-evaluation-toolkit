#!/usr/bin/env python3
"""
Run evaluation on a JSON or CSV file. Scores each row and prints/saves a report.

Usage:
  python evaluate.py sample_data/sample.json
  python evaluate.py sample_data/sample.csv -o report.txt
"""

import argparse
import sys
from pathlib import Path

# So we can run from project root without installing
sys.path.insert(0, str(Path(__file__).resolve().parent))

from src.loaders import load
from src.report import print_summary, save_report, summarize
from src.rubrics import score_row


def main() -> None:
    parser = argparse.ArgumentParser(description="Evaluate model outputs from a JSON or CSV file.")
    parser.add_argument("input", help="Path to .json or .csv with prompt, output, and optional expected")
    parser.add_argument("-o", "--output", default="evaluation_report.txt", help="Report file path")
    args = parser.parse_args()

    try:
        rows = load(args.input)
    except FileNotFoundError as e:
        print(e, file=sys.stderr)
        sys.exit(1)
    except ValueError as e:
        print(e, file=sys.stderr)
        sys.exit(1)

    if not rows:
        print("No rows found in input.", file=sys.stderr)
        sys.exit(1)

    # Ensure we have expected keys (normalize keys to lowercase for CSV sometimes having different casing)
    for row in rows:
        for key in list(row):
            if key.lower() != key:
                row[key.lower()] = row[key]

    scored = [score_row(r) for r in rows]
    summary = summarize(scored)
    print_summary(summary)
    save_report(scored, summary, args.output)
    print(f"Report saved to {args.output}")


if __name__ == "__main__":
    main()
