#!/usr/bin/env python3
"""Ensure generated display metrics match the reviewed release records."""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
def read(p):
    return json.loads((ROOT / p).read_text(encoding="utf-8"))
values = read("docs/project-docs.json")["values"]
release = read("release_metadata.json")
gold = read("GOLD_SELECTION_REPORT.json")
sources = read("sources.json")
facts = {
    "version": "v" + release["version"],
    "recordCount": f'{release["record_count"]:,}',
    "trainCount": f'{release["split_counts"]["TRAIN"]:,}',
    "validationCount": f'{release["split_counts"]["DEV"]:,}',
    "testCount": f'{release["split_counts"]["TEST"]:,}',
    "reportCount": f'{sources["source_count"]:,}',
    "retainedCount": f'{gold["baseline_rows_retained"]:,}',
    "replacementCount": f'{gold["new_passing_replacements"]:,}',
    "candidateRejected": f'{gold["replacement_proposals_excluded"]:,}',
}
for key, value in facts.items():
    if values.get(key) != value:
        raise SystemExit(f"Documentation release mismatch: {key}")
print("Verified documentation counts against reviewed release.")
