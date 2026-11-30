"""Camada de envio. O padrão é DRY-RUN: nada sai de verdade sem aprovação explícita."""
import json
from dataclasses import dataclass
from pathlib import Path

OUTBOX = Path(__file__).resolve().parent.parent / "crm" / "outbox.log"
APPROVAL_FLAG = Path(__file__).resolve().parent.parent / "APROVADO.flag"


@dataclass
class Inbound:
    phone: str
    text: str
    received_at: object  # datetime
    kind: str = "text"  # text | audio | image | video | sticker | other


class Transport:
    def send(self, phone: str, text: str) -> None: ...
    def fetch_inbound(self) -> list: ...


class DryRunTransport(Transport):
    """Só registra em crm/outbox.log. Usado até você aprovar o plano."""
    def __init__(self):
        self.inbox: list = []

    def send(self, phone, text):
        OUTBOX.parent.mkdir(parents=True, exist_ok=True)
        with open(OUTBOX, "a", encoding="utf-8") as f:
            f.write(json.dumps({"to": phone, "text": text}, ensure_ascii=False) + "\n")

    def fetch_inbound(self):
        out, self.inbox = self.inbox, []
        return out


class WhatsAppCloudTransport(Transport):
    """PONTO DE INTEGRAÇÃO (não implementado de propósito).
    Será ligado depois da sua aprovação, conforme a opção de WhatsApp escolhida."""
    def __init__(self):
        if not APPROVAL_FLAG.exists():
            raise PermissionError("APROVADO.flag ausente: envio real bloqueado.")
        raise NotImplementedError("Escolha a opção de WhatsApp (ver README, seção 2).")
