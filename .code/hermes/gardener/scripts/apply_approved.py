#!/usr/bin/env python3
"""Apply gardener proposals that a person has ticked. No model involved.

Usage: python3 -I scripts/apply_approved.py [vault_root] [--apply]
Default is a dry run. Proposals live in 'AI Summaries/Gardener/Proposals/*.md'.
A proposal is applied only if it contains the line '- [x] Approved'.
Applied proposals move to 'AI Summaries/Gardener/Applied/<date>/'.
A proposal containing '- [x] Rejected' is moved to 'Rejected/<date>/' and recorded (with any 'Why rejected:' line) in
'AI Summaries/Gardener/Decisions.md', which the collect script feeds back to the model.
Writes only: Topics/, Bases/Articles.base, and the Gardener folder."""
import datetime, glob, os, re, shutil, sys

args = [a for a in sys.argv[1:] if not a.startswith("--")]
APPLY = "--apply" in sys.argv
root = os.path.abspath(args[0] if args else ".")
os.chdir(root)
PROP = "AI Summaries/Gardener/Proposals"
DONE = os.path.join("AI Summaries/Gardener/Applied", datetime.date.today().isoformat())
BAD = set('/\\:*?"<>|#^[]&;')
REJ = os.path.join("AI Summaries/Gardener/Rejected", datetime.date.today().isoformat())
DECISIONS = "AI Summaries/Gardener/Decisions.md"
log = []

def front(text):
    m = re.match(r"---\r?\n(.*?)\r?\n---\r?\n?", text, re.S)
    return (m.group(1), m.end()) if m else (None, 0)

def parse(text):
    fm, _ = front(text)
    if fm is None:
        return None
    d, key = {"aliases": []}, None
    for line in fm.splitlines():
        if re.match(r"^\s+-\s+", line) and key == "aliases":
            d["aliases"].append(re.sub(r"^\s+-\s+", "", line).strip().strip('"'))
        else:
            k = re.match(r"^([A-Za-z_]+):\s*(.*)$", line)
            if k:
                key = k.group(1)
                if key != "aliases":
                    d[key] = k.group(2).strip().strip('"')
    return d

def add_aliases(path, new):
    text = open(path, encoding="utf-8").read()
    fm, end = front(text)
    have = parse(text)["aliases"] if fm is not None else []
    new = [a for a in new if a.lower() not in {h.lower() for h in have}]
    if not new:
        return []
    block = "".join(f"  - {a}\n" for a in new)
    if fm is None:
        text = f"---\naliases:\n{block}---\n" + text
    else:
        lines = fm.split("\n")
        idx = next((i for i, l in enumerate(lines) if l.startswith("aliases:")), None)
        if idx is None:
            lines.insert(0, "aliases:")
            idx = 0
        j = idx + 1
        while j < len(lines) and re.match(r"^\s+-\s+", lines[j]):
            j += 1
        lines[j:j] = [f"  - {a}" for a in new]
        text = "---\n" + "\n".join(lines) + "\n---\n" + text[end:]
    open(path, "w", encoding="utf-8", newline="\n").write(text)
    return new

def view(name):
    return (f"  - type: table\n    name: {name}\n    filters:\n      or:\n"
            f"        - file.hasLink(\"Topics/{name}.md\")\n    order:\n      - file.name\n"
            f"      - formula.Domain\n      - author\n      - source\n      - created\n"
            f"    sort:\n      - property: file.name\n        direction: DESC\n")

