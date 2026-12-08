// Prepares a Quartz content folder from the vault.
// Usage: node prepare.mjs <vaultDir> <contentDir> <quartzDir>
// - copies Topics, Clippings and Attachments (skips Templates, .obsidian, .code)
// - publishes the two team Bases with their saved views
// - writes a home page
import fs from "node:fs"
import path from "node:path"
import { createRequire } from "node:module"

const [vault, content, quartz] = process.argv.slice(2)
const require = createRequire(path.join(quartz, "package.json"))
const yaml = require("js-yaml")

fs.rmSync(content, { recursive: true, force: true })
fs.mkdirSync(content, { recursive: true })
for (const dir of ["Topics", "Clippings", "Attachments"]) {
  if (fs.existsSync(path.join(vault, dir)))
    fs.cpSync(path.join(vault, dir), path.join(content, dir), { recursive: true })
}

const walk = (d) =>
  fs.readdirSync(d, { withFileTypes: true }).flatMap((e) =>
    e.isDirectory() ? walk(path.join(d, e.name)) : [path.join(d, e.name)],
  )

// --- read clippings ---
const frontmatter = (text) => {
  const m = text.match(/^---\r?\n([\s\S]*?)\r?\n---/)
  if (!m) return {}
  try {
    return yaml.load(m[1]) ?? {}
  } catch {
    return {}
  }
}

// Surface Topic aliases on the website while keeping the vault files unchanged.
const escapeHtml = (value) =>
  String(value)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#39;")
for (const f of walk(path.join(content, "Topics")).filter((f) => f.endsWith(".md"))) {
  const text = fs.readFileSync(f, "utf8")
  const fm = frontmatter(text)
  const pageName = path.basename(f, ".md").toLowerCase()
  const aliases = Array.isArray(fm.aliases)
    ? [...new Set(fm.aliases.map((alias) => String(alias).trim()).filter(Boolean))]
        .filter((alias) => alias.toLowerCase() !== pageName)
    : []
  const frontmatterBlock = text.match(/^---\r?\n[\s\S]*?\r?\n---\r?\n/)
  if (!aliases.length || !frontmatterBlock) continue
  const aliasLine = `<p class="topic-aliases"><strong>Also known as:</strong> ${aliases.map(escapeHtml).join(" · ")}</p>`
  fs.writeFileSync(f, text.replace(frontmatterBlock[0], `${frontmatterBlock[0]}\n${aliasLine}\n\n`))
}

// Surface the clipping source on the website while leaving the vault copy unchanged.
for (const f of walk(path.join(content, "Clippings")).filter((f) => f.endsWith(".md"))) {
  const text = fs.readFileSync(f, "utf8")
  const fm = frontmatter(text)
  if (!["Article", "Post", "Report"].includes(fm.ContentType)) continue
  const source = String(fm.source ?? "").trim()
  let sourceUrl
  try {
    sourceUrl = new URL(source)
  } catch {
    continue
  }
  if (!["http:", "https:"].includes(sourceUrl.protocol)) continue
  const frontmatterBlock = text.match(/^---\r?\n[\s\S]*?\r?\n---\r?\n/)
  if (!frontmatterBlock) continue
  const host = sourceUrl.hostname.replace(/^www\./, "")
  const sourceLine = `<p class="article-source"><strong>Source:</strong> <a href="${escapeHtml(sourceUrl.href)}" target="_blank" rel="noopener noreferrer">${escapeHtml(host)}</a></p>`
  fs.writeFileSync(f, text.replace(frontmatterBlock[0], `${frontmatterBlock[0]}\n${sourceLine}\n\n`))
}

const clippings = walk(path.join(content, "Clippings"))
  .filter((f) => f.endsWith(".md"))
  .map((f) => {
    const text = fs.readFileSync(f, "utf8")
    const fm = frontmatter(text)
    const rel = path.relative(content, f).split(path.sep).join("/").replace(/\.md$/, "")
    let domain = ""
    try {
      domain = new URL(String(fm.source)).hostname.replace(/^www\./, "")
    } catch {}
    if (!domain) domain = "file upload"
    const created = fm.created instanceof Date ? fm.created.toISOString().slice(0, 10) : String(fm.created ?? "")
    const links = [...text.matchAll(/\[\[([^\]|#]+)/g)].map((m) => m[1].trim().toLowerCase())
    return { rel, title: String(fm.title ?? path.basename(rel)), created, domain, article: ["Article", "Post", "Report"].includes(fm.ContentType), links: new Set(links) }
  })
  .filter((c) => c.article)
  .sort((a, b) => b.created.localeCompare(a.created))

const listFor = (items) =>
  items.length
    ? items.map((c) => `- [[${c.rel}|${c.title.replace(/[|\]\[]/g, " ")}]] — ${c.domain || "unknown source"}, ${c.created}`).join("\n")
    : "_No articles yet._"

// Let BasesPage render the same saved views used by Obsidian.
fs.mkdirSync(path.join(content, "Bases"), { recursive: true })
const baseDir = path.join(content, "Bases")
fs.copyFileSync(path.join(vault, "Bases", "Topics.base"), path.join(baseDir, "Topics.base"))
const articlesBase = yaml.load(fs.readFileSync(path.join(vault, "Bases", "Articles.base"), "utf8"))
const allArticles = articlesBase.views.find(view => view.name === "Table")
allArticles.order = ["file.name", "formula.Domain", "created"]
allArticles.sort = [{ property: "created", direction: "DESC" }, { property: "file.name", direction: "ASC" }]
delete allArticles.columnSize
articlesBase.properties = {
  ...articlesBase.properties,
  "file.name": { displayName: "Article" },
  "formula.Domain": { displayName: "Source" },
  created: { displayName: "Captured" },
}
fs.writeFileSync(path.join(baseDir, "Articles.base"), yaml.dump(articlesBase))

// --- home page ---
const topics = fs
  .readdirSync(path.join(content, "Topics"))
  .filter((f) => f.endsWith(".md"))
  .map((f) => f.replace(/\.md$/, ""))
  .sort((a, b) => a.localeCompare(b))
fs.writeFileSync(
  path.join(content, "index.md"),
  `---
title: Fieldwork Knowledge Hub
---

Fieldwork's internal collection of articles and research on AI search, GEO, SEO, digital PR and AI in marketing. Read-only: add new links by sending them to the Telegram bot.

[Browse topics](Bases/Topics.base) · [Browse articles](Bases/Articles.base)

## Latest articles

${listFor(clippings.slice(0, 15))}

## Topics

${topics.map((t) => `- [[Topics/${t}|${t}]]`).join("\n")}
`,
)
console.log(`clippings: ${clippings.length}, topics: ${topics.length}`)
