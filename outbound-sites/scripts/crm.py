"""CRM local em CSV. Escrita atômica; nenhum lead some sem rastro."""
import csv
import os
import tempfile
from datetime import datetime, timezone
from pathlib import Path

CRM_DIR = Path(__file__).resolve().parent.parent / "crm"
LEADS_CSV = CRM_DIR / "leads.csv"

COLUMNS = [
    "id", "nome", "nicho", "cidade", "endereco", "telefone_whatsapp",
    "google_place_id", "maps_url", "nota", "n_avaliacoes", "instagram", "tem_site",
    "horarios_json", "servicos",
    "status",                    # ver STATUS
    "data_envio",                # 1º contato (pedido de permissão) enviado (ISO)
    "link_enviado_em",           # quando o lead AUTORIZOU e o link foi enviado (vazio = link nunca enviado)
    "data_ultima_interacao",     # última msg enviada OU recebida (ISO)
    "proxima_acao",              # humano | responder | followup_24h | ajustar_preview | cobrar_pix | encerrar | aguardar
    "proxima_acao_em",           # ISO — quando a ação vence
    "link_preview", "preview_expira_em",
    "objecao_identificada",      # nenhuma | sem_interesse | sem_tempo | desconto | preco | duvida
    "tentativas_objecao", "followup_enviado", "opt_out",
    "valor_negociado", "observacoes",
]

STATUS = [
    "novo", "qualificado", "preview_pronta", "contato_enviado", "respondeu",
    "link_enviado", "em_negociacao", "aguardando_pix", "ganho", "perdido", "optout", "preview_expirada",
    "escalado",                  # pausado: humano assume (irritação, NF, fora de escopo, áudio/imagem)
    "descartado",                # não passou no filtro (ex.: telefone fixo)
]


def now_iso(now=None) -> str:
    return (now or datetime.now(timezone.utc)).astimezone().isoformat(timespec="seconds")


def parse_iso(s: str):
    return datetime.fromisoformat(s) if s else None


def load(path: Path = LEADS_CSV):
    if not path.exists():
        return []
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def save(rows, path: Path = LEADS_CSV):
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=path.parent, suffix=".tmp")
    with os.fdopen(fd, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=COLUMNS, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow({c: r.get(c, "") for c in COLUMNS})
    os.replace(tmp, path)


def update(rows, lead_id, **fields):
    for r in rows:
        if r["id"] == lead_id:
            r.update({k: str(v) for k, v in fields.items()})
            return r
    raise KeyError(lead_id)


def find_by_phone(rows, phone: str):
    digits = "".join(c for c in phone if c.isdigit())
    for r in rows:
        if "".join(c for c in r.get("telefone_whatsapp", "") if c.isdigit()).endswith(digits[-10:]):
            return r
    return None


def add_obs(row, text, now=None):
    stamp = now_iso(now)
    row["observacoes"] = (row.get("observacoes", "") + f" | [{stamp}] {text}").strip(" |")
