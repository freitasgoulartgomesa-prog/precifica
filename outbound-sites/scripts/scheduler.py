"""Fila semiautônoma. Loop a cada tick: [1 caixa de entrada -> 2 preparar/publicar prévias -> 3 próximo contato].
Prioridades:
  1) Respostas de leads (SLA 3 min) — pausam TODA a fila fria. Checadas de novo imediatamente antes de cada disparo.
  2) Follow-ups de 24h (só pedem permissão, sem link).
  3) Primeiros contatos (15–20/dia, 5–11 min, horário comercial, SÓ celulares).
Escalas humanas (irritação, NF, fora de escopo) pausam a fila inteira até `scheduler.py --resume`."""
import json
import random
import sys
import time
from datetime import datetime, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import alerts
import crm
import leads_filter
import messages as M
import replies
from rules import (sanitize_inbound, untrusted, DAILY_MAX, DAILY_MIN, FOLLOWUP_AFTER_H, GAP_MAX_S, GAP_MIN_S, PREVIEW_UNSHARED_TTL_H,
                   REPLY_SLA_S, SEND_WINDOWS)
from transport import DryRunTransport, Transport

STATE = crm.CRM_DIR / "state.json"


def in_window(now: datetime) -> bool:
    return any(now.weekday() == d and h0 <= now.hour < h1 for d, h0, h1 in SEND_WINDOWS)


