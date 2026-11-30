"""Copies. V3: 1ª mensagem NUNCA leva link; o link só sai depois do "sim" do lead.
Toda saída passa por rules.validate_message."""
import hashlib
import json
import os
import random
from pathlib import Path

from rules import (JUSTIFICATIVA, OPTOUT_LINES, PREVIEW_TTL_H, PRICE_MONTHLY, PRICE_SETUP_HALF,
                   slugify, validate_message)

SENT_LOG = Path(__file__).resolve().parent.parent / "crm" / "sent_log.jsonl"
SELLER = os.environ.get("SELLER_NAME", "[SEU NOME]")
PIX_KEY = os.environ.get("PIX_KEY", "")


def _sauda(hour: int) -> str:
    return "bom dia" if hour < 12 else "boa tarde" if hour < 18 else "boa noite"


def _fp(text: str) -> str:
    return hashlib.sha1(text.encode()).hexdigest()


def already_sent(text: str) -> bool:
    if not SENT_LOG.exists():
        return False
    fp = _fp(text)
    return any(json.loads(l)["fp"] == fp for l in SENT_LOG.read_text().splitlines() if l.strip())


def record_sent(lead_id: str, text: str):
    SENT_LOG.parent.mkdir(parents=True, exist_ok=True)
    with open(SENT_LOG, "a", encoding="utf-8") as f:
        f.write(json.dumps({"lead": lead_id, "fp": _fp(text)}) + "\n")


def link_sent(lead: dict) -> bool:
    return bool(lead.get("link_enviado_em"))


# ---------- 1º contato e follow-up: só pedem permissão (SEM link) ----------
def first_contact(lead: dict, hour: int, rng: random.Random, check_unique=True) -> str:
    s, nome = _sauda(hour), lead["nome"]
    for _ in range(50):
        opener = rng.choice([f"Oi, {s}!", f"Olá, {s}!", f"{s.capitalize()}!", f"Opa, {s}!"])
        intro = rng.choice([f"Aqui é o {SELLER}.", f"Meu nome é {SELLER}.", f"{SELLER} por aqui."])
        hook = rng.choice([
            f"Vi a {nome} no Google (nota {lead['nota']} com {lead['n_avaliacoes']} avaliações) e achei o trabalho de vocês muito bem avaliado.",
            f"Encontrei a {nome} no Google Maps e a nota {lead['nota']} ({lead['n_avaliacoes']} avaliações) me chamou atenção, parabéns!",
            f"Pesquisando negócios bem avaliados aqui na região, apareceu a {nome}: nota {lead['nota']} em {lead['n_avaliacoes']} avaliações.",
        ])
        gap = rng.choice(
            ["Notei que hoje vocês têm o Instagram, mas ainda não um site próprio com botão direto de WhatsApp.",
             "Percebi que a divulgação está só no Instagram, sem um site próprio para quem pesquisa no Google."]
            if lead.get("instagram") else
            ["Percebi que vocês ainda não têm um site próprio para quem pesquisa no Google.",
             "Notei que ainda não existe um site de vocês aparecendo nas buscas."])
        ask = rng.choice([
            f"Montei uma prévia de como o site da {nome} poderia ficar. Posso te mandar o link? Leva 1 minutinho para olhar.",
            f"Cheguei a desenhar uma prévia de site para a {nome}. Posso te enviar por aqui para você dar uma olhada?",
            "Fiz uma prévia de um site para vocês, sem compromisso. Posso te mandar o link?",
        ])
        text = "\n\n".join([f"{opener} {intro}", f"{hook} {gap}", ask, rng.choice(OPTOUT_LINES)])
        validate_message(text, "first")
        if not check_unique or not already_sent(text):
            return text
    raise RuntimeError("não consegui gerar variação única")


def followup_24h(lead: dict, rng: random.Random) -> str:
    text = rng.choice([
        f"Oi! Passando só para saber se posso te mandar a prévia do site da {lead['nome']} que montei. Leva 1 minuto para olhar 🙂",
        f"Oi, tudo bem? Sobre a prévia do site da {lead['nome']} que montei: posso te enviar o link para você ver?",
    ])
    validate_message(text)
    return text


# ---------- depois do "sim" / perguntas ----------
def _price_block() -> str:
    return (f"{JUSTIFICATIVA}\n\nA mensalidade só começa {30} dias depois da entrega. Se preferir, dá para pagar "
            f"R$ {PRICE_SETUP_HALF},00 na entrada + R$ {PRICE_SETUP_HALF},00 na entrega. "
            "Se quiser domínio próprio, registramos o .com.br no nome da sua empresa, com você como titular.")


def link_message(lead: dict) -> str:
    text = (f"Show, obrigado! Segue a prévia da {lead['nome']}: {lead['link_preview']}\n"
            f"(Fotos ilustrativas por enquanto; ela fica no ar por {PREVIEW_TTL_H} horas.)\n\n"
            f"Funciona assim: eu coloco o site no ar com as informações reais de vocês e o botão de WhatsApp direto para o seu número.\n\n"
            f"{_price_block()}\n\nO que achou?")
    validate_message(text)
    return text


