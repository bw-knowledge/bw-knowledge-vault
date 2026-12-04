#!/usr/bin/env bash
# Builds the read-only vault website into site/public (Cloudflare Pages: build command `bash site/build.sh`, output directory `site/public`).
set -euo pipefail
VAULT="$(cd "$(dirname "$0")/.." && pwd)"
WORK="${TMPDIR:-/tmp}/bw-quartz"
QUARTZ_COMMIT="d25a6ea"   # Quartz 4.5.2 - bump deliberately

rm -rf "$WORK"
git clone https://github.com/jackyzha0/quartz.git "$WORK"
git -C "$WORK" checkout "$QUARTZ_COMMIT"
(cd "$WORK" && npm ci)

cp "$VAULT/site/quartz.config.ts" "$VAULT/site/quartz.layout.ts" "$WORK/"
cp "$VAULT/site/custom.scss" "$WORK/quartz/styles/custom.scss"
cp "$VAULT/site/static/"* "$WORK/quartz/static/"
python3 "$VAULT/site/patch-quartz.py" "$WORK"
node "$VAULT/site/prepare.mjs" "$VAULT" "$WORK/content" "$WORK"
(cd "$WORK" && npx quartz build -d content -o "$VAULT/site/public")
