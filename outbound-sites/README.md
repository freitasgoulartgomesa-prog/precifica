# Máquina de prospecção e venda de sites locais — V4 (autonomia máxima, setup pronto)

> **Status: setup automatizado e testado; nada foi coletado, publicado ou enviado.** Sem credenciais e sem WhatsApp conectado não há como operar.
> O envio é *dry-run* por padrão. O envio real exige `--live` **e** o arquivo `APROVADO.flag` (a trava de segurança que você controla).
> Pasta autocontida: **nenhum arquivo do restante do repositório foi alterado.**
> A V3 **substitui** as regras anteriores (ex.: o link já não vai mais na 1ª mensagem).

## 1. Nicho e cidade

**Barbearias em Goiânia (GO).**

- **Decisão rápida:** o dono costuma ser o próprio barbeiro/sócio e responde no WhatsApp.
- **Demanda recorrente:** o cliente volta a cada 15–30 dias.
- **Muitas só têm Instagram:** o filtro "sem site próprio" é comum, e o botão de WhatsApp é o produto.
- **Mensalidade cabe:** R$ 78/mês é menos que 3 cortes.
- **Goiânia:** capital grande, muita barbearia de bairro (Setor Bueno, Marista, Jardim América, Setor Oeste) e menos agência de site que SP/RJ. Dá volume para 20–25 contatos/dia por semanas.
- **Plano B:** salões (Curitiba) ou oficinas (Belo Horizonte). Só muda a busca; o código não depende do nicho.

## 2. Ferramentas / MCPs a autorizar

Este ambiente de nuvem é efêmero: o agendador precisa rodar no seu computador ou numa VPS ligada. Aqui eu construo e testo.

| # | Ferramenta | Autorização necessária | Observação |
|---|---|---|---|
| 1 | **Cloudflare Pages** (`wrangler`) | `CLOUDFLARE_API_TOKEN` com permissão **só Pages:Edit** + `CLOUDFLARE_ACCOUNT_ID` | Um único projeto (`previews-sites`) hospeda todas as prévias. Custo R$ 0. Liberar `api.cloudflare.com`. |
| 2 | **Google Places API (New)** | `GOOGLE_PLACES_API_KEY` | Fonte **real e oficial** (nome, endereço, telefone, nota, avaliações, horários, site). Evita raspar o Maps, que viola os termos. Liberar `places.googleapis.com`. Parte de rede escrita, **ainda não testada** contra a API real. |
| 3 | **WhatsApp** | Escolha **A, B ou C** (abaixo) | O que mais afeta o risco de banimento. |
| 4 | **CRM local** | Nada (`crm/leads.csv`) | No `.gitignore`: telefones de terceiros não vão para o GitHub. |
| 5 | **Canal de alerta para você** | Escolher: push no celular, Telegram (bot) ou e-mail | Hoje os alertas só gravam em `crm/alertas.log`. Preciso de um canal real para "pausar e te avisar". |
| 6 | Variáveis | `SELLER_NAME`, `PIX_KEY`, `PREVIEW_BASE_URL`, `PREVIEW_SALT` | Não guardo em arquivo. |

**WhatsApp:**
- **A. Business Cloud API (oficial, recomendada):** sem risco de banimento por automação. O 1º contato exige *template* aprovado pela Meta (o texto "pedir permissão" cabe bem) e tem custo por conversa.
- **B. WhatsApp Web automatizado:** grátis, mas contra os termos do WhatsApp. Use chip dedicado, nunca o número principal do negócio.
- **C. Semiautomático:** o sistema deixa a mensagem pronta e você clica em enviar.

O adaptador real está em `scripts/transport.py::WhatsAppCloudTransport`, bloqueado de propósito até a sua escolha.

## 3. Estrutura do CRM (`crm/leads.csv`)

Fonte única: `scripts/crm.py::COLUMNS`. Vem só com o cabeçalho (`crm/leads.template.csv`). Escrita atômica.

| Grupo | Colunas |
|---|---|
| Identificação | `id`, `nome`, `nicho`, `cidade`, `endereco`, `telefone_whatsapp` (só celular), `google_place_id`, `maps_url`, `nota`, `n_avaliacoes`, `instagram`, `tem_site`, `horarios_json`, `servicos` (só se vier de dado real) |
| **Funil** | **`status`**, **`data_envio`**, `link_enviado_em`, **`data_ultima_interacao`**, **`proxima_acao`**, `proxima_acao_em` |
| **Prévia** | **`link_preview`**, `preview_expira_em` |
| **Vendas** | **`objecao_identificada`**, `tentativas_objecao`, `followup_enviado`, `opt_out`, `valor_negociado`, **`observacoes`** |

