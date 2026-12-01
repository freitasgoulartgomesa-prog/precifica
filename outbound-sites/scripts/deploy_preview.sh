#!/usr/bin/env bash
# Publica dist/ num ÚNICO projeto Cloudflare Pages (custo R$ 0). Cria o projeto se não existir.
# Requer CLOUDFLARE_API_TOKEN (Pages:Edit) e CLOUDFLARE_ACCOUNT_ID (no ambiente ou em .env).
set -euo pipefail
cd "$(dirname "$0")/.."
[ -f .env ] && { set -a; . ./.env; set +a; }
: "${CLOUDFLARE_API_TOKEN:?defina CLOUDFLARE_API_TOKEN}" "${CLOUDFLARE_ACCOUNT_ID:?defina CLOUDFLARE_ACCOUNT_ID}"
PROJECT="${CF_PAGES_PROJECT:-previews-sites}"
W="npx --yes wrangler@3"
$W pages project create "$PROJECT" --production-branch main >/dev/null 2>&1 || true   # já existe? segue
$W pages deploy dist --project-name "$PROJECT" --branch main --commit-dirty=true
