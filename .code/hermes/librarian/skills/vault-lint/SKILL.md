---
name: vault-lint
description: Weekly vault QA run: lint script, report to AI Summaries/Librarian
version: 1.0.0
author: Fieldwork
license: Internal
metadata:
  hermes:
    tags: [vault, qa, lint]
    related_skills: [fieldwork-vault]
---

# Vault lint (Librarian)

## When to Use
Load for the weekly QA run, or when asked to check vault quality. Not for searching the vault (`fieldwork-vault`) or topic work (`topic-gardening`).

Builds on `fieldwork-vault`. You check and report. You never edit clippings, topics or any other vault file.

## Run
1. Inside the container the vault is `/workspace/bw-knowledge-vault`. Run `python3 /workspace/bw-knowledge-vault/.code/hermes/librarian/scripts/vault_lint.py /workspace/bw-knowledge-vault`. It is read-only and prints a Markdown report. Do not re-check by reading files.
2. Read `/workspace/bw-knowledge-vault/AI Summaries/Librarian/last-lint.md` if it exists. If the new output is identical, say "no changes since last run" and stop.
3. Write the full output to `/workspace/bw-knowledge-vault/AI Summaries/Librarian/YYYY-MM-DD.md` and copy it to `last-lint.md`. Use absolute paths (relative paths resolve to `/root` and are lost) and `ls -l` to confirm.
4. Reply with a short summary in British English: the headline counts first ("5 clippings missing frontmatter, 16 broken links"), then the items that need a person, most important first. Frontmatter problems rank highest, because a missing `ContentType` hides the article from the site's lists. Quote paths exactly.

## Checks (all done by the script)
Frontmatter, escaped quotes, duplicate sources across both clipping folders, `.code/sources.json` drift (Web Clipper files are expected to be absent from it), broken wikilinks (case mismatches are named), and informational items (no Matched Topics, topics with no clippings).

## Judgement items
Broken links with no case match: suggest the nearest existing topic, or say a new topic note may be wanted. Never decide. Informational items go in a short list at the end.

## Never
Edit any vault file other than your own report in `AI Summaries/Librarian/`; run git; create topics; guess a `ContentType`; touch `.code/`. Fixes are made by a person (Obsidian), not by this agent.

## Git
Agents never run git. Obsidian Git on the host pulls the vault and commits the report.
