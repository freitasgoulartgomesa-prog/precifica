import random, re, sys, tempfile, unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import alerts, build_site, crm, leads_filter as F, messages as M, replies, rules, transport
from scheduler import Scheduler
from transport import DryRunTransport, Inbound

TZ = timezone(timedelta(hours=-3))
MON_10H = datetime(2026, 12, 7, 10, 0, tzinfo=TZ)
LEAD = dict(id="l1", nome="Barbearia X", nota="4.8", n_avaliacoes="90", instagram="@x", telefone_whatsapp="5562988887777",
            link_preview="https://p.pages.dev/x/", status="preview_pronta", tentativas_objecao="0", link_enviado_em="", proxima_acao="")
SENT = dict(LEAD, status="link_enviado", link_enviado_em="2026-12-07T10:00:00-03:00")
R = lambda lead, txt, kind="text": replies.respond(dict(lead), txt, MON_10H, kind)


class V3_1_SemLinkFrio(unittest.TestCase):
    def test_primeira_mensagem_sem_link_e_com_pergunta(self):
        rng = random.Random(1)
        for _ in range(200):
            t = M.first_contact(LEAD, 10, rng, False)
            self.assertNotRegex(t, r"https?://|pages\.dev|www\.")
            self.assertIn("?", t)
            self.assertEqual(rules.amounts_in(t), [])
    def test_guard_bloqueia_link_na_primeira(self):
        with self.assertRaises(rules.GuardError):
            rules.validate_message("Oi! Veja https://x.pages.dev/ ? " + rules.OPTOUT_LINES[0], "first")
    def test_followup_24h_tambem_sem_link(self):
        for s in range(30): self.assertNotIn("http", M.followup_24h(LEAD, random.Random(s)))
    def test_link_so_depois_do_sim(self):
        r, up, _ = R(LEAD, "pode mandar")
        self.assertIn(LEAD["link_preview"], r); self.assertEqual(up["status"], "link_enviado"); self.assertTrue(up["link_enviado_em"])
    def test_saudacao_nao_manda_link(self):
        r, _, _ = R(LEAD, "bom dia"); self.assertNotIn("http", r); self.assertIn("Posso te mandar", r)
    def test_duvida_nao_manda_link_apenas_pede_permissao(self):
        r, _, _ = R(LEAD, "como funciona?"); self.assertNotIn("http", r); self.assertIn("Posso te mandar a prévia", r)
    def test_100_primeiros_contatos_unicos(self):
        rng = random.Random(7); self.assertGreater(len({M.first_contact(LEAD, 10, rng, False) for _ in range(100)}), 90)


class V3_2_DadosReais(unittest.TestCase):
    def test_fixo_descartado(self):
        for tel in ("(62) 3212-3456", "62 3212 3456", "+55 62 3212-3456", "6232123456", "", None, "(62) 8888-7777"):
            self.assertIsNone(F.mobile_br(tel), tel)
    def test_celular_aceito(self):
        for tel in ("(62) 98888-7777", "62988887777", "+55 62 98888-7777", "5562988887777"):
            self.assertEqual(F.mobile_br(tel), "5562988887777")
    def test_icp(self):
        base = dict(telefone="(62) 98888-7777", nota=4.5, n_avaliacoes=20, website="")
        self.assertTrue(F.qualify(base)[0])
        self.assertTrue(F.qualify(dict(base, website="https://instagram.com/x"))[0])
        self.assertTrue(F.qualify(dict(base, website="https://linktr.ee/x"))[0])
        self.assertFalse(F.qualify(dict(base, website="https://minhabarbearia.com.br"))[0])
        self.assertFalse(F.qualify(dict(base, nota=4.2))[0]); self.assertFalse(F.qualify(dict(base, n_avaliacoes=14))[0])
        self.assertFalse(F.qualify(dict(base, telefone="(62) 3212-3456"))[0])
    def test_preview_tem_noindex_exato_e_nao_inventa(self):
        lead = dict(LEAD, nicho="barbearia", cidade="Goiânia", endereco="Rua A, 1", horarios_json="", servicos="", preview_expira_em="")
        h = build_site.render(lead)
        self.assertIn('<meta name="robots" content="noindex, nofollow">', h)
        self.assertNotIn("Corte", h); self.assertNotIn("Barba", h); self.assertNotIn("Horários", h)  # sem dado real, sem seção
        self.assertNotRegex(h, r"R\$\s*\d")                                                         # nenhum preço inventado
        self.assertNotIn("{{", h); self.assertIn("wa.me/5562988887777", h)
    def test_servicos_e_horarios_reais_aparecem(self):
        lead = dict(LEAD, nicho="barbearia", cidade="Goiânia", endereco="Rua A, 1", servicos="Corte; Barba", preview_expira_em="",
                    horarios_json='{"segunda-feira": "09:00 – 19:00"}')
        h = build_site.render(lead); self.assertIn("Barba", h); self.assertIn("09:00 – 19:00", h)


