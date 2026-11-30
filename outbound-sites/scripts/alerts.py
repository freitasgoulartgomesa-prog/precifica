"""Avisos para o humano. O canal real (push/Telegram/e-mail) é uma ferramenta a autorizar; por ora grava em arquivo e imprime."""
import json
from pathlib import Path

ALERT_LOG = Path(__file__).resolve().parent.parent / "crm" / "alertas.log"


def notify(reason: str, lead: dict, text: str = "", pause: bool = False, when: str = ""):
    rec = {"quando": when, "lead": lead.get("id"), "nome": lead.get("nome"), "motivo": reason,
           "pausou_fila": pause, "mensagem": text}
    ALERT_LOG.parent.mkdir(parents=True, exist_ok=True)
    with open(ALERT_LOG, "a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    print("⚠️  ALERTA:", rec)
    return rec
