"""Classificador de intenção + política de resposta.
Retorna (resposta|None, updates, alerta|None). alerta = {"reason":..., "pause":bool} -> o humano é avisado."""
import re
from datetime import timedelta

import messages as M
from rules import PREVIEW_TTL_H, norm

INTENTS = [  # ordem importa
    ("optout", r"\b(pare|para de|nao me mande|nao envie|nao mande mais|spam|me tira|me remove|remover|descadastr|sair da lista)"),
    ("later", r"(sem tempo|mes que vem|semana que vem|mais pra frente|mais para frente|agora nao|depois a gente|depois eu|outra hora|depois vejo|a gente ve)"),
    ("no_interest", r"(nao tenho interesse|nao preciso|nao quero|sem interesse|nao me interessa|ja tenho site|nao obrigad|^\s*nao[\s!.]*$)"),
    ("discount", r"(desconto|fecha (por|em)|mais barato|abaixa|baixa o|tem como (fazer|baixar)|muito caro|\bcaro\b|so tenho \d+|\b\d{3} reais)"),
    ("positive", r"^\s*(pode( sim| mandar)?|pode ser|sim|claro|manda( ai| a)?|bora|fechado|fechou|topo|quero|manda ver|ok pode|beleza pode)[\s!.,?]*$|tenho interesse|gostei|pode mandar"),
    ("domain", r"(dominio|\.com\.br|endereco do site|nome do site|meu proprio site)"),
    ("price", r"(quanto|valor|preco|custa|investimento)"),
    ("how", r"(como funciona|como e que|como eh|explica|me conta|o que e isso|como que)"),
    ("greeting", r"^\s*(oi+|ola|bom dia|boa tarde|boa noite|opa|e ai|tudo bem)[\s!.,?]*$"),
]
PAY_HALF = r"(145|metade|50 ?%|50/50|dividir|parcel|entrada)"
PAY_FULL = r"(a vista|de uma vez|290|integral)"

# V3 #3 — escalas humanas (pausam e avisam)
IRRITATION = r"(irritad|chato|incomod|que saco|absurdo|palhacada|ridicul|lixo|sem vergonha|quem (te )?deu (o )?meu (numero|telefone)|onde conseguiu|vou denunciar|denunci|bloque|golpe|estelionat|procon|me deixa em paz|para com isso|!!{2,})"
NF = r"(nota fiscal|\bnfs?-?e?\b|emite nota|emitem nota|cupom fiscal|\bnf\b)"
SCOPE = r"(aplicativo|\bapp\b|loja virtual|e-?commerce|carrinho|pagamento online|sistema|agendamento online|logo(tipo)?\b|trafego|anuncio|google ads|meta ads|seo\b|redes sociais|gerenciar (o )?instagram|blog|email profissional|cardapio digital)"


def classify(text: str) -> str:
    t = norm(text)
    for name, pat in INTENTS:
        if re.search(pat, t):
            return name
    return "unknown"


def _irritated(text: str) -> bool:
    letters = [c for c in text if c.isalpha()]
    shouting = len(letters) >= 12 and sum(c.isupper() for c in letters) / len(letters) > 0.8
    return shouting or bool(re.search(IRRITATION, norm(text)))


def respond(lead: dict, text: str, now, kind: str = "text"):
    hour = now.hour
    t = norm(text)
    tent = int(lead.get("tentativas_objecao") or 0)
    exp48 = (now + timedelta(hours=PREVIEW_TTL_H)).astimezone().isoformat(timespec="seconds")

    # V3 #3: nunca adivinhar áudio/imagem/vídeo/figurinha
    if kind != "text":
        return (M.ask_text_only(lead, kind),
                dict(status="respondeu", proxima_acao="responder"),
                {"reason": f"lead mandou {kind}; pedi texto", "pause": False, "urgent": False})

    if re.search(INTENTS[0][1], t):  # pedido explícito para parar -> encerra na hora (LGPD/anti-ban)
        alert = {"reason": "lead pediu para parar E demonstrou irritação", "pause": True, "urgent": True} if _irritated(text) else None
        return M.optout_ack(lead), dict(status="optout", opt_out="1", proxima_acao="nenhuma", objecao_identificada="optout"), alert
    if _irritated(text):  # pausa tudo e avisa; NÃO responde (não insistir)
        return None, dict(status="escalado", proxima_acao="humano"), {"reason": "lead demonstrou irritação", "pause": True, "urgent": True}
    if re.search(NF, t):
        return M.ack_escalate(lead), dict(status="escalado", proxima_acao="humano"), {"reason": "lead perguntou sobre nota fiscal", "pause": True, "urgent": True}
    if re.search(SCOPE, t):
        return M.ack_escalate(lead), dict(status="escalado", proxima_acao="humano"), {"reason": "pedido fora do escopo (site de apresentação)", "pause": True, "urgent": True}

    intent = classify(text)
    if lead.get("proxima_acao") == "escolher_pagamento":
        if re.search(PAY_HALF, t):
            return (M.payment_instructions(lead, True), dict(status="aguardando_pix", valor_negociado="145+145", proxima_acao="cobrar_pix"),
                    {"reason": "LEAD PRONTO PARA PAGAR (50/50) — conferir Pix", "pause": False, "urgent": True})
        if re.search(PAY_FULL, t) and intent != "discount":
            return (M.payment_instructions(lead, False), dict(status="aguardando_pix", valor_negociado="290", proxima_acao="cobrar_pix"),
                    {"reason": "LEAD PRONTO PARA PAGAR (à vista) — conferir Pix", "pause": False, "urgent": True})

    if intent == "no_interest":
        if tent == 0:
            return M.diagnostic(lead), dict(status="em_negociacao", objecao_identificada="sem_interesse", tentativas_objecao=1, proxima_acao="aguardar"), None
        return M.graceful_close(lead), dict(status="perdido", objecao_identificada="sem_interesse", tentativas_objecao=tent + 1, proxima_acao="encerrar"), None
    if intent == "later":
        return M.urgency_later(lead), dict(status="em_negociacao", objecao_identificada="sem_tempo", preview_expira_em=exp48, proxima_acao="cobrar_pix"), None
    if intent == "discount":
        return M.discount(lead), dict(status="em_negociacao", objecao_identificada="desconto", valor_negociado="145+145",
                                      preview_expira_em=exp48, proxima_acao="escolher_pagamento"), None
    if intent == "domain":
        return M.domain_reply(lead), dict(status="em_negociacao", objecao_identificada="duvida", proxima_acao="aguardar"), None
    if intent == "positive":
        if not M.link_sent(lead):  # permissão concedida -> agora sim o link
            return M.link_message(lead), dict(status="link_enviado", link_enviado_em=now.astimezone().isoformat(timespec="seconds"),
                                              preview_expira_em=exp48, proxima_acao="aguardar"), None
        return (M.choose_payment(lead), dict(status="em_negociacao", proxima_acao="escolher_pagamento"),
                {"reason": "LEAD QUER FECHAR — acompanhar pagamento", "pause": False, "urgent": True})
    if intent in ("price", "how"):
        return M.pitch(lead), dict(status="em_negociacao", objecao_identificada="preco" if intent == "price" else "duvida",
                                   proxima_acao="aguardar"), None
    if intent == "greeting":
        return M.greeting_reply(lead, hour), dict(status="respondeu", proxima_acao="aguardar"), None
    return M.ack_unknown(lead), dict(status="respondeu", proxima_acao="responder"), {"reason": "mensagem não classificada", "pause": False, "urgent": False}