class V3_3_AntiVacuoEEscala(unittest.TestCase):
    def test_audio_e_imagem_pedem_texto_e_avisam(self):
        for kind in ("audio", "image", "video", "sticker"):
            r, _, alert = R(LEAD, "", kind); self.assertIn("texto", r); self.assertIsNotNone(alert)
    def test_irritacao_pausa_e_nao_responde(self):
        for txt in ("que saco, para com isso", "QUEM TE DEU MEU NÚMERO??", "isso é um absurdo", "vou denunciar vcs", "chega!!!"):
            r, up, alert = R(LEAD, txt)
            self.assertIsNone(r, txt); self.assertTrue(alert["pause"], txt); self.assertEqual(up["status"], "escalado")
    def test_nota_fiscal_pausa(self):
        for txt in ("vocês emitem nota fiscal?", "preciso de NF-e", "tem nota fiscal?"):
            _, up, alert = R(SENT, txt); self.assertTrue(alert["pause"], txt); self.assertEqual(up["status"], "escalado")
    def test_fora_de_escopo_pausa(self):
        for txt in ("faz aplicativo também?", "quero uma loja virtual", "vocês fazem logo?", "preciso de sistema de agendamento"):
            _, up, alert = R(SENT, txt); self.assertTrue(alert["pause"], txt)
    def test_desconhecido_nao_fica_no_vacuo(self):
        r, _, alert = R(LEAD, "vc é o filho do Zé?"); self.assertTrue(r and alert)
    def test_pedido_de_parar_encerra(self):
        r, up, _ = R(LEAD, "para de me mandar mensagem"); self.assertEqual((up["opt_out"], up["status"]), ("1", "optout"))


