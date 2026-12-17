#!/usr/bin/env python3
"""Print the module tree of a Make.com blueprint (ids, apps, route filters).

Usage: python3 scripts/describe.py [blueprint/xpa-sales-validation.blueprint.json]
"""
import json, sys

def walk(flow, depth=0):
    for m in flow:
        f = (m.get("filter") or {}).get("name")
        print("  " * depth + f"[{m['id']}] {m['module']}" + (f"   (filter: {f})" if f else ""))
        for r in m.get("routes") or []:
            walk(r.get("flow", []), depth + 1)

bp = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "blueprint/xpa-sales-validation.blueprint.json"))
print(bp.get("name"))
walk(bp["flow"])
