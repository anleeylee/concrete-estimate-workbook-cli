"""Regenerate the derived companion data; source-listed tables remain unchanged."""
"""Source registry tables are maintained with their URLs and verification dates.
Use the package tests and cost_model_test_cases.csv to reproduce the arithmetic.
This script validates that every registry row retains a source URL and scope.
"""
import csv
from pathlib import Path
p=Path(__file__).resolve().parents[1]/"data"/"parameter_registry.csv"
with p.open(newline="",encoding="utf-8") as f: rows=list(csv.DictReader(f))
assert all(r["source_url"] and r["scope"] and r["provenance_tier"] for r in rows)
print(f"Validated {len(rows)} parameter rows; edit source-listed values only with a documented source update.")
