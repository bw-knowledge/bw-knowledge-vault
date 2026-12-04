# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

---

## What This Repo Is

This is a **knowledge capture pipeline** — not a traditional code project. There is no build system, package.json, or test runner. The "code" is an n8n workflow definition and a set of Obsidian vault files (markdown clippings, topic notes, templates, and a database definition).

**Flow:** Telegram `/clip` + URL → n8n Cloud → Firecrawl scrape → Claude Haiku 4.5 summary → GitHub commit → Obsidian Git pull, and the team reads the result on the website (see Team Website)

**Branding:** the agency now trades as **Fieldwork** (formerly Big Wednesday). Older files, the bot's username (`bwclipper_bot`) and the `bw-knowledge` GitHub account keep the old BW name; leave those as they are.

---

## Repo Structure

```
.code/                        ← automation metadata (not app code)
  Knowledge Hub Capture.json  ← the only copy of the n8n workflow export (an older copy in the repo root was deleted)
  sources.json                ← URL→vault-path index (updated by n8n on each capture)
  capture-log.jsonl           ← JSONL append-log of every capture (one entry per line)

Clippings/Telegram/           ← AI-generated clippings (auto-committed by n8n)
Clippings/Web Clipper/        ← manually saved clippings (Obsidian Web Clipper browser extension)
Topics/                       ← curated topic notes (hand-maintained)
Templates/                    ← Obsidian Templater scripts + the Claude prompt template
Bases/Articles.base           ← Obsidian database definition with domain-extraction formula
.obsidian/                    ← vault config (gitignored plugin state; core + community plugins tracked)
site/                         ← Quartz build for the team website (see Team Website)
wrangler.jsonc                ← Cloudflare Worker config for the website
```

---

## The n8n Workflow

**Workflow ID:** `xo9M1ItRvwkrTRqx` (Knowledge Hub Capture)  
**Workflow definition:** `.code/Knowledge Hub Capture.json`

Node order:
> Telegram Trigger → Session Manager → Route by Action → Extract URL → URL Found? → Immediate Reply → Firecrawl Scrape → GitHub List Topics Capture → Build Anthropic Prompt → Basic LLM Chain (Claude Haiku 4.5) → Build Clipping → Build Filename → Get a File → Resolve Filename → Create a File → **[fan-out]** → Build Success Reply + Build Source Index Update + Build Capture Log Entry → Success Reply / Update Source Index / Append Log Entry

To update the workflow: edit `.code/Knowledge Hub Capture.json` and import it in n8n Cloud, or use the n8n MCP tools available in this session.

**PDF branch (on branch `claude/pdf-prompt-variant`, not yet imported into n8n):** a PDF sent to the bot with the caption `/clip` (optionally followed by the original link and a publisher name) is handled after `Immediate Reply` via `PDF Upload?` → Download PDF → Extract PDF Text → Get PDF Prompt Template (`Templates/URL Interpreter Prompt - PDF.md`) → GitHub List Topics PDF → Build PDF Prompt → PDF LLM Chain → Build PDF Clipping → `Build Filename` (then the normal path). The clipping has `ContentType: "Report"` and no Full Article section (link-only). With no link in the caption, the source index uses a `telegram-file://` pseudo-URL and the frontmatter `source` reads `PDF upload: <filename>`. Scanned PDFs (no text layer) get an error reply.

**Text/Markdown file branch (same branch):** a `.md`, `.markdown` or `.txt` file sent with the caption `/clip` goes `Text File Upload?` → Download Text File → Build Text Clipping → `Build Filename`. If the file already has an `In summary,` section (Web Clipper Interpreter mode output), `Already Summarised?` sends it straight to `Build Filename` and it is saved verbatim (header completed). Otherwise Build Text Clipping feeds the same prompt/LLM nodes as the PDF branch (`Get PDF Prompt Template` picks `Templates/URL Interpreter Prompt.md` for text files), and `Build PDF Clipping` writes the file's own header (missing fields added, `captured_via: "Telegram (file)"`), the AI summary, then the original text under `## Full Article`, into `Clippings/Web Clipper/`. `Build Filename` now takes an optional `folder`, and `Get a file` / `Build Success Reply` use the computed path.

