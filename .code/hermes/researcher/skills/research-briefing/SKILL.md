---
name: research-briefing
description: Use when asked to research a question and write a briefing into the Fieldwork vault, including structured handoffs (CONTEXT, QUESTIONS, OUTPUT).
category: research
version: 2.0.0
author: researcher
license: proprietary
metadata:
  hermes:
    tags: [research, briefing, vault]
    related_skills: [fieldwork-vault]
---
# Research briefing

Write a cited research briefing into `AI Summaries/Research/`. The template and every formatting rule live in `AI Summaries/Research/findings_template.md` and in `SOUL.md`. This skill only adds the procedure and the handoff rules. If anything here disagrees with `SOUL.md`, `SOUL.md` wins.

## When to Use
- The request says "research", "brief", "briefing" or "write up".
- The request is a structured handoff with `CONTEXT`, `QUESTIONS` and `OUTPUT` blocks.

For a plain question, answer in chat instead and do not write a file.

## Procedure
1. **Parse the handoff** (if there is one). Pull out `CONTEXT`, `QUESTIONS` and `OUTPUT`. Every item in `QUESTIONS` must be answered or listed under Unresolved Gaps.
2. **Check for an existing briefing.** Search `AI Summaries/Research/` for the same question. If one exists, say so and stop unless asked to update it. Never write a second file on the same question.
3. **Search the vault first.** Run at least two differently worded searches over `Clippings/` and `Topics/`. Rank files by mentions (`rg -ci "<term>" Clippings | sort -t: -k2 -nr`) and read the top ones, including the `Things` section and tables. Do not claim the vault has no data until you have checked.
4. **Research the web** for anything the vault lacks. Prefer official and primary sources. Fetch each page you cite.
5. **Write the file** to the absolute path `/workspace/bw-knowledge-vault/AI Summaries/Research/<Short_Title>.md` (never a relative path), then `ls -l` it to confirm. Use `findings_template.md`: frontmatter (`created`, `type`, `status: draft`, `agent`, `research_question`, `matched_topics`) and the headings Summary, Findings, Uncertainty, Counterevidence, Unresolved Gaps, Sources.
6. **Apply the `OUTPUT` constraints** from the handoff:
   - British English.
   - **Source marking:** end each footnote with `(read in full)`, `(read in part)` or `(not fetched)`.
   - **Quotes:** if requested, quote the exact wording and name the page.
   - **Mandatory closing line:** if the handoff gives one, put it as the last line of the file, verbatim.
7. **Validate** against the `OUTPUT` block and the self-check in `SOUL.md`. Then reply with the file path and a three-line summary.

## Formatting
Plain Markdown only. Do **not** use Obsidian callouts (`> [!info]`), `==highlights==` or backslash-escaped quotes. Do not add Technical Decisions, Issues Encountered or Visual/Browser Findings sections. `matched_topics` are `[[wikilinks]]` to notes that exist in `Topics/`.

## Pitfalls
- **Data vs reporting:** do not treat a change in how Google reports something (for example branded query reclassification in Search Console) as a change in real traffic. Check official statements.
- **Conflicting documentation:** if an API page and a Help page disagree, report both under Uncertainty.
- **Second-hand figures:** say when a number is quoted from another article and was not checked at source.
- **Vault vs web:** label every web-sourced claim as web-sourced; cite vault material by path from the vault root.
- **Missed closing lines:** re-read the `OUTPUT` block before saving.