class Scheduler:
    def __init__(self, transport: Transport, rng=None, leads_path=crm.LEADS_CSV, state_path=STATE, prepare=None):
        self.t, self.rng, self.prepare = transport, rng or random.Random(), prepare
        self.leads_path, self.state_path = leads_path, state_path
        self.pending_replies = []   # (due_at, lead_id, text, kind)
        self.unanswered = {}        # lead_id -> recebido_em
        self.sla_breaches, self.alerts = [], []

    def _state(self, now):
        s = json.loads(self.state_path.read_text()) if self.state_path.exists() else {}
        if s.get("day") != now.date().isoformat():
            s = {"day": now.date().isoformat(), "sent": 0, "cap": self.rng.randint(DAILY_MIN, DAILY_MAX),
                 "next_cold_at": None, "paused": s.get("paused", False)}   # a pausa sobrevive à virada do dia
        return s

    def _save_state(self, s):
        self.state_path.parent.mkdir(parents=True, exist_ok=True)
        self.state_path.write_text(json.dumps(s))

    def _alert(self, state, lead, alert, text, now):
        self.alerts.append(alerts.notify(alert["reason"], lead, text, alert["pause"], crm.now_iso(now), alert.get("urgent", True)))
        if alert["pause"]:
            state["paused"] = True
            state["pause_reason"] = f'{lead["id"]}: {alert["reason"]}'

    # ---- 1) inbound ----
    def _ingest_inbound(self, rows):
        for msg in self.t.fetch_inbound():
            lead = crm.find_by_phone(rows, msg.phone)
            if not lead or lead.get("opt_out") == "1":
                continue
            lead["data_ultima_interacao"] = crm.now_iso(msg.received_at)
            self.unanswered[lead["id"]] = msg.received_at
            delay = self.rng.randint(20, min(90, REPLY_SLA_S - 60))
            self.pending_replies.append((msg.received_at + timedelta(seconds=delay), lead["id"], sanitize_inbound(msg.text), getattr(msg, "kind", "text")))

    def _flush_replies(self, rows, now, state):
        for item in sorted(self.pending_replies):
            due, lead_id, text, kind = item
            if due > now:
                continue
            lead = next(r for r in rows if r["id"] == lead_id)
            if lead["status"] == "escalado":   # humano já assumiu: não responder sozinho
                crm.add_obs(lead, f"nova msg de lead escalado: {untrusted(text)}", now)
                self._alert(state, lead, {"reason": "lead escalado mandou nova mensagem", "pause": False, "urgent": True}, text, now)
                reply, updates = None, {}
            else:
                reply, updates, alert = replies.respond(lead, text, now, kind)
                if alert:
                    self._alert(state, lead, alert, text, now)
                    crm.add_obs(lead, f"ALERTA: {alert['reason']} -> {untrusted(text)}", now)
            if reply:
                self.t.send(lead["telefone_whatsapp"], reply)
                M.record_sent(lead_id, reply)
            updates["data_ultima_interacao"] = crm.now_iso(now)
            lead.update({k: str(v) for k, v in updates.items()})
            got = self.unanswered.pop(lead_id, None)
            if got and (now - got).total_seconds() > REPLY_SLA_S:
                self.sla_breaches.append((lead_id, (now - got).total_seconds()))
            self.pending_replies.remove(item)

    # ---- 2) follow-up ----
    def _followups(self, rows, now):
        for r in rows:
            if (r["status"] == "contato_enviado" and not r.get("followup_enviado") and r.get("opt_out") != "1"
                    and r["data_envio"] and now - crm.parse_iso(r["data_envio"]) >= timedelta(hours=FOLLOWUP_AFTER_H) and in_window(now)):
                text = M.followup_24h(r, self.rng)
                self.t.send(r["telefone_whatsapp"], text)
                M.record_sent(r["id"], text)
                r.update(followup_enviado="1", data_ultima_interacao=crm.now_iso(now), proxima_acao="aguardar")
                return True
        return False

    # ---- 3) fila fria ----
    def _cold(self, rows, now, state):
        if not in_window(now) or state["sent"] >= state["cap"]:
            return
        if state["next_cold_at"] and now < datetime.fromisoformat(state["next_cold_at"]):
            return
        lead = None
        for r in rows:
            if r["status"] == "preview_pronta" and r.get("opt_out") != "1":
                if leads_filter.mobile_br(r["telefone_whatsapp"]) is None:   # V3 #2: fixo nunca recebe disparo
                    r.update(status="descartado", proxima_acao="nenhuma")
                    crm.add_obs(r, "descartado: telefone não é celular", now)
                    continue
                lead = r
                break
        if not lead:
            return
        # V3 #3: última checagem de respostas IMEDIATAMENTE antes de disparar
        self._ingest_inbound(rows)
        if self.pending_replies or self.unanswered:
            return
        text = M.first_contact(lead, now.hour, self.rng)
        self.t.send(lead["telefone_whatsapp"], text)
        M.record_sent(lead["id"], text)
        lead.update(status="contato_enviado", data_envio=crm.now_iso(now), data_ultima_interacao=crm.now_iso(now),
                    proxima_acao="followup_24h", proxima_acao_em=crm.now_iso(now + timedelta(hours=FOLLOWUP_AFTER_H)),
                    preview_expira_em=crm.now_iso(now + timedelta(hours=PREVIEW_UNSHARED_TTL_H)))
        state["sent"] += 1
        state["next_cold_at"] = (now + timedelta(seconds=self.rng.randint(GAP_MIN_S, GAP_MAX_S))).isoformat()

    def tick(self, now: datetime):
        rows = crm.load(self.leads_path)
        state = self._state(now)
        self._ingest_inbound(rows)                 # respostas SEMPRE primeiro
        self._flush_replies(rows, now, state)
        if self.prepare and not state.get("paused"):   # etapa 2 do loop: gerar/publicar prévias
            self.prepare(rows, now)
        if not self.pending_replies and not self.unanswered and not state.get("paused"):
            if not self._followups(rows, now):
                self._cold(rows, now, state)
        crm.save(rows, self.leads_path)
        self._save_state(state)


def resume():
    s = json.loads(STATE.read_text()) if STATE.exists() else {}
    s["paused"] = False
    s.pop("pause_reason", None)
    STATE.write_text(json.dumps(s))
    print("fila retomada")


def main():
    if "--resume" in sys.argv:
        return resume()
    from transport import make_transport
    transport = make_transport("--live" in sys.argv)
    sch = Scheduler(transport)
    print(f"scheduler iniciado ({'LIVE' if '--live' in sys.argv else 'DRY-RUN'})")
    while True:
        sch.tick(datetime.now().astimezone())
        time.sleep(15)


if __name__ == "__main__":
    main()
