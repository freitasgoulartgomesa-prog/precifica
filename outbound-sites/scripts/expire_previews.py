"""Urgência REAL: remove prévias vencidas (48h) e reimplanta sem elas.
Não expira quem está em negociação/pagamento/ganho. Rodar a cada hora (cron)."""
import subprocess
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_site
import crm

# Só estes ficam no ar: já pagando/fechado, ou com humano no controle. Todo o resto expira de verdade (urgência de 48h NÃO é blefe).
KEEP = {"aguardando_pix", "ganho", "escalado"}


def expire(rows, now):
    changed = []
    for r in rows:
        if r["status"] in KEEP or not r.get("preview_expira_em"):
            continue
        if crm.parse_iso(r["preview_expira_em"]) <= now and r["status"] not in ("optout", "perdido", "preview_expirada", "descartado"):
            r.update(status="preview_expirada", proxima_acao="encerrar")
            crm.add_obs(r, "prévia removida após 48h", now)
            changed.append(r["id"])
    return changed


if __name__ == "__main__":
    rows = crm.load()
    changed = expire(rows, datetime.now().astimezone())
    if changed:
        build_site.build(rows)
        crm.save(rows)
        subprocess.run([str(Path(__file__).with_name("deploy_preview.sh"))], check=True)
    print("expiradas:", changed)