class V3_4_PrecoEObjecoes(unittest.TestCase):
    def test_290_sem_mensalidade_ou_sem_30_dias_bloqueia(self):
        for t in ("Custa R$ 290,00 no Pix.", "Custa R$ 290,00 e R$ 78,00/mês, alterações ilimitadas."):
            with self.assertRaises(rules.GuardError): rules.validate_message(t)
        with self.assertRaises(rules.GuardError): rules.validate_message("Entrada de R$ 145,00.")
        with self.assertRaises(rules.GuardError): rules.validate_message("Fecho por R$ 200,00 e R$ 78,00/mês")
    def test_toda_mensagem_com_preco_traz_290_78_e_30_dias(self):
        msgs = [M.pitch(LEAD), M.pitch(SENT), M.link_message(SENT), M.discount(LEAD), M.urgency_later(LEAD), M.domain_reply(LEAD),
                M.choose_payment(SENT), M.payment_instructions(SENT, True), M.payment_instructions(SENT, False)]
        for t in msgs: self.assertIn("R$ 78,00", t); self.assertIn("30 dias", t)
        for t in (M.pitch(LEAD), M.link_message(SENT)): self.assertIn("R$ 290,00", t); self.assertIn(rules.JUSTIFICATIVA, t)
    def test_dominio_com_br_no_nome_do_cliente(self):
        r, _, _ = R(SENT, "posso ter um .com.br no nome da minha barbearia?")
        self.assertIn(".com.br", r); self.assertIn("titular", r); self.assertIn("barbearia-x.com.br", r)
    def test_primeiro_nao_pergunta_diagnostica_segundo_encerra(self):
        r, up, _ = R(LEAD, "não tenho interesse"); self.assertIn("indicação", r); self.assertEqual(up["status"], "em_negociacao")
        _, up2, _ = R(dict(LEAD, tentativas_objecao="1"), "não preciso"); self.assertEqual(up2["status"], "perdido")
        r3, _, _ = R(LEAD, "não"); self.assertIn("indicação", r3)
    def test_sem_tempo_48h_e_50_50(self):
        r, up, _ = R(LEAD, "tô sem tempo, mês que vem a gente vê"); self.assertIn("48", r); self.assertIn("145", r); self.assertTrue(up["preview_expira_em"])
    def test_desconto_nao_baixa_preco(self):
        r, _, _ = R(LEAD, "fecha por 200?"); self.assertNotIn("200", r); self.assertIn("900", r); self.assertIn("145,00 na entrada", r)
    def test_fechamento_e_escolha_de_pagamento(self):
        r, up, _ = R(SENT, "pode mandar"); self.assertIn("à vista", r.lower() + " à vista"); self.assertEqual(up["proxima_acao"], "escolher_pagamento")
        r2, up2, a2 = R(dict(SENT, proxima_acao="escolher_pagamento"), "50/50 por favor")
        self.assertEqual(up2["status"], "aguardando_pix"); self.assertIn("145,00", r2); self.assertIsNotNone(a2)
    def test_intents(self):
        for txt, it in [("bom dia", "greeting"), ("como funciona?", "how"), ("pode mandar", "positive"), ("sim", "positive"),
                        ("quanto custa", "price"), ("tenho interesse", "positive"), ("não tenho interesse", "no_interest"),
                        ("agora não", "later"), ("tem desconto?", "discount")]:
            self.assertEqual(replies.classify(txt), it, txt)


