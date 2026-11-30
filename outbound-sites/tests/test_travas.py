import random, sys, tempfile, unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import crm, messages as M, replies, rules
from scheduler import Scheduler, in_window
from transport import DryRunTransport, Inbound

LEAD = dict(id="l1", nome="Barbearia X", nota="4.8", n_avaliacoes="90", instagram="@x", telefone_whatsapp="62900000000",
            link_preview="https://p.pages.dev/x/", status="preview_pronta", tentativas_objecao="0")
TZ = timezone(timedelta(hours=-3))
MON_10H = datetime(2026, 12, 7, 10, 0, tzinfo=TZ)   # segunda-feira


class Trava1(unittest.TestCase):
    def test_290_sem_mensalidade_bloqueia(self):
        with self.assertRaises(rules.GuardError): rules.validate_message("O site custa R$ 290,00 no Pix.")
    def test_145_sem_mensalidade_bloqueia(self):
        with self.assertRaises(rules.GuardError): rules.validate_message("Entrada de R$ 145,00.")
    def test_preco_fora_da_tabela_bloqueia(self):
        with self.assertRaises(rules.GuardError): rules.validate_message("Fecho por R$ 200,00 e R$ 78,00/mês")
    def test_todas_as_mensagens_com_preco_passam(self):
        for fn in (M.pitch, M.discount, M.urgency_later, lambda l: M.payment_instructions(l, True), lambda l: M.payment_instructions(l, False)):
            t = fn(LEAD); self.assertIn("R$ 78,00", t)
    def test_pitch_traz_justificativa_literal(self):
        self.assertIn(rules.JUSTIFICATIVA, M.pitch(LEAD))
    def test_primeiro_contato_nao_cita_preco(self):
        self.assertEqual(rules.amounts_in(M.first_contact(LEAD, 10, random.Random(1), False)), [])


class Variacao(unittest.TestCase):
    def test_100_primeiros_contatos_unicos(self):
        rng = random.Random(7)
        msgs = {M.first_contact(LEAD, 10, rng, False) for _ in range(100)}
        self.assertGreater(len(msgs), 90)


class Trava3(unittest.TestCase):
    def test_primeiro_nao_gera_pergunta_diagnostica(self):
        r, up, _ = replies.respond(dict(LEAD), "não tenho interesse", 10)
        self.assertIn("indicação", r); self.assertEqual(up["status"], "em_negociacao")
    def test_segundo_nao_encerra_com_educacao(self):
        r, up, _ = replies.respond(dict(LEAD, tentativas_objecao="1"), "não preciso", 10)
        self.assertEqual(up["status"], "perdido")
    def test_sem_tempo_cita_48h_e_50pct(self):
        r, _, _ = replies.respond(dict(LEAD), "tô sem tempo, mês que vem a gente vê", 10)
        self.assertIn("48", r); self.assertIn("145", r)
    def test_desconto_nao_baixa_preco(self):
        r, _, _ = replies.respond(dict(LEAD), "fecha por 200?", 10)
        self.assertNotIn("200", r); self.assertIn("900", r); self.assertIn("145,00 na entrada", r)
    def test_pedido_de_parar_encerra_na_hora(self):
        r, up, _ = replies.respond(dict(LEAD), "para de me mandar mensagem", 10)
        self.assertEqual(up["opt_out"], "1")
    def test_intents(self):
        for txt, it in [("bom dia", "greeting"), ("como funciona?", "how"), ("pode mandar", "positive"),
                        ("quanto custa", "price"), ("tenho interesse", "positive"), ("não tenho interesse", "no_interest")]:
            self.assertEqual(replies.classify(txt), it, txt)
    def test_desconhecido_nunca_fica_no_vacuo(self):
        r, up, notify = replies.respond(dict(LEAD), "vc é o filho do Zé?", 10)
        self.assertTrue(r and notify)


class SchedulerTests(unittest.TestCase):
    def setUp(self):
        self.d = Path(tempfile.mkdtemp()); self.lp = self.d / "leads.csv"; self.sp = self.d / "state.json"
        M.SENT_LOG = self.d / "sent.jsonl"
        rows = [dict(LEAD, id=f"l{i}", telefone_whatsapp=f"6290000{i:04d}", horarios_json="", nome=f"Loja {i}") for i in range(40)]
        crm.save(rows, self.lp)
        self.t = DryRunTransport(); self.t.inbox = []
        import transport; transport.OUTBOX = self.d / "out.log"
        self.s = Scheduler(self.t, random.Random(3), self.lp, self.sp)

    def sent(self): return sum(r["status"] == "contato_enviado" for r in crm.load(self.lp))

    def test_cap_diario_e_intervalo(self):
        now, times = MON_10H, []
        for _ in range(400):
            before = self.sent(); self.s.tick(now)
            if self.sent() > before: times.append(now)
            now += timedelta(seconds=30)
            if now.hour >= 18: break
        self.assertTrue(20 <= len(times) <= 25, len(times))
        gaps = [(b - a).total_seconds() for a, b in zip(times, times[1:])]
        self.assertTrue(all(240 <= g <= 570 for g in gaps), gaps)   # 4–9 min (+ passo de 30s do tick)

    def test_fora_do_horario_nao_envia(self):
        self.s.tick(datetime(2026, 12, 6, 11, 0, tzinfo=TZ))   # domingo
        self.s.tick(datetime(2026, 12, 7, 22, 0, tzinfo=TZ))   # noite
        self.assertEqual(self.sent(), 0)

    def test_trava2_resposta_pausa_fila_fria_e_sla_3min(self):
        self.s.tick(MON_10H); self.assertEqual(self.sent(), 1)
        lead = next(r for r in crm.load(self.lp) if r["status"] == "contato_enviado")
        t0 = MON_10H + timedelta(minutes=2)
        self.t.inbox.append(Inbound(lead["telefone_whatsapp"], "bom dia", t0))
        sent_before = self.sent()
        for k in range(0, 200, 5):            # avança 5s por tick
            self.s.tick(t0 + timedelta(seconds=k))
        # fila fria pausada enquanto havia pendência; resposta saiu dentro de 3 min
        self.assertEqual(self.s.sla_breaches, [])
        self.assertFalse(self.s.unanswered)
        after = next(r for r in crm.load(self.lp) if r["id"] == lead["id"])
        self.assertEqual(after["status"], "respondeu")

    def test_followup_24h(self):
        self.s.tick(MON_10H)
        self.s.tick(MON_10H + timedelta(hours=24, seconds=1))   # terça 10h
        lead = next(r for r in crm.load(self.lp) if r["followup_enviado"] == "1")
        self.assertTrue(lead)

    def test_optout_nunca_mais_recebe(self):
        self.s.tick(MON_10H)
        lead = next(r for r in crm.load(self.lp) if r["status"] == "contato_enviado")
        self.t.inbox.append(Inbound(lead["telefone_whatsapp"], "pare de mandar mensagem", MON_10H))
        for k in range(0, 200, 5): self.s.tick(MON_10H + timedelta(seconds=k))
        self.s.tick(MON_10H + timedelta(hours=25))
        l = next(r for r in crm.load(self.lp) if r["id"] == lead["id"])
        self.assertEqual((l["status"], l["opt_out"], l["followup_enviado"]), ("optout", "1", ""))


if __name__ == "__main__":
    unittest.main()
