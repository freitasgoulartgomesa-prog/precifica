#!/usr/bin/env bash
# Publica dist/ num ÚNICO projeto Cloudflare Pages (custo R$ 0; evita o limite de projetos).
# Requer: CLOUDFLARE_API_TOKEN (permissão Pages:Edit), CLOUDFLARE_ACCOUNT_ID, CF_PAGES_PROJECT.
set -euo pipefail
cd "$(dirname "$0")/.."
: "${CLOUDFLARE_API_TOKEN:?defina CLOUDFLARE_API_TOKEN}" "${CLOUDFLARE_ACCOUNT_ID:?defina CLOUDFLARE_ACCOUNT_ID}"
PROJECT="${CF_PAGES_PROJECT:-previews-sites}"
npx --yes wrangler@3 pages deploy dist --project-name "$PROJECT" --branch main --commit-dirty=true