**Pasted-text branch (branch `claude/pasted-text-capture`, not yet imported into n8n):** `/clip` followed by pasted text (20+ characters when there is no link, 200+ when a link is also present) is captured as a post. `lnkd.in` short links are resolved before `Extract URL`: `LinkedIn Short Link?` → `Resolve Short Link` (HTTP Request, redirect not followed) → `Apply Resolved Link` rewrites the link to the Location header. `Extract URL` strips LinkedIn share-tracking query strings before scraping or using it as the source. `Extract URL` sets `isPastedText`; `Pasted Text?` (after `Text File Upload?`) routes to the shared prompt/LLM nodes, with `Templates/URL Interpreter Prompt - Post.md`. The model also returns `Title:` and `Author:` lines, which `Build PDF Clipping` turns into the frontmatter title and author. `ContentType: "Post"`, saved in `Clippings/Telegram/` with the original text under `## Full Post`. HTML entities are decoded and LinkedIn's redirect wrappers removed. Only a link to the post itself (LinkedIn `/posts/`, `/feed/update/`, `/pulse/`, X status, Instagram post/reel, etc.) counts as the source; links inside the post (profiles, companies, short links) stay in the text as mentions. The link given in a follow-up reply always wins. Source is that link, else `Post by <author>`, else `Pasted text`; with no link the source-index key is `pasted-text://<hash>` so the same text is not captured twice. **Follow-up question:** if the pasted text has no link, `Need Source Info?` (after the duplicate check) calls `Save Pending Post`, which stores the text in `Session Manager`'s static data (`sessions[chatId].pending`, 30-minute TTL) and `Ask Source Reply` asks for the author and/or link. The next plain reply is rebuilt by `Session Manager` into a `/clip` message carrying `pastedAuthor` and `followUpDone`, so it re-enters the normal flow; `skip` (or `no`/`none`/`-`) saves it as `Pasted text`. Platform names in the reply (LinkedIn, Instagram, X/Twitter, Threads, Bluesky, TikTok, YouTube, Facebook, Reddit, Substack, Medium, Mastodon, WhatsApp, Slack, newsletter) are recognised and stored as `platform:` frontmatter and a source like `LinkedIn post by Jane Doe`, not as the author; a platform is also inferred from the link's domain. A new `/clip` or `/cancel` drops the pending post. Static data only persists on the active (production) workflow.

**Bot replies** are built in Code nodes and sent by Telegram nodes (HTML parse mode, n8n attribution footer switched off on every Telegram node):
- `Build Success Reply` → "✅ Captured": title, summary, suggested and matched topics, a link to the article's page on the website, and the original article link.
- `Check Source Index` (same URL seen before) and `Resolve Filename` (same filename) → "♻️ Already captured" with the site link.
- Site links use Quartz's slug rules (whitespace → `-`, `&` → `-and-`, `%` → `-percent`, `?` and `#` removed, then `encodeURI`), e.g. `Clippings/Telegram/A & B.md` → `/Clippings/Telegram/A--and--B`. The same helper is pasted into each node, so if the filename sanitiser in `Build Filename` or the site's slugging changes, update all of them.

---

## Team Website

The team read the vault on a read-only site rather than through Git or Obsidian.

- **URL:** https://fieldwork-knowledge-hub.lively-haze-8c82.workers.dev/ (Cloudflare Worker `fieldwork-knowledge-hub`, behind Cloudflare Access with a one-time PIN)
- **Build:** Quartz in `site/`; `bash site/build.sh` writes `site/public` (gitignored). `site/prepare.mjs` copies Topics, Clippings and Attachments and turns Bases embeds into plain article lists. Config is `site/quartz.config.ts`, `site/quartz.layout.ts` and `site/custom.scss`; Quartz is pinned to a commit in `build.sh`.
- **Deploy:** Cloudflare Workers Builds rebuilds on every commit to `main` (including bot captures), so a new capture appears a few minutes later. Branch pushes get preview builds. The Worker name must match `name` in `wrangler.jsonc`.
- **Theme:** follows each visitor's device light/dark setting.
- **If captures stop appearing:** check the n8n GitHub token first (90-day expiry), then the Cloudflare build log.

---

## Clipping Format

**When surveying, summarizing, or counting articles, read both `Clippings/Telegram/` and `Clippings/Web Clipper/`** (and check for stray files directly under `Clippings/`) — glob `Clippings/**` rather than assuming one subfolder is the whole set. The two folders use different capture paths (n8n bot vs. manual browser clipping) but both hold real vault content.

Every file in `Clippings/Telegram/` follows this schema:

```yaml
---
title: "Article Title"
created: YYYY-MM-DD
source: "https://..."
tags:
ContentType: "Article"
captured_via: "Telegram"
captured_at: "ISO 8601 timestamp"
---

In summary, [one declarative sentence].

## Suggested Topics
[1–3 freely proposed topic names]

## Matched Topics
[[Existing vault topics]]

## Headlines
- **Bold headline.** Supporting detail.

## Things
- **People:** ...

---

## Full Article
[Full scraped markdown]
```

---

## Automation Metadata Files

### `.code/sources.json`
A flat JSON object mapping `url → vault_path`. Updated by n8n on each successful capture via the `Build Source Index Update` branch. To manually add/correct an entry, edit this file directly — it's a plain JSON object.

### `.code/capture-log.jsonl`
Append-only JSONL log. One JSON object per line:
```json
{"timestamp":"ISO","chat_id":"...","url":"...","status":"success","vault_path":"..."}
```
**Do not reformat** this file as JSON array — n8n's `Append Log Entry` node reads it as JSONL and appends raw lines. Windows CRLF line endings will cause the append-separator check to fail; always save with LF.

---

## n8n-Specific Gotchas (from live debugging)

- **`Buffer` is not available in n8n expression fields** — only inside Code nodes. Decode/encode in the Code node, pass plain string to `fileContent`.
- **`\\n` in n8n jsCode does not produce a newline at runtime** — use `String.fromCharCode(10)` instead. The JSON→JS escape chain is lossy in n8n's sandbox.
- **GitHub GET file response has multiple shapes** — always handle all four: `json.content` (base64), `json.fileContent` (plain), `json.data` (string), `json.data.content` (base64 nested).
- **Telegram nodes append an n8n attribution footer by default** — set `additionalFields.appendAttribution` to `false` on every Telegram node.
- **`retryOnFail: true` on GitHub append nodes causes duplicate entries** — a SHA conflict on retry writes stale content again. Remove `retryOnFail` from any node that does an append operation.
- **`trimEnd()` before appending** normalises CRLF/trailing whitespace so the separator check is reliable.

---

## Obsidian CLI

Use the `obsidian` CLI as the **default interface for all vault interactions**. It uses the live Obsidian index and works in all environments (Claude Code desktop, web, IDE). MCP tools (`mcp__MCP_DOCKER__obsidian_*`) are an alternative but only available in the Claude Code desktop app — see Desktop Only section below.

**Common commands:**
```
obsidian vault                          # active vault info
obsidian search query=<term> limit=<n> # full-text search → file paths
obsidian search:context query=<term>   # search with matching line context
obsidian backlinks file=<name>         # incoming links (live index)
obsidian links file=<name>             # outgoing links
obsidian read file=<name>              # read file contents
obsidian tags file=<name>              # tags in a file
obsidian append file=<name> content=<text>
obsidian files folder=<path>           # list files in a folder
```

**Link graph traversal:** `obsidian backlinks` (incoming) + `obsidian links` (outgoing) + `obsidian search` (topic entry points) — no vector DB needed.

**Shell escaping gotcha:** When appending multi-line content containing backticks or `[[wikilinks]]`, write to a temp file first — passing inline via shell args causes bash to interpret backticks as command substitution and `[[...]]` as glob patterns.

### Desktop Only (MCP)

When running in Claude Code desktop, `mcp__MCP_DOCKER__obsidian_*` tools are also available and provide equivalent vault access via the Local REST API plugin.

---

## Git Workflow

GitHub is the source of truth. Obsidian Git pulls commits automatically into the local vault.

- Automated captures commit directly to `main` (n8n uses the GitHub API)
- For manual changes: `git push origin HEAD:main` directly is fine for this single-contributor project
- To sync when remote has moved ahead (common after automated captures): `git stash → git rebase origin/main → git stash pop`
- To revert: `git revert HEAD` (new commit) — not `git reset --hard` (rewrites history, causes non-fast-forward push rejections)

**Never commit `.claude/settings.local.json`** — treat it the same as `.env.local`. If it's tracked, remove with `git rm --cached .claude/settings.local.json`.

---

## Topics and Wikilinks

`Topics/` notes are hand-curated. The bot's **Suggested Topics** are Claude's unconstrained proposals; **Matched Topics** cross-reference existing `Topics/` notes. Wikilinks (`[[Topic Name]]`) are currently added manually during reading.

The `Bases/Articles.base` database includes clippings whose `ContentType` is `Article`, `Post` or `Report` (the same list is in `site/prepare.mjs`; add new types in both) and auto-filters them by linked topic using `file.hasLink()` and extracts domains via a regex formula on the `source` field.
