#!/usr/bin/env python3
"""Read-only lint for the Knowledge Hub vault. Prints a Markdown report; never edits files.
Usage: python3 .code/qa/vault_lint.py [vault_root]   (default: current directory)"""
import json, os, re, sys, glob
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode

root = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
os.chdir(root)
SKIP = {".git", "site", "node_modules", ".obsidian", ".claude"}
TYPES = {"Article", "Post", "Report"}
REQUIRED = ["title", "created", "source", "ContentType", "captured_via"]
TRACK = re.compile(r"^(utm_|fbclid|gclid|igshid|mc_|trk|rcm|si$|ref$)", re.I)

def norm_url(u):
    try:
        p = urlsplit(u.strip())
        q = [(k, v) for k, v in parse_qsl(p.query) if not TRACK.match(k)]
        host = p.netloc.lower().removeprefix("www.")
        return urlunsplit((p.scheme.lower(), host, p.path.rstrip("/"), urlencode(q), ""))
    except Exception:
        return u.strip()

def split(text):
    m = re.match(r"---\r?\n(.*?)\r?\n---\r?\n?(.*)", text, re.S)
    if not m:
        return {}, text
    fm = {}
    for line in m.group(1).splitlines():
        k = re.match(r"^([A-Za-z_]+):\s*(.*)$", line)
        if k:
            fm[k.group(1)] = k.group(2).strip().strip('"')
    return fm, m.group(2)

# vault inventory (note names and file names, case-sensitive and folded)
names, files = set(), set()
for d, dirs, fs in os.walk("."):
    dirs[:] = [x for x in dirs if x not in SKIP]
    for f in fs:
        files.add(f)
        if f.endswith(".md"):
            names.add(f[:-3])
folded = {}
for n in names:
    folded.setdefault(n.lower(), []).append(n)

clips = sorted(glob.glob("Clippings/**/*.md", recursive=True))
topics = sorted(glob.glob("Topics/*.md"))
R = {k: [] for k in ["frontmatter", "quotes", "dupes", "index", "links", "info"]}
sources = {}
inbound = set()

for f in clips:
    raw = open(f, encoding="utf-8", errors="replace").read()
    fm, body = split(raw)
    miss = [k for k in REQUIRED if not fm.get(k)]
    if "Telegram" in f and not fm.get("captured_at"):
        miss.append("captured_at")
    if miss:
        R["frontmatter"].append(f"`{f}` missing: {', '.join(miss)}")
    ct = fm.get("ContentType")
    if ct and ct not in TYPES:
        R["frontmatter"].append(f"`{f}` ContentType `{ct}` is not one of {sorted(TYPES)} (hidden from Articles base and site lists)")
    head = body.split("## Full Article")[0].split("## Full Post")[0]
    if '\\"' in head:
        R["quotes"].append(f"`{f}`: escaped quote in summary section")
    if "## Matched Topics" not in body:
        R["info"].append(f"`{f}` has no Matched Topics section")
    if fm.get("source", "").startswith("http"):
        sources.setdefault(norm_url(fm["source"]), []).append(f)
    for m in re.finditer(r"\[\[([^\]|#^]+)", head):
        inbound.add(m.group(1).strip())

for u, fs in sources.items():
    if len(fs) > 1:
        R["dupes"].append(f"{u}\n  " + "\n  ".join(f"`{x}`" for x in fs))

# wikilinks across clippings (summary sections) and topic notes
for f in clips + topics:
    body = split(open(f, encoding="utf-8", errors="replace").read())[1]
    body = body.split("## Full Article")[0].split("## Full Post")[0]
    for m in re.finditer(r"\[\[([^\]|#^]+)", body):
        link = m.group(1).strip()
        base = os.path.basename(link)
        if link.endswith(".base") or base in files or base in names:
            continue
        sug = folded.get(base.lower())
        R["links"].append(f"`[[{link}]]` in `{f}`" + (f" — case mismatch, did you mean `{sug[0]}`?" if sug else ""))
        inbound.add(link)

# .code/sources.json
idx = {}
try:
    idx = json.load(open(".code/sources.json"))
except Exception as e:
    R["index"].append(f"sources.json unreadable: {e}")
paths = set(idx.values())
for u, p in idx.items():
    if not os.path.exists(p):
        R["index"].append(f"index entry points to a missing file: `{p}`")
for f in clips:
    if "Telegram" in f and f not in paths:
        R["index"].append(f"Telegram clipping not in sources.json: `{f}`")

for t in topics:
    n = os.path.basename(t)[:-3]
    if n not in inbound:
        R["info"].append(f"topic `{n}` has no clippings linking to it")

titles = {"frontmatter": "Frontmatter", "quotes": "Escaped quotes", "dupes": "Duplicate sources (Telegram + Web Clipper)",
          "index": "sources.json drift (Web Clipper files are expected to be absent)", "links": "Broken wikilinks",
          "info": "Informational (never auto-fix)"}
print(f"# Vault lint: {len(clips)} clippings, {len(topics)} topics\n")
for k, t in titles.items():
    print(f"## {t}: {len(R[k])}")
    for line in R[k]:
        print(f"- {line}")
    print()
