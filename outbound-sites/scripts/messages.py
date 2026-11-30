"""Geração de mensagens com variação dinâmica. Toda saída passa por rules.validate_message."""
import hashlib
import json
import os
import random
from pathlib import Path

from rules import (JUSTIFICATIVA, OPTOUT_LINES, PREVIEW_TTL_H, PRICE_MONTHLY,
                   PRICE_SETUP_HALF, validate_message)

SENT_LOG = Path(__file__).resolve().parent.parent / "crm" / "sent_log.jsonl"
SELLER = os.environ.get("SELLER_NAME", "[SEU NOME]")
PIX_KEY = os.environ.get("PIX_KEY", "")


def _sauda(hour: int) -> str:
    return "bom dia" if hour < 12 else "boa tarde" if hour < 18 else "boa noite"


def _fingerprint(text: str) -> str:
    return hashlib.sha1(text.encode()).hexdigest()


def already_sent(text: str) -> bool:
    if not SENT_LOG.exists():
        return False
    fp = _fingerprint(text)
    return any(json.loads(l)["fp"] == fp for l in SENT_LOG.read_text().splitlines() if l.strip())


def record_sent(lead_id: str, text: str):
    SENT_LOG.parent.mkdir(parents=True, exist_ok=True)
    with open(SENT_LOG, "a", encoding="utf-8") as f:
        f.write(json.dumps({"lead": lead_id, "fp": _fingerprint(text)}) + "\n")


def first_contact(lead: dict, hour: int, rng: random.Random, check_unique=True) -> str:
    s = _sauda(hour)
    nome = lead["nome"]
    for _ in range(50):
        opener = rng.choice([f"Oi, {s}!", f"Olá, {s}!", f"{s.capitalize()}!", f"Opa, {s}!"])
        intro = rng.choice([f"Aqui é o {SELLER}.", f"Meu nome é {SELLER}.", f"{SELLER} por aqui."])
        hook = rng.choice([
            f"Vi a {nome} no Google (nota {lead['nota']} com {lead['n_avaliacoes']} avaliações) e achei o trabalho de vocês muito bem avaliado.",
            f"Encontrei a {nome} no Google Maps e a nota {lead['nota']} ({lead['n_avaliacoes']} avaliações) me chamou atenção, parabéns!",
            f"Pesquisando negócios bem avaliados aqui na região, apareceu a {nome}: nota {lead['nota']} em {lead['n_avaliacoes']} avaliações.",
        ])
        if lead.get("instagram"):
            gap = rng.choice([
                "Notei que hoje vocês têm o Instagram, mas ainda não um site próprio com botão direto de WhatsApp.",
                "Percebi que a divulgação está só no Instagram, sem um site próprio para quem pesquisa no Google.",
            ])
        else:
            gap = rng.choice([
                "Percebi que vocês ainda não têm um site próprio para quem pesquisa no Google.",
                "Notei que ainda não existe um site de vocês aparecendo nas buscas.",
            ])
        offer = rng.choice([
            f"Montei uma prévia de como poderia ficar: {lead['link_preview']}",
            f"Fiz uma prévia de um site para vocês, dá uma olhada: {lead['link_preview']}",
            f"Deixei uma prévia pronta aqui, é só abrir no celular: {lead['link_preview']}",
        ])
        note = rng.choice(["(As fotos são ilustrativas, só para dar ideia.)",
                           "(Fotos ilustrativas por enquanto; trocamos pelas de vocês.)"])
        optout = rng.choice(OPTOUT_LINES)
        sep = rng.choice(["\n\n", "\n\n"])
        text = sep.join([f"{opener} {intro}", f"{hook} {gap}", f"{offer} {note}", optout])
        validate_message(text, "first")
        if not check_unique or not already_sent(text):
            return text
    raise RuntimeError("não consegui gerar variação única")


def followup_24h(lead: dict, rng: random.Random) -> str:
    text = rng.choice([
        f"Oi! Só passando para avisar que a prévia da {lead['nome']} continua no ar por mais {PREVIEW_TTL_H // 2}h: {lead['link_preview']}\nSe tiver qualquer dúvida, me chama por aqui.",
        f"Oi, tudo bem? Lembrando que o link da prévia da {lead['nome']} segue ativo por mais {PREVIEW_TTL_H // 2}h: {lead['link_preview']}\nConseguiu dar uma olhada?",
    ])
    validate_message(text)
    return text