def pitch(lead: dict) -> str:
    """Pergunta 'como funciona / quanto custa'. Sempre traz R$ 290 + R$ 78/mês."""
    ending = ("Quer que eu já ajuste com suas fotos e horários?" if link_sent(lead)
              else "Posso te mandar a prévia que montei para você ver como ficaria?")
    text = (f"Funciona assim: eu coloco o site da {lead['nome']} no ar com as informações reais de vocês e o botão de "
            f"WhatsApp direto para o seu número.\n\n{_price_block()}\n\n{ending}")
    validate_message(text)
    return text


def domain_reply(lead: dict) -> str:
    text = (f"Dá sim! Registramos o .com.br no nome da {lead['nome']} (por exemplo {slugify(lead['nome'])}.com.br, se estiver "
            f"disponível), com você como titular, e o site passa a rodar nele. Domínio e SSL já estão incluídos na mensalidade.\n\n"
            f"{JUSTIFICATIVA}\n\nA mensalidade só começa 30 dias depois da entrega.")
    validate_message(text)
    return text


def choose_payment(lead: dict) -> str:
    text = (f"Fechado! Prefere pagar os R$ 290,00 de implantação de uma vez no Pix, ou dividir em R$ {PRICE_SETUP_HALF},00 agora "
            f"+ R$ {PRICE_SETUP_HALF},00 na entrega? Depois da entrega, a mensalidade é de R$ {PRICE_MONTHLY},00/mês, "
            f"começando só 30 dias depois. {JUSTIFICATIVA}")
    validate_message(text)
    return text


def payment_instructions(lead: dict, half: bool) -> str:
    valor = PRICE_SETUP_HALF if half else 290
    pix = f"Chave Pix: {PIX_KEY}" if PIX_KEY else "Já te passo a chave Pix."
    text = (f"Combinado! {pix}\nValor agora: R$ {valor},00 de implantação"
            f"{f' (os outros R$ {PRICE_SETUP_HALF},00 ficam para a entrega)' if half else ''}. "
            f"A mensalidade de R$ {PRICE_MONTHLY},00/mês só começa 30 dias depois da entrega. "
            f"Assim que o Pix cair, me manda aqui as fotos e confirma horários e serviços.\n\n{JUSTIFICATIVA}")
    validate_message(text)
    return text


# ---------- objeções (playbook) ----------
def diagnostic(lead: dict) -> str:
    text = ("Tranquilo! Só por curiosidade: hoje os clientes novos chegam mais por indicação ou pelo Google/Instagram?\n"
            "Pergunto porque quem pesquisa no Google compara quem tem site e botão de WhatsApp, e quem não tem acaba fora dessa escolha.")
    validate_message(text)
    return text


def urgency_later(lead: dict) -> str:
    text = (f"Sem problema! Só um aviso: a prévia fica hospedada no servidor de testes por {PREVIEW_TTL_H} horas e depois é removida automaticamente.\n"
            f"Se preferir, já garanto a condição atual pagando só 50% (R$ {PRICE_SETUP_HALF},00 agora + R$ {PRICE_SETUP_HALF},00 na entrega, "
            f"com a mensalidade de R$ {PRICE_MONTHLY},00/mês só 30 dias depois da entrega), e eu mesmo faço todos os ajustes, "
            f"sem tomar 5 minutos do seu tempo. Faz sentido?")
    validate_message(text)
    return text


def discount(lead: dict) -> str:
    text = (f"Entendo! Um site profissional costuma custar acima de R$ 900,00 no mercado, e aqui os R$ 290,00 já cobrem todo o "
            f"desenvolvimento personalizado, sem baixar a qualidade. O que posso fazer é facilitar: R$ {PRICE_SETUP_HALF},00 na entrada "
            f"+ R$ {PRICE_SETUP_HALF},00 na entrega, e a primeira mensalidade de R$ {PRICE_MONTHLY},00/mês só daqui a 30 dias.\n\n"
            f"{JUSTIFICATIVA}\n\nPosso seguir assim?")
    validate_message(text)
    return text


def graceful_close(lead: dict) -> str:
    return f"Perfeito, respeito sua decisão! Se um dia fizer sentido, é só me chamar por aqui. Sucesso com a {lead['nome']}!"


def optout_ack(lead: dict) -> str:
    return "Certo, desculpe o incômodo! Não envio mais nenhuma mensagem. Sucesso!"


# ---------- escala humana ----------
def ask_text_only(lead: dict, kind: str) -> str:
    what = "áudios" if kind == "audio" else "imagens"
    return f"Oi! Aqui eu não consigo abrir {what} agora. Pode me escrever por texto, por favor? Já te respondo."


def ack_escalate(lead: dict) -> str:
    return "Anotei! Vou confirmar isso e já te respondo por aqui."


def ack_unknown(lead: dict) -> str:
    return "Oi! Recebi sua mensagem, já te respondo em instantes."


def greeting_reply(lead: dict, hour: int) -> str:
    if link_sent(lead):
        return f"{_sauda(hour).capitalize()}! Tudo bem? Conseguiu dar uma olhada na prévia da {lead['nome']}?"
    return f"{_sauda(hour).capitalize()}! Tudo bem? Posso te mandar a prévia do site que montei para a {lead['nome']}? Leva 1 minuto."
