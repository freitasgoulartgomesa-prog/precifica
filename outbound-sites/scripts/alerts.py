"""Avisos para o humano. Sempre gravam em crm/alertas.log. Os URGENTES (fora de escopo, NF, irritação, lead pronto para
fechar/pagar) também vão por Telegram, se TELEGRAM_BOT_TOKEN e TELEGRAM_CHAT_ID estiverem configurados."""
import json
import os
import urllib.parse
import urllib.request
from pathlib import Path

from rules import untrusted

ALERT_LOG = Path(__file__).resolve().parent.parent / "crm" / "alertas.log"


def _telegram(text: str):
    tok, chat = os.environ.get("TELEGRAM_BOT_TOKEN"), os.environ.get("TELEGRAM_CHAT_ID")
    if not (tok and chat):
        return False
    try:
        data = urllib.parse.urlencode({"chat_id": chat, "text": text[:3900]}).encode()
        urllib.request.urlopen(urllib.request.Request(f"https://api.telegram.org/bot{tok}/sendMessage", data), timeout=10)
        return True
    except Exception as exc:   # alerta nunca derruba o loop
        print("falha ao enviar Telegram:", exc)
        return False


def notify(reason: str, lead: dict, text: str = "", pause: bool = False, when: str = "", urgent: bool = True):
    rec = {"quando": when, "lead": lead.get("id"), "nome": lead.get("nome"), "motivo": reason,
           "urgente": urgent, "pausou_fila": pause, "mensagem": untrusted(text) if text else ""}
    ALERT_LOG.parent.mkdir(parents=True, exist_ok=True)
    with open(ALERT_LOG, "a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    if urgent:
        print("⚠️  ALERTA:", rec)
        _telegram(f"⚠️ {lead.get('nome')} — {reason}" + ("\n(FILA PAUSADA: scheduler.py --resume)" if pause else "") +
                  (f"\n{untrusted(text)}" if text else ""))
    return rec
