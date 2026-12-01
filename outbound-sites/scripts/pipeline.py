"""Operação contínua ponta a ponta. A cada ciclo:
   [coleta diária se faltar lead] -> [caixa de entrada + respostas] -> [gerar/publicar prévias] -> [próximo contato].
Dry-run por padrão. `--live` exige APROVADO.flag + WA_TRANSPORT configurado."""
import json
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import envload  # noqa: F401
import build_site
import crm
from scheduler import STATE, Scheduler
from transport import make_transport

ROOT = Path(__file__).resolve().parent.parent
QUERIES = ROOT / "config" / "queries.txt"
PREVIEW_BUFFER = 5        # mantém no máximo ~5 leads com prévia pronta à frente da fila (não publica à toa)
MIN_QUEUE = 8             # se houver menos que isso de leads na fila, coleta mais (1 busca/dia)


def deploy():
    subprocess.run([str(ROOT / "scripts" / "deploy_preview.sh")], check=True)   # comando fixo; nada de texto de cliente aqui


def prepare_previews(rows, now, deployer=deploy):
    """Qualificado -> preview_pronta (gera dist/, publica, grava link no CRM). Retorna nº de prévias novas."""
    ready = sum(r["status"] == "preview_pronta" for r in rows)
    todo = [r for r in rows if r["status"] == "qualificado"][:max(0, PREVIEW_BUFFER - ready)]
    if not todo:
        return 0
    for r in todo:
        r["status"] = "preview_pronta"
    built = dict(build_site.build(rows))          # reconstrói TODAS as prévias ativas num único deploy
    for r in todo:
        r["link_preview"] = built[r["id"]]
    deployer()
    for r in todo:
        crm.add_obs(r, "prévia publicada", now)
    return len(todo)


def maybe_collect(now, collector=None):
    """No máx. 1 busca/dia, só se a fila estiver baixa e houver GOOGLE_PLACES_API_KEY."""
    import os
    if not os.environ.get("GOOGLE_PLACES_API_KEY"):
        return None
    rows = crm.load()
    queue = sum(r["status"] in ("qualificado", "preview_pronta") for r in rows)
    st = json.loads(STATE.read_text()) if STATE.exists() else {}
    if queue >= MIN_QUEUE or st.get("collected_day") == now.date().isoformat():
        return None
    queries = [l.strip() for l in QUERIES.read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")]
    q = queries[st.get("query_idx", 0) % len(queries)]
    if collector is None:
        import collect_places
        collector = collect_places.main
    novos = collector(q)
    st = json.loads(STATE.read_text()) if STATE.exists() else {}
    st.update(collected_day=now.date().isoformat(), query_idx=st.get("query_idx", 0) + 1)
    STATE.write_text(json.dumps(st))
    return novos


def main():
    live = "--live" in sys.argv
    sch = Scheduler(make_transport(live), prepare=prepare_previews)
    print(f"pipeline iniciado ({'LIVE' if live else 'DRY-RUN'})")
    while True:
        now = datetime.now().astimezone()
        try:
            maybe_collect(now)
            sch.tick(now)
        except Exception as exc:    # o loop não morre por um erro pontual; fica registrado
            print("erro no ciclo:", repr(exc))
        time.sleep(15)


if __name__ == "__main__":
    main()
