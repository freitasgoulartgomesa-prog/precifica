"""Fila semiautônoma.
Ordem de prioridade a cada tick:
  1) Respostas de leads (SLA 3 min) — pausam TODA a fila fria.
  2) Follow-ups de 24h.
  3) Primeiros contatos (20–25/dia, intervalo aleatório 4–9 min, só em horário comercial).
"""
import json
import random
import sys
import time
from datetime import datetime, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import crm
import messages as M
import replies
from rules import (DAILY_MAX, DAILY_MIN, FOLLOWUP_AFTER_H, GAP_MAX_S, GAP_MIN_S,
                   PREVIEW_TTL_H, REPLY_SLA_S, SEND_WINDOWS)
from transport import DryRunTransport, Transport

STATE = crm.CRM_DIR / "state.json"


def in_window(now: datetime) -> bool:
    return any(now.weekday() == d and h0 <= now.hour < h1 for d, h0, h1 in SEND_WINDOWS)


class Scheduler:
    def __init__(self, transport: Transport, rng=None, leads_path=crm.LEADS_CSV, state_path=STATE):
        self.t, self.rng = transport, rng or random.Random()
        self.leads_path, self.state_path = leads_path, state_path
        self.pending_replies = []   # (due_at, lead_id, text)  — inbound ainda sem resposta
        self.unanswered = {}        # lead_id -> recebido_em  (para medir SLA)
        self.sla_breaches = []

    # ---- estado persistente (cap diário + próximo envio frio) ----
    def _state(self, now):
        s = json.loads(self.state_path.read_text()) if self.state_path.exists() else {}
        today = now.date().isoformat()
        if s.get("day") != today:
            s = {"day": today, "sent": 0, "cap": self.rng.randint(DAILY_MIN, DAILY_MAX), "next_cold_at": None}
        return s

    def _save_state(self, s):
        self.state_path.parent.mkdir(parents=True, exist_ok=True)
        self.state_path.write_text(json.dumps(s))

    # ---- 1) inbound: prioridade máxima ----
    def _ingest_inbound(self, rows, now):
        for msg in self.t.fetch_inbound():
            lead = crm.find_by_phone(rows, msg.phone)
            if not lead or lead.get("opt_out") == "1":
                continue
            lead["data_ultima_interacao"] = crm.now_iso(msg.received_at)
            self.unanswered[lead["id"]] = msg.received_at
            # resposta com atraso "humano" curto, sempre bem dentro do SLA de 3 min
            delay = self.rng.randint(20, min(90, REPLY_SLA_S - 60))
            self.pending_replies.append((msg.received_at + timedelta(seconds=delay), lead["id"], msg.text))

    def _flush_replies(self, rows, now):
        sent_any = False
        for item in sorted(self.pending_replies):
            due, lead_id, text = item
            if due > now:
                continue
            lead = next(r for r in rows if r["id"] == lead_id)
            reply, updates, notify = replies.respond(lead, text, now.hour)
            if reply:
                self.t.send(lead["telefone_whatsapp"], reply)
                M.record_sent(lead_id, reply)
                sent_any = True
            updates["data_ultima_interacao"] = crm.now_iso(now)
            lead.update({k: str(v) for k, v in updates.items()})
            if notify:
                crm.add_obs(lead, f"HUMANO: mensagem não classificada -> {text!r}", now)
                lead["proxima_acao"] = "responder"
            got = self.unanswered.pop(lead_id, None)
            if got and (now - got).total_seconds() > REPLY_SLA_S:
                self.sla_breaches.append((lead_id, (now - got).total_seconds()))
            self.pending_replies.remove(item)
        return sent_any

    # ---- 2) follow-up 24h ----
    def _followups(self, rows, now):
        for r in rows:
            if (r["status"] == "contato_enviado" and not r.get("followup_enviado") and r.get("opt_out") != "1"
                    and r["data_envio"] and now - crm.parse_iso(r["data_envio"]) >= timedelta(hours=FOLLOWUP_AFTER_H)
                    and in_window(now)):
                text = M.followup_24h(r, self.rng)
                self.t.send(r["telefone_whatsapp"], text)
                M.record_sent(r["id"], text)
                r.update(followup_enviado="1", data_ultima_interacao=crm.now_iso(now), proxima_acao="aguardar")
                return True   # 1 por tick: mantém ritmo humano
        return False

    # ---- 3) fila fria ----
    def _cold(self, rows, now, state):
        if not in_window(now) or state["sent"] >= state["cap"]:
            return
        if state["next_cold_at"] and now < datetime.fromisoformat(state["next_cold_at"]):
            return
        lead = next((r for r in rows if r["status"] == "preview_pronta" and r.get("opt_out") != "1"), None)
        if not lead:
            return
        text = M.first_contact(lead, now.hour, self.rng)
        self.t.send(lead["telefone_whatsapp"], text)
        M.record_sent(lead["id"], text)
        lead.update(status="contato_enviado", data_envio=crm.now_iso(now), data_ultima_interacao=crm.now_iso(now),
                    proxima_acao="followup_24h", proxima_acao_em=crm.now_iso(now + timedelta(hours=FOLLOWUP_AFTER_H)),
                    preview_expira_em=crm.now_iso(now + timedelta(hours=PREVIEW_TTL_H)))
        state["sent"] += 1
        state["next_cold_at"] = (now + timedelta(seconds=self.rng.randint(GAP_MIN_S, GAP_MAX_S))).isoformat()

    def tick(self, now: datetime):
        rows = crm.load(self.leads_path)
        state = self._state(now)
        self._ingest_inbound(rows, now)
        self._flush_replies(rows, now)
        # TRAVA #2: enquanto houver resposta pendente, a fila fria fica PAUSADA.
        if not self.pending_replies and not self.unanswered:
            if not self._followups(rows, now):
                self._cold(rows, now, state)
        crm.save(rows, self.leads_path)
        self._save_state(state)


def main():
    live = "--live" in sys.argv
    transport = DryRunTransport()
    if live:
        from transport import WhatsAppCloudTransport
        transport = WhatsAppCloudTransport()   # exige APROVADO.flag
    sch = Scheduler(transport)
    print(f"scheduler iniciado ({'LIVE' if live else 'DRY-RUN'})")
    while True:
        sch.tick(datetime.now().astimezone())
        time.sleep(15)


if __name__ == "__main__":
    main()
