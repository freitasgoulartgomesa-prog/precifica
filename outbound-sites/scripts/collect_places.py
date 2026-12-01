"""Coleta leads pela Google Places API (New) — fonte oficial, dados reais.
A parte de rede ainda não foi exercitada contra a API real (falta a chave); os filtros têm testes.
Uso: GOOGLE_PLACES_API_KEY=... python scripts/collect_places.py "barbearia em Setor Bueno, Goiânia"
"""
import json
import os
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import envload  # noqa: F401
import crm
import leads_filter as F
from rules import slugify

URL = "https://places.googleapis.com/v1/places:searchText"
FIELDS = ",".join("places." + f for f in (
    "id", "displayName", "formattedAddress", "nationalPhoneNumber", "rating", "userRatingCount",
    "websiteUri", "regularOpeningHours", "googleMapsUri", "businessStatus"))


def search(query: str, key: str, page_token=None):
    body = {"textQuery": query, "languageCode": "pt-BR", "regionCode": "BR", "pageSize": 20}
    if page_token:
        body["pageToken"] = page_token
    req = urllib.request.Request(URL, json.dumps(body).encode(), {
        "Content-Type": "application/json", "X-Goog-Api-Key": key,
        "X-Goog-FieldMask": FIELDS + ",nextPageToken"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def to_place(p: dict) -> dict:
    hours = {}
    for line in (p.get("regularOpeningHours") or {}).get("weekdayDescriptions", []):
        k, _, v = line.partition(": ")
        hours[k] = v
    site = p.get("websiteUri", "")
    return {"google_place_id": p["id"], "nome": p["displayName"]["text"], "endereco": p.get("formattedAddress", ""),
            "telefone": p.get("nationalPhoneNumber", ""), "nota": p.get("rating", 0), "n_avaliacoes": p.get("userRatingCount", 0),
            "website": site, "instagram": site if "instagram.com" in site else "",
            "maps_url": p.get("googleMapsUri", ""), "horarios_json": json.dumps(hours, ensure_ascii=False),
            "aberto": p.get("businessStatus", "OPERATIONAL") == "OPERATIONAL"}


def main(query, cidade="Goiânia", nicho="barbearia"):
    """Retorna quantos leads NOVOS entraram no CRM."""
    key = os.environ["GOOGLE_PLACES_API_KEY"]
    rows, token, kept = crm.load(), None, []
    while True:
        data = search(query, key, token)
        for p in map(to_place, data.get("places", [])):
            ok, why = F.qualify(p)
            if ok:
                kept.append(p)
            else:
                print("descartado:", p["nome"], "-", why)
        token = data.get("nextPageToken")
        if not token:
            break
    before = len(rows)
    for p in F.dedupe(kept, rows):
        rows.append({"id": "l-" + slugify(p["nome"])[:30] + "-" + p["google_place_id"][-5:], "nicho": nicho, "cidade": cidade,
                     "telefone_whatsapp": F.mobile_br(p["telefone"]), "tem_site": "0", "status": "qualificado",
                     "tentativas_objecao": "0", "servicos": "",   # serviços só entram se vierem de dado real
                     **{k: p[k] for k in ("google_place_id", "nome", "endereco", "nota", "n_avaliacoes", "instagram",
                                          "maps_url", "horarios_json")}})
    crm.save(rows)
    print(f"{len(kept)} qualificados; +{len(rows) - before} novos; CRM tem {len(rows)} leads")
    return len(rows) - before


if __name__ == "__main__":
    main(sys.argv[1])
