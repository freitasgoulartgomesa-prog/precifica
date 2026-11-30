"""Classificador de intenção + política de resposta (Travas #1, #2 e #3)."""
import re
from rules import norm
import messages as M

INTENTS = [  # ordem importa
    ("optout", r"\b(pare|para de|nao me mande|nao envie|nao mande mais|spam|denunci|me tira|me remove|remover|descadastr|sair da lista|bloque)"),
    ("discount", r"(desconto|fecha (por|em)|mais barato|abaixa|baixa o|tem como (fazer|baixar)|muito caro|\bcaro\b|so tenho \d+|\b\d{3} reais)"),
    ("later", r"(sem tempo|mes que vem|semana que vem|mais pra frente|mais para frente|agora nao|depois a gente|depois eu|outra hora|depois vejo|a gente vê|a gente ve)"),
    ("no_interest", r"(nao tenho interesse|nao preciso|nao quero|sem interesse|nao me interessa|ja tenho site|nao obrigad)"),
    ("positive", r"(pode mandar|pode sim|bora|quero|tenho interesse|gostei|fechado|fechou|topo|manda ai|manda a)"),
    ("price", r"(quanto|valor|preco|custa|investimento)"),
    ("how", r"(como funciona|como e que|como eh|explica|me conta|o que e isso|como que)"),
    ("greeting", r"^\s*(oi+|ola|bom dia|boa tarde|boa noite|opa|e ai|tudo bem)[\s!.,?]*$"),
]


def classify(text: str) -> str:
    t = norm(text)
    for name, pat in INTENTS:
        if re.search(pat, t):
            return name
    return "unknown"


def respond(lead: dict, text: str, hour: int):
    """Retorna (resposta|None, updates_do_lead, notificar_humano: bool)."""
    intent = classify(text)
    tent = int(lead.get("tentativas_objecao") or 0)

    if intent == "optout":  # sai imediatamente — exceção legítima à Trava #3 (LGPD/anti-ban)
        return M.optout_ack(lead), dict(status="optout", opt_out="1", proxima_acao="nenhuma",
                                        objecao_identificada="optout"), False
    if intent == "no_interest":
        if tent == 0:
            return M.diagnostic(lead), dict(status="em_negociacao", objecao_identificada="sem_interesse",
                                            tentativas_objecao=1, proxima_acao="aguardar"), False
        return M.graceful_close(lead), dict(status="perdido", objecao_identificada="sem_interesse",
                                            tentativas_objecao=tent + 1, proxima_acao="encerrar"), False
    if intent == "later":
        return M.urgency_later(lead), dict(status="em_negociacao", objecao_identificada="sem_tempo",
                                           proxima_acao="cobrar_pix"), False
    if intent == "discount":
        return M.discount(lead), dict(status="em_negociacao", objecao_identificada="desconto",
                                      valor_negociado="145+145", proxima_acao="cobrar_pix"), False
    if intent in ("positive", "price", "how"):
        obj = "preco" if intent == "price" else "duvida" if intent == "how" else lead.get("objecao_identificada") or "nenhuma"
        return M.pitch(lead), dict(status="em_negociacao", objecao_identificada=obj,
                                   proxima_acao="cobrar_pix"), False
    if intent == "greeting":
        return M.greeting_reply(lead, hour), dict(status="respondeu", proxima_acao="aguardar"), False
    # desconhecido: nunca fica no vácuo — ack imediato + humano assume
    return M.ack_unknown(lead), dict(status="respondeu", proxima_acao="responder"), True
