---
name: fieldwork-vault
description: Fieldwork vault layout, clipping format and writing rules
version: 1.0.0
author: Fieldwork
license: Internal
metadata:
  hermes:
    tags: [vault, obsidian, fieldwork]
    related_skills: [topic-gardening, research-briefing]
---
# Fieldwork vault conventions

## When to Use
Load for any task that reads or searches the Fieldwork vault: questions, summaries, briefings, or topic housekeeping.

## Layout
- `Clippings/Telegram/` and `Clippings/Web Clipper/`: captured articles. Search both.
- `Topics/`: hand-curated topic notes. Link to them with `[[Topic Name]]`.
- `AI Summaries/Research/`: agent research briefings (`findings_template.md`).
- `Bases/`: Obsidian database definitions (e.g. `Articles.base`). `Templates/`, `.code/`, `site/`: templates, automation and the team site. All read-only.

## Clipping anatomy
Frontmatter (`title`, `created`, `source`, `ContentType`, `captured_via`), then `In summary`, `Suggested Topics`, `Matched Topics`, `Headlines`, `Things`, and `Full Article` (or `Full Post`). Read the summary and headlines first; open the full text only to verify.

## Searching
1. `rg -il "<term>" Clippings Topics "AI Summaries"` to find candidates.
2. `rg -n "<term>" <file>` for context, then read the summary block.
3. Try synonyms (e.g. GEO / AEO / LLM visibility / AI search).

## Writing files
Inside the container the vault is at `/workspace/bw-knowledge-vault`. Write only to the one writable folder your task or loaded skill names (e.g. briefings go to `/workspace/bw-knowledge-vault/AI Summaries/Research/`, Librarian reports to `/workspace/bw-knowledge-vault/AI Summaries/Librarian/`), always by absolute path; relative paths resolve to `/root` and are lost. Confirm with `ls -l` after writing.

## Style
British English. State facts plainly. Cite by title and author, plus the path for vault sources. Say when something is not in the vault.

## Git
Agents never run git. Obsidian Git on the host commits and pushes whatever the agent writes. (An agent that is later given a writable `.git` must push with `git push -u origin <branch>` and never push to `main`, which rebuilds the team site.)
