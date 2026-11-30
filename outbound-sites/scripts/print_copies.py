"""Gera docs/COPIES.md com todas as mensagens EXATAMENTE como o código as produz (lead fictício)."""
import random, sys
from pathlib import Path
from datetime import datetime, timezone
sys.path.insert(0, str(Path(__file__).resolve().parent))
import messages as M, replies

M.SELLER = "Arthur"
L = dict(id="x", nome="Barbearia Exemplo", nota="4.8", n_avaliacoes="132", instagram="@exemplo", link_preview="https://previews-sites.pages.dev/barbearia-exemplo-d04c15/",
         link_enviado_em="", tentativas_objecao="0", proxima_acao="")
SENT = dict(L, link_enviado_em="x")
now = datetime(2026, 12, 7, 10, 0, tzinfo=timezone.utc)
rng = random.Random(11)


def block(title, text):
    return f"### {title}\n```\n{text}\n```\n"


def reply(lead, txt, kind="text"):
    r, up, al = replies.respond(dict(lead), txt, now, kind)
    return (r or "(silêncio: não responde)") + (f"\n\n[ALERTA ao humano: {al['reason']} | pausa a fila: {al['pause']}]" if al else "")


out = ["# Copies (geradas pelo código)\n",
       "## Cadência\n",
       block("1) Primeiro contato — variação A (SEM link, pede permissão)", M.first_contact(L, 10, rng, False)),
       block("1) Primeiro contato — variação B", M.first_contact(L, 14, rng, False)),
       block("1) Primeiro contato — lead sem Instagram", M.first_contact(dict(L, instagram=""), 9, rng, False)),
       block("2) Follow-up após 24h (SEM link)", M.followup_24h(L, rng)),
       block('3) Lead: "pode mandar" → só agora o link + preço', reply(L, "pode mandar")),
       "## Respostas e objeções\n",
       block('"bom dia"', reply(L, "bom dia")),
       block('"como funciona?" (antes do link)', reply(L, "como funciona?")),
       block('"quanto custa?" (depois do link)', reply(SENT, "quanto custa?")),
       block('"posso ter um .com.br no nome da minha barbearia?"', reply(SENT, "posso ter um .com.br no nome da minha barbearia?")),
       block('"não tenho interesse" (1º não)', reply(L, "não tenho interesse")),
       block('"não preciso" (2º não)', reply(dict(L, tentativas_objecao="1"), "não preciso")),
       block('"tô sem tempo, mês que vem a gente vê"', reply(L, "tô sem tempo, mês que vem a gente vê")),
       block('"fecha por 200?"', reply(SENT, "fecha por 200?")),
       block('"pode mandar" depois do link (fechamento)', reply(SENT, "pode mandar")),
       block('"50/50 por favor"', reply(dict(SENT, proxima_acao="escolher_pagamento"), "50/50 por favor")),
       "## Escalas humanas (pausam e avisam)\n",
       block("Áudio", reply(L, "", "audio")),
       block("Imagem", reply(L, "", "image")),
       block('"vocês emitem nota fiscal?"', reply(SENT, "vocês emitem nota fiscal?")),
       block('"faz aplicativo também?"', reply(SENT, "faz aplicativo também?")),
       block('"que saco, quem te deu meu número?"', reply(L, "que saco, quem te deu meu número?")),
       block('"para de me mandar mensagem"', reply(L, "para de me mandar mensagem"))]
Path(__file__).resolve().parent.parent.joinpath("docs").mkdir(exist_ok=True)
Path(__file__).resolve().parent.parent.joinpath("docs", "COPIES.md").write_text("\n".join(out), encoding="utf-8")
print("docs/COPIES.md gerado")