`status`: `novo → qualificado → preview_pronta → contato_enviado → link_enviado → em_negociacao → aguardando_pix → ganho`.
Saídas: `perdido`, `optout`, `preview_expirada`, `descartado` (telefone fixo) e **`escalado`** (humano no controle).
`link_enviado_em` vazio significa que o link nunca foi enviado: é o que garante a regra "sem link frio".

## 4. Template + Copies

**Site** (`template/index.html`, Tailwind compilado, sem CDN, mobile-first): herói com nome, nota e avaliações reais, botão de WhatsApp (também flutuante) com o número real do estabelecimento, endereço e link do Maps, JSON-LD. Nas prévias vai exatamente `<meta name="robots" content="noindex, nofollow">` (e também o header `X-Robots-Tag` e um `robots.txt` que bloqueia tudo).
**Serviços e horários só aparecem se existirem nos dados reais; sem dado, a seção some.** Preços nunca são inventados (há teste que garante: nenhum "R$" na página).
A galeria é um bloco neutro rotulado "imagens ilustrativas", pois as fotos do Google têm restrição de uso.

**Todas as copies, geradas pelo código:** [`docs/COPIES.md`](docs/COPIES.md). As principais:

*1ª mensagem (sem link, só permissão):*
```
Olá, bom dia! Aqui é o Arthur.

Encontrei a Barbearia Exemplo no Google Maps e a nota 4.8 (132 avaliações) me chamou atenção, parabéns! Notei que ainda não existe um site de vocês aparecendo nas buscas.

Montei uma prévia de como o site da Barbearia Exemplo poderia ficar. Posso te mandar o link? Leva 1 minutinho para olhar.

Sem compromisso: se não fizer sentido, é só me avisar que não mando mais nada.
```
*Se responder "pode mandar":* o link, o aviso das 48h, **R$ 290,00 + R$ 78,00/mês (só após 30 dias)**, a justificativa, a opção 50/50 e a oferta de `.com.br` no nome do cliente.

### Como cada regra V3 está implementada (todas testadas — 47 testes)

| Regra | Implementação |
|---|---|
| **#1 Sem link frio** | `validate_message(kind="first")` **bloqueia** URL, preço ou ausência de pergunta/opt-out na 1ª mensagem. O follow-up de 24h também não leva link. O link só sai quando o lead responde "sim/pode mandar". |
| **#2 Celular + dados reais** | `leads_filter.mobile_br` descarta qualquer número sem 9 depois do DDD (também reconferido no disparo). O ICP exige nota ≥ 4,3, ≥ 15 avaliações e sem site próprio (Instagram/Linktree contam como "sem site"). Só dados da Places API. `noindex, nofollow` testado. |
| **#3 Anti-vácuo e escala** | Respostas são processadas antes de qualquer disparo, **e checadas de novo imediatamente antes de cada envio frio**. Resposta em 20–90 s (SLA 3 min medido). Áudio/imagem/vídeo/figurinha: pede texto e te avisa, sem adivinhar. **Irritação, nota fiscal e fora de escopo (app, loja virtual, logo, tráfego, sistema…) pausam a fila inteira e te avisam.** Na irritação o robô **não responde**. Retomar: `python3 scripts/scheduler.py --resume`. |
| **#4 Preço e objeções** | Toda mensagem com R$ 290/145 precisa ter R$ 78,00/mês, "30 dias" e a justificativa, ou **não sai**. Valor fora da tabela (ex.: R$ 200) também bloqueia. 1º "não" → pergunta diagnóstica. "Sem tempo" → prévia removida em 48h + 50/50. Desconto → não baixa; ancora em R$ 900 e oferece 145 + 145. |
| **Anti-ban** | 15–20/dia (sorteado), intervalo aleatório 5–11 min, seg–sex 9–18h e sáb 9–13h, nenhum texto repetido. |

## O que eu precisei decidir (confirme ou corrija)

