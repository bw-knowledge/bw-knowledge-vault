#!/usr/bin/env bash
set -euo pipefail
VAULT="$(cd "$(dirname "$0")/.." && pwd)"
WORK="$(mktemp -d)"
trap 'rm -rf "$WORK"' EXIT
git clone --quiet --depth 1 --branch v5.4.2 https://github.com/jackyzha0/quartz.git "$WORK"
cd "$WORK"
npm ci
cp "$VAULT/site/quartz.config.yaml" .
cp "$VAULT/site/custom.scss" quartz/styles/custom.scss
cp "$VAULT/site/static/"* quartz/static/
npx quartz plugin install
python3 "$VAULT/site/patch-quartz.py" "$WORK"
node "$VAULT/site/prepare.mjs" "$VAULT" "$WORK/content" "$WORK"
npx quartz build -d content -o "$VAULT/site/public"
cp "$VAULT/site/_redirects" "$VAULT/site/public/_redirects"
