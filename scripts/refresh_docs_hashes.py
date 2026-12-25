#!/usr/bin/env python3
"""Refresh only generated README checksums; fail on unrelated content drift."""
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
ALLOWED = {"README.md", "README.zh-CN.md"}

def digest(name):
    p = ROOT / name
    if not p.is_file() or p.is_symlink() or not p.resolve().is_relative_to(ROOT):
        raise SystemExit(f"Unsafe or missing inventory file: {name}")
    return hashlib.sha256(p.read_bytes()).hexdigest()

manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
entries = {}
for line in (ROOT / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
    old, name = line.split("  ", 1)
    if name in entries:
        raise SystemExit(f"Duplicate hash entry: {name}")
    actual = digest(name)
    if name not in ALLOWED and old != actual:
        raise SystemExit(f"Unexpected changed file: {name}")
    entries[name] = actual if name in ALLOWED else old

seen = set()
for row in manifest["files"]:
    name = row["path"]
    if name in seen or name not in entries:
        raise SystemExit(f"Unexpected manifest entry: {name}")
    seen.add(name)
    if name in ALLOWED:
        row["sha256"] = entries[name]
    elif row["sha256"] != entries[name]:
        raise SystemExit(f"Manifest mismatch: {name}")

if seen != set(entries) - {"manifest.json"} or not ALLOWED <= seen:
    raise SystemExit("Manifest and SHA256SUMS path inventories differ")

(ROOT / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
entries["manifest.json"] = digest("manifest.json")
(ROOT / "SHA256SUMS").write_text("".join(f"{value}  {name}\n" for name, value in entries.items()), encoding="utf-8")
print("Refreshed only README hashes and manifest checksum.")
