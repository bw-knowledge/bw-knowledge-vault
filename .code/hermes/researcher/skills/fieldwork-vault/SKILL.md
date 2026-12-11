---
name: fieldwork-vault
description: Conventions for the Fieldwork Knowledge Hub vault. Load for any vault search, summary or briefing.
---
# Fieldwork vault conventions

## Layout
- `Clippings/Telegram/` and `Clippings/Web Clipper/`: captured articles. Search both.
- `Topics/`: hand-curated topic notes. Link to them with `[[Topic Name]]`.
- `AI Summaries/Research/`: agent research briefings (`findings_template.md`).
- `Templates/`, `Bases/`, `.code/`, `site/`: automation and site. Read-only.

## Clipping anatomy
Frontmatter (`title`, `created`, `source`, `ContentType`, `captured_via`), then `In summary`, `Suggested Topics`, `Matched Topics`, `Headlines`, `Things`, and `Full Article` (or `Full Post`). Read the summary and headlines first; open the full text only to verify.

## Searching
1. `rg -il "<term>" Clippings Topics "AI Summaries"` to find candidates.
2. `rg -n "<term>" <file>` for context, then read the summary block.
3. Try synonyms (e.g. GEO / AEO / LLM visibility / AI search).

## Style
British English. State facts plainly. Cite by title and author, plus the path for vault sources. Say when something is not in the vault.

## Git
Branch, commit, open a PR. Never push to `main`: it rebuilds the team site.
