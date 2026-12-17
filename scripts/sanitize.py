#!/usr/bin/env python3
"""Make a Make.com blueprint safe to commit.

Usage: python3 scripts/sanitize.py path/to/exported.blueprint.json [blueprint/xpa-sales-validation.blueprint.json]

Replaces account-specific values with placeholders and pretty-prints the result,
so diffs between exports stay readable. Real IDs come from scripts/sanitize.local.json.
"""
import json, re, sys

import os

# Real IDs live in scripts/sanitize.local.json (git-ignored), e.g.
#   {"YOUR_SPREADSHEET_ID": "1abc...", "YOUR_GHL_LOCATION_ID": "xyz..."}
LOCAL = os.path.join(os.path.dirname(__file__), "sanitize.local.json")
PLACEHOLDERS = [(r"[\w.+-]+@[\w-]+\.[\w.]+", "you@example.com")]
if os.path.exists(LOCAL):
    PLACEHOLDERS = [(re.escape(v), k) for k, v in json.load(open(LOCAL)).items()] + PLACEHOLDERS
else:
    print("note: scripts/sanitize.local.json not found, only emails will be replaced")

def main(src, dst):
    text = open(src, encoding="utf-8").read()
    for pat, rep in PLACEHOLDERS:
        text = re.sub(pat, rep, text)
    data = json.loads(text)
    with open(dst, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.write("\n")
    leftovers = re.findall(r"(?i)(bearer\s+\w+|sk-[\w-]{10,}|api[_-]?key\"\s*:\s*\"[^\"]+)", text)
    print(f"wrote {dst}" + (f"  ⚠ check these: {leftovers}" if leftovers else ""))

if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "blueprint/xpa-sales-validation.blueprint.json")
