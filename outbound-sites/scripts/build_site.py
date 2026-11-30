"""Gera dist/<slug>-<token>/index.html para cada lead com preview ativa.
Uso: python scripts/build_site.py [--only ID]   (PREVIEW_BASE_URL define o domínio)"""
import hashlib
import html
import json
import os
import re
import shutil
import sys
import unicodedata
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import crm

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / "template"
DIST = ROOT / "dist"
BASE = os.environ.get("PREVIEW_BASE_URL", "https://SEU-PROJETO.pages.dev").rstrip("/")

NICHE_DEFAULTS = {  # serviços INFERIDOS do nicho; sem inventar preços
    "barbearia": [("Corte masculino", "Degradê, social, navalhado."), ("Barba", "Modelagem e toalha quente."),
                  ("Corte + Barba", "O combo completo."), ("Sobrancelha", "Alinhamento na navalha."),
                  ("Pigmentação", "Acabamento e cobertura."), ("Corte infantil", "Atendimento com paciência.")],
}


def slugify(s: str) -> str:
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def preview_path(lead) -> str:
    token = hashlib.sha256((lead["id"] + os.environ.get("PREVIEW_SALT", "troque-me")).encode()).hexdigest()[:6]
    return f"{slugify(lead['nome'])}-{token}"


def wa_number(phone: str) -> str:
    d = re.sub(r"\D", "", phone)
    return d if d.startswith("55") else "55" + d


def e(x) -> str:
    return html.escape(str(x), quote=True)


def render(lead: dict) -> str:
    tpl = (TEMPLATE / "index.html").read_text(encoding="utf-8")
    horarios = json.loads(lead.get("horarios_json") or "{}")
    horarios_html = "".join(f'<li class="flex justify-between gap-4"><span>{e(k)}</span><span class="font-semibold">{e(v)}</span></li>'
                            for k, v in horarios.items()) or '<li>Consulte no WhatsApp</li>'
    if lead.get("servicos"):
        servs = [(s.strip(), "") for s in lead["servicos"].split(";") if s.strip()]
    else:
        servs = NICHE_DEFAULTS.get(lead.get("nicho", "barbearia"), NICHE_DEFAULTS["barbearia"])
    servs_html = "".join(f'<div class="rounded-2xl bg-white p-5 shadow-sm ring-1 ring-black/5"><h3 class="font-bold">{e(n)}</h3>'
                         f'<p class="mt-1 text-sm text-neutral-600">{e(d)}</p></div>' for n, d in servs)
    wa = wa_number(lead["telefone_whatsapp"])
    ld = {"@context": "https://schema.org", "@type": "LocalBusiness", "name": lead["nome"],
          "address": lead["endereco"], "telephone": "+" + wa,
          "aggregateRating": {"@type": "AggregateRating", "ratingValue": lead["nota"], "reviewCount": lead["n_avaliacoes"]}}
    vals = {
        "NOME": e(lead["nome"]), "CIDADE": e(lead["cidade"]), "ENDERECO": e(lead["endereco"]),
        "NOTA": e(lead["nota"]), "N_AVALIACOES": e(lead["n_avaliacoes"]), "WHATSAPP": wa,
        "MAPS_URL": e(lead.get("maps_url") or "https://www.google.com/maps/search/?api=1&query=" + e(lead["endereco"])),
        "HORARIOS": horarios_html, "SERVICOS": servs_html,
        "WA_TEXT": e("Olá! Vi o site da " + lead["nome"] + " e gostaria de agendar."),
        "JSONLD": json.dumps(ld, ensure_ascii=False).replace("</", "<\\/"),
        "EXPIRA": e(lead.get("preview_expira_em") or "em 48 horas"),
    }
    for k, v in vals.items():
        tpl = tpl.replace("{{" + k + "}}", v)
    left = re.findall(r"\{\{[A-Z_]+\}\}", tpl)
    if left:
        raise ValueError(f"placeholders sem valor: {left}")
    return tpl


def build(leads, only=None):
    shutil.rmtree(DIST, ignore_errors=True)
    DIST.mkdir(parents=True)
    (DIST / "robots.txt").write_text("User-agent: *\nDisallow: /\n")
    (DIST / "_headers").write_text("/*\n  X-Robots-Tag: noindex, nofollow\n  Referrer-Policy: no-referrer\n")
    (DIST / "index.html").write_text("<!doctype html><meta name=robots content=noindex><title>Prévias</title>")
    built = []
    for l in leads:
        if only and l["id"] != only:
            continue
        if l["status"] in ("optout", "perdido", "preview_expirada"):
            continue
        d = DIST / preview_path(l)
        d.mkdir()
        (d / "index.html").write_text(render(l), encoding="utf-8")
        if (TEMPLATE / "style.css").exists():
            shutil.copy(TEMPLATE / "style.css", d / "style.css")
        built.append((l["id"], f"{BASE}/{preview_path(l)}/"))
    return built


if __name__ == "__main__":
    only = sys.argv[sys.argv.index("--only") + 1] if "--only" in sys.argv else None
    rows = crm.load()
    for lid, url in build(rows, only):
        crm.update(rows, lid, link_preview=url)
        r = next(x for x in rows if x["id"] == lid)
        if r["status"] == "qualificado":
            r["status"] = "preview_pronta"
        print(lid, url)
    crm.save(rows)
