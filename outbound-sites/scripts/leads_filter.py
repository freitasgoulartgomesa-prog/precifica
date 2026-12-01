"""V3 #2 — filtro de número e de ICP. Só dados reais do Google Maps."""
import re
from urllib.parse import urlparse

import crm
from rules import ICP_MIN_RATING, ICP_MIN_REVIEWS

NOT_OWN_SITE = ("instagram.com", "facebook.com", "fb.com", "linktr.ee", "linktree", "beacons.ai",
                "bio.link", "wa.me", "api.whatsapp.com", "tiktok.com", "taplink", "campsite.bio", "lnk.bio")


def mobile_br(raw):
    """Retorna '55DD9XXXXXXXX' ou None. Descarta fixos (sem o 9 depois do DDD) e números inválidos."""
    d = re.sub(r"\D", "", raw or "")
    if len(d) == 13 and d.startswith("55"):
        d = d[2:]
    if len(d) == 11 and d[0] != "0" and d[1] != "0" and d[2] == "9":
        return "55" + d
    return None


def has_own_site(website):
    if not website:
        return False
    host = (urlparse(website if "://" in website else "//" + website).hostname or "").lower()
    return not any(host == h or host.endswith("." + h) or h in host for h in NOT_OWN_SITE)


def qualify(place: dict):
    """place: dict com nota, n_avaliacoes, website, telefone, aberto. Retorna (ok, motivo)."""
    if mobile_br(place.get("telefone")) is None:
        return False, "telefone não é celular (fixo ou inválido)"
    if float(place.get("nota") or 0) < ICP_MIN_RATING:
        return False, f"nota < {ICP_MIN_RATING}"
    if int(place.get("n_avaliacoes") or 0) < ICP_MIN_REVIEWS:
        return False, f"menos de {ICP_MIN_REVIEWS} avaliações"
    if has_own_site(place.get("website")):
        return False, "já tem site próprio"
    if place.get("aberto") is False:
        return False, "estabelecimento fechado"
    return True, ""


def dedupe(places, existing_rows=()):
    seen = {r.get("telefone_whatsapp") for r in existing_rows} | {r.get("google_place_id") for r in existing_rows}
    out = []
    for p in places:
        tel = mobile_br(p.get("telefone"))
        if tel in seen or p.get("google_place_id") in seen:
            continue
        seen.update({tel, p.get("google_place_id")})
        out.append(p)
    return out
