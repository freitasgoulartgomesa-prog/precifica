"""Camada de envio. Padrão = DRY-RUN. Envio real só com `--live` + APROVADO.flag."""
import json
import os
import urllib.request
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

import envload  # noqa: F401

OUTBOX = Path(__file__).resolve().parent.parent / "crm" / "outbox.log"
APPROVAL_FLAG = Path(__file__).resolve().parent.parent / "APROVADO.flag"


@dataclass
class Inbound:
    phone: str
    text: str
    received_at: object  # datetime
    kind: str = "text"   # text | audio | image | video | sticker | other


class Transport:
    def send(self, phone: str, text: str) -> None: ...
    def fetch_inbound(self) -> list: ...


class DryRunTransport(Transport):
    """Só registra em crm/outbox.log."""
    def __init__(self):
        self.inbox: list = []

    def send(self, phone, text):
        OUTBOX.parent.mkdir(parents=True, exist_ok=True)
        with open(OUTBOX, "a", encoding="utf-8") as f:
            f.write(json.dumps({"to": phone, "text": text}, ensure_ascii=False) + "\n")

    def fetch_inbound(self):
        out, self.inbox = self.inbox, []
        return out


class BaileysTransport(Transport):
    """Fala com bridge/wa_bridge.js (WhatsApp Web via QR, só em 127.0.0.1)."""
    def __init__(self, url=None):
        self.url = (url or os.environ.get("WA_BRIDGE_URL", "http://127.0.0.1:3789")).rstrip("/")

    def _req(self, path, body=None):
        data = json.dumps(body).encode() if body is not None else None
        req = urllib.request.Request(self.url + path, data, {"Content-Type": "application/json"} if data else {})
        with urllib.request.urlopen(req, timeout=20) as r:
            return json.load(r)

    def status(self):
        return self._req("/status")

    def send(self, phone, text):
        self._req("/send", {"phone": phone, "text": text})

    def fetch_inbound(self):
        out = []
        for m in self._req("/inbound"):
            out.append(Inbound(m["phone"], m.get("text", ""),
                               datetime.fromtimestamp(m["ts"], timezone.utc).astimezone(), m.get("kind", "text")))
        return out


class WhatsAppCloudTransport(Transport):
    """API oficial da Meta: ainda não implementada (exige verificação do negócio e template aprovado)."""
    def __init__(self):
        raise NotImplementedError("WA_TRANSPORT=cloud ainda não implementado; use baileys.")


def make_transport(live: bool) -> Transport:
    if not live:
        return DryRunTransport()
    if not APPROVAL_FLAG.exists():
        raise PermissionError("APROVADO.flag ausente: envio real bloqueado (crie o arquivo quando aprovar).")
    kind = os.environ.get("WA_TRANSPORT", "baileys")
    if kind == "baileys":
        t = BaileysTransport()
        if not t.status().get("connected"):
            raise RuntimeError("bridge do WhatsApp não está conectada: escaneie o QR (veja README).")
        return t
    return WhatsAppCloudTransport()
