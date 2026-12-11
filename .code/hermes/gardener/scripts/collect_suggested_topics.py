#!/usr/bin/env python3
"""Step 1 of the gardener: list every Suggested Topic, cleaned and de-duplicated. Read-only.
Usage: python3 .code/hermes/gardener/scripts/collect_suggested_topics.py [vault_root]
Prints JSON: {"existing": {note: [aliases]}, "suggested": {topic: [clipping titles]}}"""
import glob, json, os, re, sys

root = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
os.chdir(root)

existing = {}
for f in sorted(glob.glob("Topics/*.md")):
    t = open(f, encoding="utf-8", errors="replace").read()
    m = re.match(r"---\r?\n(.*?)\r?\n---", t, re.S)
    existing[os.path.basename(f)[:-3]] = re.findall(r"^\s+-\s+(.+?)\s*$", m.group(1), re.M) if m else []
known = {n.lower() for n in existing} | {a.lower() for al in existing.values() for a in al}

suggested = {}
for f in sorted(glob.glob("Clippings/**/*.md", recursive=True)):
    t = open(f, encoding="utf-8", errors="replace").read()
    m = re.search(r"## Suggested Topics\s*\n+(.+)", t)
    if not m:
        continue
    title = (re.search(r'^title:\s*"?(.*?)"?\s*$', t, re.M) or [None, os.path.basename(f)])[1]
    for raw in m.group(1).split(","):
        s = re.sub(r"\[\[|\]\]", "", raw).split("|")[-1].strip()
        if s and s.lower() not in known:
            suggested.setdefault(s.lower(), {"name": s, "clippings": []})["clippings"].append(title)

print(json.dumps({"existing": existing,
                  "suggested": {v["name"]: v["clippings"] for v in suggested.values()}}, indent=1))
