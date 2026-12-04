# Vault website (read-only)

A static site built from this vault with [Quartz](https://quartz.jzhao.xyz). Hosted on Cloudflare Pages behind Cloudflare Access (not yet set up).

- `build.sh` — full build; output in `site/public` (gitignored)
- `prepare.mjs` — copies Topics/Clippings/Attachments and replaces Obsidian Bases embeds (`![[Articles.base#X]]`) with plain article lists
- `quartz.config.ts`, `quartz.layout.ts` — Quartz settings; set `baseUrl` to the real address before launch

Run locally: `bash site/build.sh`, then serve `site/public`.
