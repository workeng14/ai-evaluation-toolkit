"""
Load prompts and model outputs from JSON or CSV.
Expects: prompt, output, and optionally expected (for accuracy).
"""

import csv
import json
from pathlib import Path


def load_json(path: str) -> list[dict]:
    """Load rows from a JSON file. Expects a list of objects."""
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, list):
        data = [data]
    return data


def load_csv(path: str) -> list[dict]:
    """Load rows from CSV. First row = headers. Need columns: prompt, output (expected optional)."""
    rows = []
    with open(path, encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append(row)
    return rows


def load(path: str) -> list[dict]:
    """Auto-detect format from extension and load."""
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(f"File not found: {path}")
    suffix = p.suffix.lower()
    if suffix == ".json":
        return load_json(path)
    if suffix == ".csv":
        return load_csv(path)
    raise ValueError(f"Unsupported format: {suffix}. Use .json or .csv")
