"""Regras invioláveis do negócio + travas anti-erro. Fonte única de verdade."""
import re
import unicodedata

# --- Preços (REGRA INVIOLÁVEL) ---
PRICE_SETUP = 290
PRICE_SETUP_HALF = 145
PRICE_MONTHLY = 78
PRICE_MARKET_ANCHOR = 900          # "um site profissional custa acima de R$ 900"
ALLOWED_AMOUNTS = {PRICE_SETUP, PRICE_SETUP_HALF, PRICE_MONTHLY, PRICE_MARKET_ANCHOR}

# --- Prazos ---
PREVIEW_TTL_H = 48                 # a prévia É removida de verdade após 48h (urgência real)
PREVIEW_UNSHARED_TTL_H = 72        # prévia que nunca foi enviada (lead não respondeu) é limpa após 72h
FOLLOWUP_AFTER_H = 24
MONTHLY_STARTS_AFTER_DAYS = 30
REPLY_SLA_S = 180                  # Trava #2: responder em até 3 min

# --- Anti-ban ---
DAILY_MIN, DAILY_MAX = 15, 20
GAP_MIN_S, GAP_MAX_S = 5 * 60, 11 * 60
# (dia da semana 0=seg, hora_inicio, hora_fim) — horário comercial local
SEND_WINDOWS = [(d, 9, 18) for d in range(5)] + [(5, 9, 13)]

# --- ICP ---
ICP_MIN_RATING = 4.3
ICP_MIN_REVIEWS = 15

# Frase obrigatória de justificativa da mensalidade (Trava #1)
JUSTIFICATIVA = (
    "R$ 290,00 para colocar tudo no ar personalizado com suas fotos e serviços, "
    "e apenas R$ 78,00/mês para manter hospedagem rápida, segurança e alterações "
    "ilimitadas sempre que você precisar mudar preço, horário ou foto direto pelo WhatsApp."
)

OPTOUT_LINES = [
    "Sem compromisso: se não fizer sentido, é só me avisar que não mando mais nada.",
    "Se não for do seu interesse, é só dizer e eu não te incomodo mais.",
    "Caso não queira, me avise com um 'não' e eu paro por aqui, sem problema.",
]


def slugify(s: str) -> str:
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def sanitize_inbound(text) -> str:
    """Texto de cliente é NÃO CONFIÁVEL: só vira dado (classificação por regex e registro). Nunca é executado,
    interpolado em shell/HTML/prompt. Aqui removemos caracteres de controle e limitamos o tamanho."""
    t = "".join(c for c in str(text or "") if c == "\n" or (c.isprintable()))
    return t[:2000]


def untrusted(text: str) -> str:
    """Marca o texto do cliente em logs/alertas/observações."""
    return f"<UNTRUSTED_CLIENT_TEXT>{sanitize_inbound(text)}</UNTRUSTED_CLIENT_TEXT>"


def norm(text: str) -> str:
    t = unicodedata.normalize("NFKD", text.lower())
    return "".join(c for c in t if not unicodedata.combining(c))


_AMOUNT = re.compile(r"r\$\s*([\d.]+)(?:,(\d{2}))?", re.I)
_MONTHLY = re.compile(r"78(?:,00)?\s*(?:/|por |ao |a cada )\s*m[eê]s", re.I)


def amounts_in(text: str):
    out = []
    for m in _AMOUNT.finditer(text):
        out.append(int(m.group(1).replace(".", "")))
    return out


class GuardError(ValueError):
    pass


def validate_message(text: str, kind: str = "generic") -> None:
    """Toda mensagem passa aqui antes de sair. Levanta GuardError se violar uma trava."""
    if re.search(r"\{\{|\}\}|\{[a-z_]+\}", text):
        raise GuardError("placeholder não preenchido")
    amts = amounts_in(text)
    bad = [a for a in amts if a not in ALLOWED_AMOUNTS]
    if bad:
        raise GuardError(f"valor fora da tabela: {bad}")
    # TRAVA #1: qualquer preço de implantação exige a mensalidade na MESMA mensagem
    if any(a in (PRICE_SETUP, PRICE_SETUP_HALF) for a in amts) and not _MONTHLY.search(text):
        raise GuardError("TRAVA #1: preço de implantação sem R$ 78,00/mês na mesma mensagem")
    if PRICE_SETUP in amts and "ilimitad" not in norm(text):
        raise GuardError("TRAVA #1: faltou justificar a mensalidade (benefício prático)")
    if any(a in (PRICE_SETUP, PRICE_SETUP_HALF) for a in amts) and "30 dias" not in text:
        raise GuardError("V3 #4: preço sem informar que a mensalidade começa após 30 dias")
    if kind == "first":
        # V3 #1: nenhum link frio na 1ª mensagem — só pedir permissão
        if re.search(r"https?://|www\.|\.pages\.dev|\.vercel\.app|\.com\b|\.br\b", text, re.I):
            raise GuardError("V3 #1: link na primeira mensagem")
        if "?" not in text:
            raise GuardError("V3 #1: primeira mensagem precisa pedir permissão (pergunta)")
        if not any(line in text for line in OPTOUT_LINES):
            raise GuardError("primeiro contato sem frase de opt-out")
        if amts:
            raise GuardError("primeiro contato não deve citar preço")
