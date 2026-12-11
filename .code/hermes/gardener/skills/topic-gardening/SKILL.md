---
name: topic-gardening
description: Rules for creating and editing Topics/ notes and Articles.base views. Load after fieldwork-vault, before any topic work.
---

# Topic gardening rules

Builds on the shared `fieldwork-vault` skill (layout, clipping anatomy, British English, PR-only). Load that first; this adds only what writing to topics needs.

## Layout
- `Clippings/Telegram/` and `Clippings/Web Clipper/`: captured articles. **Never write here.** Read both.
- `Topics/`: one note per topic. The only place topic work happens.
- `Bases/Articles.base`: one table view per topic, filtered by `file.hasLink("Topics/<Name>.md")`.
- `.code/`, `Templates/`, `site/`, `CLAUDE.md`: off limits.

## Clipping format (read-only)
Front matter (`title`, `created`, `source`, `ContentType`, `captured_via`), then `In summary,` sentence, `## Suggested Topics` (free text, comma-separated), `## Matched Topics` (wikilinks to existing topics), `## Headlines`, `## Things`, `## Full Article`.
Suggested Topics are unconstrained guesses. Matched Topics are the links that feed topic pages.

## Topic note format
Stub (most notes):
```
---
aliases:
  - <Alias>
---

# Resources 

![[Articles.base#<Exact Note Name>]]
```
Synthesised "wiki draft" notes add `wiki_status: draft`, `wiki_reviewed: false`, `wiki_updated: <date>` and a review banner. Only a human sets `wiki_reviewed: true`.

## New topic checklist (all three, or none)
1. `Topics/<Name>.md` as a stub, with real aliases (plural, abbreviation, common alternative name).
2. A new view in `Bases/Articles.base` named exactly `<Name>`, copied from an existing view such as Chunking, with `file.hasLink("Topics/<Name>.md")`.
3. Check the name does not collide with an existing note or alias (case-insensitive).

## Never
- Delete or rename a topic note, or remove an alias.
- Edit or reformat an existing view in `Articles.base`; only append new views.
- Edit a note where `wiki_reviewed: true` without saying so in the PR.
- Invent facts, figures or quotes. Cite clipping titles as `[[Clipping title]]` only from files you have read.
- Push to `main`. Work on branch `gardener/<YYYY-MM-DD>` and open a PR. `main` rebuilds the team website.
- Touch Telegram, n8n or the capture pipeline.

## Before opening a PR
Run `python3 .code/qa/vault_lint.py` (the QA agent's linter) and paste its output in the PR; it covers front matter, broken wikilinks and duplicate sources. It does not check `Articles.base`, so also confirm yourself: front matter parses, no alias removed, every `[[link]]` resolves to a file or alias, `Articles.base` parses and has one view per topic note touched, no file outside `Topics/` and `Bases/Articles.base` changed.
