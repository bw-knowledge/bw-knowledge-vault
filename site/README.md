# Vault website (read-only)

A static site built from this vault with [Quartz](https://quartz.jzhao.xyz). Hosted as a Cloudflare Worker (`fieldwork-knowledge-hub`) behind Cloudflare Access; live since 2026-12-04.

- `build.sh` — full build; output in `site/public` (gitignored)
- `prepare.mjs` — copies Topics/Clippings/Attachments and replaces Obsidian Bases embeds (`![[Articles.base#X]]`) with plain article lists
- `quartz.config.ts`, `quartz.layout.ts` — Quartz settings; `baseUrl` is the workers.dev address

Hosting: Cloudflare Workers Builds runs `bash site/build.sh`, then `npx wrangler deploy`, which uploads `site/public` as configured in `wrangler.jsonc`.

Run locally: `bash site/build.sh`, then serve `site/public`.
