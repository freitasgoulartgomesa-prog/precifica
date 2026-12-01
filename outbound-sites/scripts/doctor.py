"""Diagnóstico ponta a ponta. Mostra o que já está conectado e o que só VOCÊ pode destravar.
Uso: python3 scripts/doctor.py [--json]"""
import json
import os
import shutil
import subprocess
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import envload  # noqa: F401
import crm
from transport import APPROVAL_FLAG

ROOT = Path(__file__).resolve().parent.parent
OK, WARN, FAIL = "ok", "atenção", "bloqueado"
results = []


def add(area, item, status, detail="", human=""):
    results.append(dict(area=area, item=item, status=status, detalhe=detail, acao_humana=human))


def run(cmd, timeout=60):
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        return r.returncode, (r.stdout + r.stderr).strip()
    except Exception as e:
        return 1, str(e)


def http(url, headers=None, timeout=10):
    try:
        req = urllib.request.Request(url, headers=headers or {})
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read().decode()[:2000]
    except urllib.error.HTTPError as e:
        return e.code, ""
    except Exception as e:
        return 0, str(e)


def check_runtime():
    add("Runtime", "Python ≥ 3.9", OK if sys.version_info >= (3, 9) else FAIL, sys.version.split()[0])
    for tool in ("node", "npm", "npx", "git"):
        add("Runtime", tool, OK if shutil.which(tool) else FAIL, shutil.which(tool) or "não instalado",
            "" if shutil.which(tool) else f"instalar {tool}")
    if shutil.which("npx"):
        code, out = run(["npx", "--yes", "wrangler@3", "--version"], 120)
        add("Deploy", "wrangler (Cloudflare CLI)", OK if code == 0 else FAIL, out.splitlines()[-1] if out else "")
    add("Site", "CSS compilado (template/style.css)", OK if (ROOT / "template" / "style.css").exists() else FAIL)
    add("WhatsApp", "dependências da ponte (bridge/node_modules)", OK if (ROOT / "bridge" / "node_modules").exists() else WARN,
        "", "rodar scripts/bootstrap.sh")


def check_secrets():
    need = {
        "CLOUDFLARE_API_TOKEN": ("Deploy", "token Cloudflare (permissão só Pages:Edit)"),
        "CLOUDFLARE_ACCOUNT_ID": ("Deploy", "ID da conta Cloudflare"),
        "GOOGLE_PLACES_API_KEY": ("Coleta", "chave Google Places API (New)"),
        "SELLER_NAME": ("Copies", "seu nome nas mensagens"),
        "PIX_KEY": ("Copies", "chave Pix"),
        "PREVIEW_SALT": ("Deploy", "valor aleatório para URLs não adivinháveis"),
    }
    for k, (area, desc) in need.items():
        add(area, k, OK if os.environ.get(k) else FAIL, "definida" if os.environ.get(k) else "ausente", f"preencher {k} no .env — {desc}")
    add("Alertas", "Telegram (BOT_TOKEN + CHAT_ID)",
        OK if os.environ.get("TELEGRAM_BOT_TOKEN") and os.environ.get("TELEGRAM_CHAT_ID") else WARN,
        "", "opcional: sem isso os alertas só ficam em crm/alertas.log")


def check_network():
    for host, why in (("registry.npmjs.org", "instalar pacotes"), ("api.cloudflare.com", "publicar prévias"),
                      ("places.googleapis.com", "coletar leads"), ("web.whatsapp.com", "WhatsApp Web"),
                      ("api.telegram.org", "alertas")):
        code, _ = http(f"https://{host}/")
        add("Rede", host, OK if code else FAIL, f"HTTP {code}" if code else "sem resposta", f"liberar {host} na rede ({why})" if not code else "")


def check_apis():
    tok, acc = os.environ.get("CLOUDFLARE_API_TOKEN"), os.environ.get("CLOUDFLARE_ACCOUNT_ID")
    if tok:
        code, body = http("https://api.cloudflare.com/client/v4/user/tokens/verify", {"Authorization": f"Bearer {tok}"})
        add("Deploy", "token Cloudflare válido", OK if code == 200 and '"active"' in body else FAIL, f"HTTP {code}", "gerar novo token" if code != 200 else "")
    key = os.environ.get("GOOGLE_PLACES_API_KEY")
    if key:
        req = urllib.request.Request("https://places.googleapis.com/v1/places:searchText",
                                     json.dumps({"textQuery": "barbearia Goiânia", "pageSize": 1}).encode(),
                                     {"Content-Type": "application/json", "X-Goog-Api-Key": key, "X-Goog-FieldMask": "places.id"})
        try:
            urllib.request.urlopen(req, timeout=15)
            add("Coleta", "chave Places válida", OK)
        except Exception as e:
            add("Coleta", "chave Places válida", FAIL, str(e)[:80], "ativar a Places API (New) e o faturamento no Google Cloud")


def check_whatsapp():
    from transport import BaileysTransport
    try:
        st = BaileysTransport().status()
        add("WhatsApp", "ponte conectada ao WhatsApp", OK if st.get("connected") else WARN,
            "conectada" if st.get("connected") else "ponte no ar, sem sessão", "" if st.get("connected") else "escanear o QR (npm start em bridge/)")
    except Exception:
        add("WhatsApp", "ponte (bridge/wa_bridge.js) rodando", WARN, "não está rodando", "iniciar a ponte e escanear o QR uma vez")
    add("Segurança", "APROVADO.flag", OK if APPROVAL_FLAG.exists() else WARN,
        "presente" if APPROVAL_FLAG.exists() else "ausente: envio real bloqueado (modo dry-run)", "criar o arquivo quando aprovar o início")


def check_tests_and_crm():
    code, out = run([sys.executable, "-I", "-m", "unittest", "discover", "-s", str(ROOT / "tests")], 180)
    add("Qualidade", "testes das travas", OK if code == 0 else FAIL, out.splitlines()[-1] if out else "")
    rows = crm.load()
    by = {}
    for r in rows:
        by[r["status"]] = by.get(r["status"], 0) + 1
    add("CRM", "leads.csv", OK if crm.LEADS_CSV.exists() else WARN, f"{len(rows)} leads {by}" if rows else "vazio (a coleta preenche)")


def main():
    for f in (check_runtime, check_secrets, check_network, check_apis, check_whatsapp, check_tests_and_crm):
        f()
    if "--json" in sys.argv:
        print(json.dumps(results, ensure_ascii=False, indent=1))
        return
    icon = {OK: "✅", WARN: "⚠️ ", FAIL: "❌"}
    area = None
    for r in results:
        if r["area"] != area:
            area = r["area"]; print(f"\n[{area}]")
        print(f"  {icon[r['status']]} {r['item']}" + (f" — {r['detalhe']}" if r["detalhe"] else ""))
        if r["status"] != OK and r["acao_humana"]:
            print(f"       ↳ AÇÃO: {r['acao_humana']}")
    n = {s: sum(r["status"] == s for r in results) for s in (OK, WARN, FAIL)}
    print(f"\nResumo: {n[OK]} ok · {n[WARN]} atenção · {n[FAIL]} bloqueado")


if __name__ == "__main__":
    main()
