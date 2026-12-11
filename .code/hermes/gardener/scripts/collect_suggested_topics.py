#!/usr/bin/env python3
"""Step 1 of the gardener: list every Suggested Topic, cleaned and de-duplicated. Read-only.
Usage: python3 .code/hermes/gardener/scripts/collect_suggested_topics.py [vault_root]
Prints JSON: {"existing", "rejected_by_a_person", "rules_from_a_person": {note: [aliases]}, "suggested": {topic: [clipping titles]}}"""
import glob, json, os, re, sys

root = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
os.chdir(root)

existing = {}
for f in sorted(glob.glob("Topics/*.md")):
    t = open(f, encoding="utf-8", errors="replace").read()
    m = re.match(r"---\r?\n(.*?)\r?\n---", t, re.S)
    existing[os.path.basename(f)[:-3]] = re.findall(r"^\s+-\s+(.+?)\s*$", m.group(1), re.M) if m else []
known = {n.lower() for n in existing} | {a.lower() for al in existing.values() for a in al}

rejected, ignore, rules = [], set(), []
if os.path.exists("AI Summaries/Gardener/Decisions.md"):
    for line in open("AI Summaries/Gardener/Decisions.md", encoding="utf-8"):
        m = re.match(r"^- rejected:\s*(.+?)\s*->\s*(.+?)\s*(?:\|\s*why:\s*(.+?))?\s*$", line)
        if m:
            rejected.append({"suggestion": m.group(1), "not_an_alias_of": m.group(2), "why": m.group(3) or ""})
        m = re.match(r"^- ignore:\s*(.+?)\s*(?:\|\s*why:.*)?$", line)
        if m:
            ignore.add(m.group(1).lower())
        m = re.match(r"^- rule:\s*(.+?)\s*$", line)
        if m:
            rules.append(m.group(1))

suggested = {}
for f in sorted(glob.glob("Clippings/**/*.md", recursive=True)):
    t = open(f, encoding="utf-8", errors="replace").read()
    m = re.search(r"## Suggested Topics\s*\n+(.+)", t)
    if not m:
        continue
    title = (re.search(r'^title:\s*"?(.*?)"?\s*$', t, re.M) or [None, os.path.basename(f)])[1]
    for raw in m.group(1).split(","):
        s = re.sub(r"\[\[|\]\]", "", raw).split("|")[-1].strip()
        if s and s.lower() not in known and s.lower() not in ignore:
            suggested.setdefault(s.lower(), {"name": s, "clippings": []})["clippings"].append(title)

print(json.dumps({"existing": existing, "rejected_by_a_person": rejected, "rules_from_a_person": rules,
                  "suggested": {v["name"]: v["clippings"] for v in suggested.values()}}, indent=1))
