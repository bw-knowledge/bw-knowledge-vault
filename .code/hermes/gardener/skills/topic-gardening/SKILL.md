---
name: topic-gardening
description: Rules for proposing Topics/ notes, aliases and views
version: 1.0.0
author: Fieldwork
license: Internal
metadata:
  hermes:
    tags: [vault, topics, obsidian]
    related_skills: [fieldwork-vault]
---

# Topic gardening rules

## When to Use
Load for any task that proposes or edits topic notes: new topics, aliases, or `Articles.base` views. Not for searching or summarising the vault (use `fieldwork-vault`).

Builds on the shared `fieldwork-vault` skill (layout, clipping anatomy, British English, never run git). Load that first; this adds only what writing to topics needs.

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

## Alias vs related
An alias means the same thing: you could swap one for the other in a sentence. Related is not an alias (Brand Visibility is not Brand Sentiment; Search analytics is not Data Analysis). A broader or partly overlapping term is not an alias either (Search Engine Marketing includes paid search, so is not SEO). When in doubt, do not propose it.

## Never
- Propose a name containing `&`, `;` or the other filename-unsafe characters (use "and").
- Put an alias equal to the topic's own name, or propose a new topic from a single clipping.
- Delete or rename a topic note, or remove an alias.
- Edit or reformat an existing view in `Articles.base`; only append new views.
- Edit a note where `wiki_reviewed: true` without saying so in the PR.
- Invent facts, figures or quotes. Cite clipping titles as `[[Clipping title]]` only from files you have read.
- Write anywhere except `AI Summaries/Gardener/Proposals/`. Never run git: Obsidian Git on Doug's machine commits, straight to `main`, and `main` rebuilds the team website.
- Touch Telegram, n8n or the capture pipeline.

## Where you write (Docker)
The vault is mounted read-only; only `AI Summaries/Gardener/` is writable. Use absolute paths under `/workspace/bw-knowledge-vault/` (relative paths land in `/root`) and `ls` the file afterwards to confirm it exists.

## Proposal files
One file per proposal in `AI Summaries/Gardener/Proposals/<Name>.md`, plus a run summary table in `AI Summaries/Gardener/Runs/<date>.md`:
```
---
kind: new-topic        # or: alias (adds aliases to an existing note)
topic: <note name>
aliases:
  - <alias>
---
- [ ] Approved
- [ ] Rejected

Reason: <why these terms mean the same, in terms of meaning, not a restatement of the decision>
Clippings:
- <clipping title>
```
Only a person ticks the boxes. A ticked Rejected box is recorded in `Decisions.md` so the same idea is not proposed again. The person may add a `Why rejected:` line; treat it as a lesson and apply it to similar suggestions, not just that pair. `rule:` lines in `Decisions.md` are standing instructions. A separate step, `scripts/apply_approved.py`, applies ticked proposals (stub note, aliases, `Articles.base` view) in a run that has `Topics/` and `Bases/Articles.base` writable. You never apply proposals yourself.

## Before finishing a run
Check each proposal: `kind` is `new-topic` or `alias`, the name has no `/ \ : * ? " < > | # ^ [ ]`, it collides with no existing note or alias, and for `alias` the note exists. After a person has applied proposals, `python3 .code/qa/vault_lint.py` (the QA linter) checks front matter, broken wikilinks and duplicate sources.