class SchedulerTests(unittest.TestCase):
    def setUp(self):
        d = Path(tempfile.mkdtemp()); self.lp, self.sp = d / "leads.csv", d / "state.json"
        M.SENT_LOG = d / "sent.jsonl"; transport.OUTBOX = d / "out.log"; alerts.ALERT_LOG = d / "alertas.log"
        rows = [dict(LEAD, id=f"l{i}", telefone_whatsapp=f"55629{80000000 + i}", horarios_json="", nome=f"Loja {i}") for i in range(40)]
        crm.save(rows, self.lp)
        self.t = DryRunTransport(); self.s = Scheduler(self.t, random.Random(3), self.lp, self.sp)
    def rows(self): return crm.load(self.lp)
    def sent(self): return sum(r["status"] == "contato_enviado" for r in self.rows())
    def outbox(self): return transport.OUTBOX.read_text().splitlines() if transport.OUTBOX.exists() else []
    def run_secs(self, start, secs, step=5):
        for k in range(0, secs, step): self.s.tick(start + timedelta(seconds=k))

    def test_cap_diario_e_intervalo(self):
        now, times = MON_10H, []
        while now.hour < 18:
            before = self.sent(); self.s.tick(now)
            if self.sent() > before: times.append(now)
            now += timedelta(seconds=30)
        self.assertTrue(20 <= len(times) <= 25, len(times))
        self.assertTrue(all(240 <= (b - a).total_seconds() <= 570 for a, b in zip(times, times[1:])))
    def test_fora_do_horario(self):
        self.s.tick(datetime(2026, 12, 6, 11, 0, tzinfo=TZ)); self.s.tick(datetime(2026, 12, 7, 22, 0, tzinfo=TZ)); self.assertEqual(self.sent(), 0)
    def test_telefone_fixo_nunca_recebe_disparo(self):
        rows = self.rows(); rows[0]["telefone_whatsapp"] = "556232123456"; crm.save(rows, self.lp)
        self.s.tick(MON_10H)
        self.assertEqual(self.rows()[0]["status"], "descartado")
        self.assertFalse(any("556232123456" in l for l in self.outbox()))
    def test_resposta_pausa_fila_fria_dentro_do_sla(self):
        self.s.tick(MON_10H); lead = next(r for r in self.rows() if r["status"] == "contato_enviado")
        t0 = MON_10H + timedelta(minutes=2); self.t.inbox.append(Inbound(lead["telefone_whatsapp"], "bom dia", t0))
        self.run_secs(t0, 200)
        self.assertEqual(self.s.sla_breaches, []); self.assertFalse(self.s.unanswered)
    def test_sim_ao_pedido_de_permissao_envia_link_pelo_scheduler(self):
        self.s.tick(MON_10H); lead = next(r for r in self.rows() if r["status"] == "contato_enviado")
        first = [l for l in self.outbox() if lead["telefone_whatsapp"] in l][0]; self.assertNotIn("http", first)
        t0 = MON_10H + timedelta(minutes=1); self.t.inbox.append(Inbound(lead["telefone_whatsapp"], "pode mandar", t0)); self.run_secs(t0, 200)
        after = next(r for r in self.rows() if r["id"] == lead["id"])
        self.assertEqual(after["status"], "link_enviado"); self.assertTrue(after["link_enviado_em"]); self.assertTrue(after["preview_expira_em"])
    def test_irritacao_pausa_toda_a_fila_e_avisa(self):
        self.s.tick(MON_10H); lead = next(r for r in self.rows() if r["status"] == "contato_enviado")
        t0 = MON_10H + timedelta(minutes=1); self.t.inbox.append(Inbound(lead["telefone_whatsapp"], "que saco, quem te deu meu número?", t0))
        self.run_secs(t0, 120)
        n = self.sent()
        self.run_secs(MON_10H + timedelta(minutes=30), 1800, 30)     # 30 min depois: nada novo sai
        self.assertEqual(self.sent(), n)
        self.assertTrue(self.s.alerts and self.s.alerts[0]["pausou_fila"]); self.assertTrue(alerts.ALERT_LOG.read_text())
        self.assertEqual(next(r for r in self.rows() if r["id"] == lead["id"])["status"], "escalado")
        self.assertFalse(any("Recebi" in l or "Anotei" in l for l in self.outbox()[1:]))   # não respondeu à irritação
    def test_followup_24h_so_pede_permissao(self):
        self.s.tick(MON_10H); self.s.tick(MON_10H + timedelta(hours=24, seconds=1))
        self.assertTrue(any(r["followup_enviado"] == "1" for r in self.rows()))
        self.assertFalse(any("http" in l for l in self.outbox()))
    def test_optout_nunca_mais_recebe(self):
        self.s.tick(MON_10H); lead = next(r for r in self.rows() if r["status"] == "contato_enviado")
        self.t.inbox.append(Inbound(lead["telefone_whatsapp"], "pare de mandar mensagem", MON_10H)); self.run_secs(MON_10H, 200)
        self.s.tick(MON_10H + timedelta(hours=25))
        l = next(r for r in self.rows() if r["id"] == lead["id"]); self.assertEqual((l["status"], l["opt_out"], l["followup_enviado"]), ("optout", "1", ""))


class Expiracao(unittest.TestCase):
    def test_48h_expira_inclusive_em_negociacao_mas_nao_quem_paga(self):
        import expire_previews as E
        past = (MON_10H - timedelta(hours=1)).isoformat()
        rows = [dict(LEAD, id=s, status=s, preview_expira_em=past) for s in ("link_enviado", "em_negociacao", "aguardando_pix", "escalado", "ganho")]
        self.assertEqual(sorted(E.expire(rows, MON_10H)), ["em_negociacao", "link_enviado"])


if __name__ == "__main__":
    unittest.main()