1. **Pedido explícito para parar ("pare", "não me mande mais") encerra na hora**, sem pergunta diagnóstica. O "nunca desistir no 1º não" vale para "não tenho interesse / não preciso / não". Insistir depois de um pedido para parar leva a denúncia, banimento do número e problema com a LGPD.
2. **A urgência de 48h é real.** O `expire_previews.py` tira a prévia do ar de quem está só conversando. Só ficam no ar quem está pagando, quem já fechou e quem está escalado. Para quem nunca respondeu, a prévia (que nunca foi enviada) é limpa em 72h.
3. **Domínio `.com.br`:** no V1 a mensalidade incluía "Domínio/SSL". Por isso as copies dizem que o `.com.br` no nome do cliente (com ele como titular) **já está incluído na mensalidade**. O Registro.br cobra ~R$ 40/ano e exige CPF/CNPJ do titular. **Confirme se é isso que você quer prometer.**
4. **Pausa global:** o gatilho de pausa (irritação, NF, fora de escopo) pára **toda** a fila fria até você retomar, não só aquele lead. Dá para mudar para pausar só o lead.
5. **Nota fiscal:** se você não emite NF, vale ter uma resposta pronta para quando eu te avisar.
6. **"Alterações ilimitadas":** é uma promessa aberta. Sugiro um uso razoável. A âncora "R$ 900 no mercado" é afirmação sua; vale ter 2–3 orçamentos de concorrentes à mão.

#


## V4 — Operação ponta a ponta (o que já está pronto)

**Um comando monta tudo** (`scripts/bootstrap.sh`: cria `.env` com `PREVIEW_SALT` aleatório, instala a ponte do WhatsApp, compila o CSS, confere o `wrangler`, roda os testes e o diagnóstico). O `scripts/doctor.py` diz o que está conectado e qual ação humana falta.

```
loop (scripts/pipeline.py, a cada 15 s):
  coleta diária (Places API, só se a fila < 8)  ->  caixa de entrada + respostas  ->  gerar/publicar prévias  ->  próximo contato (5–11 min, 15–20/dia)
```
- **Coleta:** celular válido, nota ≥ 4,3, ≥ 15 avaliações, sem site próprio. Rotaciona as buscas de `config/queries.txt`.
- **Prévia:** gera com `noindex, nofollow`, publica no Cloudflare Pages (`deploy_preview.sh` cria o projeto se não existir) e grava `link_preview` no CRM.
- **Contato:** a 1ª mensagem só pede permissão. O link sai após o retorno positivo.
- **WhatsApp:** `bridge/wa_bridge.js` (Baileys, só em 127.0.0.1) mostra o QR uma vez e simula "digitando…". Fica atrás de `--live` + `APROVADO.flag`. *Não pôde ser testada contra o WhatsApp real* (rede bloqueada aqui); o transporte foi testado contra um servidor falso e a ponte sobe e recusa envio sem sessão.
- **Segurança:** texto de cliente é só dado, marcado como `<UNTRUSTED_CLIENT_TEXT>` e sanitizado. Há teste proibindo `eval/exec/subprocess/os.system` no código que o processa e testes com tentativas de injeção.
- **Alertas urgentes** (Telegram opcional): só fora de escopo, NF, irritação, e lead querendo fechar/pagar. Áudio/mídia/mensagem desconhecida ficam registrados no CRM e em `crm/alertas.log`, sem te acionar.

### Colocar para rodar numa VPS/PC sempre ligado
```bash
git clone <repo> && cd precifica/outbound-sites && scripts/bootstrap.sh   # depois preencha o .env
python3 scripts/doctor.py                                                 # tudo ✅ exceto QR e APROVADO.flag
cd bridge && npm start        # escaneie o QR com o chip DEDICADO (uma vez)
touch APROVADO.flag && python3 scripts/pipeline.py --live
```
Para deixar 24/7: `deploy/*.service` (systemd). Retomar após pausa por alerta: `python3 scripts/scheduler.py --resume`.

## Como rodar manualmente
```bash
cd outbound-sites
python3 -m unittest discover -s tests            # 47 testes das travas
GOOGLE_PLACES_API_KEY=... python3 scripts/collect_places.py "barbearia em Setor Bueno, Goiânia"
python3 scripts/build_site.py                    # gera prévias dos leads "qualificado"
CLOUDFLARE_API_TOKEN=... CLOUDFLARE_ACCOUNT_ID=... scripts/deploy_preview.sh
python3 scripts/scheduler.py                     # DRY-RUN; --live só com APROVADO.flag; --resume retoma após pausa
python3 scripts/expire_previews.py               # rodar de hora em hora (cron)
```
CSS: `cd template && npx tailwindcss@3.4.17 -c tailwind.config.js -i input.css -o style.css --minify`
