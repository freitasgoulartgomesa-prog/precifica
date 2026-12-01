#!/usr/bin/env bash
# Setup com um comando (Linux/macOS/WSL/VPS Ubuntu). Idempotente. Uso: scripts/bootstrap.sh
set -euo pipefail
cd "$(dirname "$0")/.."
echo "→ .env";            [ -f .env ] || { cp .env.example .env; sed -i "s/^PREVIEW_SALT=$/PREVIEW_SALT=$(head -c 8 /dev/urandom | od -An -tx1 | tr -d ' \n')/" .env; echo "  criado (PREVIEW_SALT já gerado)"; }
echo "→ CRM";             [ -f crm/leads.csv ] || cp crm/leads.template.csv crm/leads.csv
echo "→ CSS (Tailwind)";  (cd template && npx --yes tailwindcss@3.4.17 -c tailwind.config.js -i input.css -o style.css --minify >/dev/null 2>&1) && echo "  ok"
echo "→ ponte WhatsApp";  (cd bridge && npm install --no-audit --no-fund >/dev/null 2>&1) && echo "  ok"
echo "→ wrangler";        npx --yes wrangler@3 --version | tail -1
echo "→ testes";          python3 -m unittest discover -s tests 2>&1 | tail -3
echo; python3 scripts/doctor.py