def new_topic(name, aliases):
    path = f"Topics/{name}.md"
    if os.path.exists(path):
        return f"skipped: Topics/{name}.md already exists"
    names = {os.path.basename(f)[:-3].lower() for f in glob.glob("Topics/*.md")}
    if name.lower() in names:
        return f"skipped: '{name}' collides with an existing note name"
    aliases = [a for a in aliases if a.lower() != name.lower()]
    block = "".join(f"  - {a}\n" for a in aliases)
    stub = f"---\naliases:\n{block}---\n\n# Resources \n\n![[Articles.base#{name}]]\n"
    base = open("Bases/Articles.base", encoding="utf-8").read()
    has_view = re.search(rf"^\s+name:\s*{re.escape(name)}\s*$", base, re.M)
    if APPLY:
        open(path, "w", encoding="utf-8", newline="\n").write(stub)
        if not has_view:
            if not base.endswith("\n"):
                base += "\n"
            open("Bases/Articles.base", "w", encoding="utf-8", newline="\n").write(base + view(name))
    return "created note" + ("" if has_view else " + Articles.base view")

for f in sorted(glob.glob(f"{PROP}/*.md")):
    text = open(f, encoding="utf-8").read()
    approved = re.search(r"^- \[[xX]\] Approved\s*$", text, re.M)
    rejected = re.search(r"^- \[[xX]\] Rejected\s*$", text, re.M)
    if approved and rejected:
        log.append(f"- INVALID (ticked both Approved and Rejected), left in place: {os.path.basename(f)}")
        continue
    if rejected:
        d = parse(text) or {}
        topic, kind = d.get("topic", ""), d.get("kind", "")
        why = re.search(r"^Why rejected:\s*(.+?)\s*$", text, re.M | re.I)
        why = (" | why: " + why.group(1)) if why else ""
        lines = [f"- rejected: {a} -> {topic}{why}" for a in d.get("aliases", [])] if kind == "alias" else [f"- ignore: {a}{why}" for a in d.get("aliases", [])]
        log.append(f"- {os.path.basename(f)}: rejected, recorded {len(lines)} decision(s)")
        if APPLY:
            os.makedirs(os.path.dirname(DECISIONS), exist_ok=True)
            new = not os.path.exists(DECISIONS)
            with open(DECISIONS, "a", encoding="utf-8", newline="\n") as fh:
                if new:
                    fh.write("# Gardener decisions\n\nEdit freely. `rejected: X -> Note | why: reason` means X is not an alias of Note. `ignore: X` means never propose X. `rule: ...` is a general rule the gardener must follow.\n\n")
                fh.write("\n".join(lines) + "\n")
            os.makedirs(REJ, exist_ok=True)
            shutil.move(f, os.path.join(REJ, os.path.basename(f)))
        continue
    if not approved:
        log.append(f"- not ticked: {os.path.basename(f)}")
        continue
    d = parse(text)
    kind, name = (d or {}).get("kind"), (d or {}).get("topic", "")
    if not d or kind not in ("new-topic", "alias") or not name or BAD & set(name):
        log.append(f"- INVALID, left in place: {os.path.basename(f)}")
        continue
    if kind == "alias":
        p = f"Topics/{name}.md"
        if not os.path.exists(p):
            log.append(f"- skipped {os.path.basename(f)}: Topics/{name}.md does not exist")
            continue
        added = add_aliases(p, d["aliases"]) if APPLY else d["aliases"]
        result = f"aliases {'added' if APPLY else 'would add'}: {', '.join(added) or 'none (already present)'}"
    else:
        result = new_topic(name, d["aliases"])
    log.append(f"- {os.path.basename(f)}: {result}")
    if APPLY and not result.startswith("skipped"):
        os.makedirs(DONE, exist_ok=True)
        shutil.move(f, os.path.join(DONE, os.path.basename(f)))

try:
    import yaml
    if APPLY:
        yaml.safe_load(open("Bases/Articles.base", encoding="utf-8"))
        log.append("- Articles.base parses")
except ImportError:
    log.append("- (pyyaml not installed: Articles.base not parse-checked)")
except Exception as e:
    log.append(f"- ERROR: Articles.base no longer parses: {e}")

print(("APPLIED" if APPLY else "DRY RUN") + "\n" + ("\n".join(log) or "- no proposals found"))