def pitch(lead: dict) -> str:
    """Resposta a 'pode mandar / como funciona / quanto custa'. Trava #1 aplicada."""
    text = (
        f"Funciona assim: eu coloco o site da {lead['nome']} no ar, com as informações e os serviços de vocês, "
        f"e o botão de WhatsApp direto para o seu número.\n\n"
        f"{JUSTIFICATIVA}\n\n"
        f"A mensalidade só começa 30 dias depois da entrega. Se quiser, o pagamento pode ser "
        f"R$ {PRICE_SETUP_HALF},00 na entrada + R$ {PRICE_SETUP_HALF},00 na entrega.\n"
        f"Quer que eu já ajuste com suas fotos e horários?"
    )
    validate_message(text)
    return text


def diagnostic(lead: dict) -> str:
    text = (
        "Tranquilo! Só por curiosidade: hoje os clientes novos chegam mais por indicação ou pelo Google/Instagram?\n"
        "Pergunto porque quem pesquisa no Google compara quem tem site e botão de WhatsApp, e quem não tem acaba fora dessa escolha."
    )
    validate_message(text)
    return text


def urgency_later(lead: dict) -> str:
    text = (
        f"Sem problema! Só um aviso: a prévia fica no servidor de testes por {PREVIEW_TTL_H} horas e depois é removida automaticamente.\n"
        f"Se preferir, já garanto a condição atual pagando só 50% (R$ {PRICE_SETUP_HALF},00 agora + R$ {PRICE_SETUP_HALF},00 na entrega, "
        f"com a mensalidade de R$ {PRICE_MONTHLY},00/mês só 30 dias depois da entrega), e eu mesmo faço todos os ajustes, "
        f"sem tomar 5 minutos do seu tempo. Faz sentido?"
    )
    validate_message(text)
    return text


def discount(lead: dict) -> str:
    text = (
        f"Entendo! Um site profissional costuma custar acima de R$ 900,00 no mercado, e aqui os R$ 290,00 já cobrem todo o "
        f"desenvolvimento personalizado — sem baixar a qualidade. O que posso fazer é facilitar: "
        f"R$ {PRICE_SETUP_HALF},00 na entrada + R$ {PRICE_SETUP_HALF},00 na entrega, e a primeira mensalidade de "
        f"R$ {PRICE_MONTHLY},00/mês só daqui a 30 dias.\n\n{JUSTIFICATIVA}\n\nPosso seguir assim?"
    )
    validate_message(text)
    return text


def graceful_close(lead: dict) -> str:
    text = ("Perfeito, respeito sua decisão! Se um dia fizer sentido, é só me chamar por aqui. "
            "Sucesso com a " + lead["nome"] + "!")
    validate_message(text)
    return text


def optout_ack(lead: dict) -> str:
    return "Certo, desculpe o incômodo! Não envio mais nenhuma mensagem. Sucesso!"


def payment_instructions(lead: dict, half: bool) -> str:
    valor = PRICE_SETUP_HALF if half else 290
    pix = f"Chave Pix: {PIX_KEY}" if PIX_KEY else "Já te passo a chave Pix."
    text = (f"Fechado! {pix}\nValor agora: R$ {valor},00 (implantação). "
            f"Depois da entrega, a mensalidade é de R$ {PRICE_MONTHLY},00/mês, começando só 30 dias depois. "
            f"{'Os outros R$ 145,00 ficam para a entrega. ' if half else ''}"
            f"Assim que o Pix cair, me manda aqui as fotos e confirma horários e serviços.\n\n{JUSTIFICATIVA}")
    validate_message(text)
    return text


def ack_unknown(lead: dict) -> str:
    return "Oi! Recebi sua mensagem, já te respondo em instantes."


def greeting_reply(lead: dict, hour: int) -> str:
    return (f"{_sauda(hour).capitalize()}! Tudo bem? Que bom que respondeu. "
            f"Conseguiu abrir a prévia da {lead['nome']}? {lead['link_preview']}")
