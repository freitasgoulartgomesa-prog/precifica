# Máquina de prospecção e venda de sites locais — PLANO PARA APROVAÇÃO

> **Status: nada foi coletado, publicado ou enviado.** Todo o envio está em *dry-run* (só grava em `crm/outbox.log`).
> O envio real exige a sua aprovação **e** o arquivo `outbound-sites/APROVADO.flag`.
> Esta pasta é autocontida: **nenhum arquivo do restante do repositório foi alterado.**

## 1. Nicho e praça

**Nicho: barbearias. Cidade: Goiânia (GO).**

| Critério | Por quê |
|---|---|
| Decisão rápida | O dono costuma ser o próprio barbeiro/sócio e responde no WhatsApp, sem comitê. |
| Demanda recorrente | Cliente volta a cada 15–30 dias, então o site converte agendamento o ano todo. |
| Vive de WhatsApp + Instagram | Muitas têm só Instagram. O ICP "sem site" é comum e o botão de WhatsApp é o produto. |
| Mensalidade cabe | R$ 78/mês é menos que 3 cortes. O retorno é fácil de explicar. |
| Goiânia | Capital com mais de 1,5 mi de habitantes e muita barbearia de bairro (Setor Bueno, Marista, Jardim América, Setor Oeste), com menos agências de site que SP/RJ. Todos os bairros ficam na mesma praça, então dá volume para 20–25 contatos/dia por semanas. |

Reserva, se você preferir trocar: salões de beleza (Curitiba) ou oficinas mecânicas (Belo Horizonte). É decisão sua; o código não depende do nicho (só `NICHE_DEFAULTS` em `scripts/build_site.py`).

## 2. Ferramentas e autorizações necessárias agora

Importante: este ambiente de nuvem é efêmero. O agendador precisa rodar numa máquina que fique ligada (seu computador ou uma VPS barata). Aqui eu construo e testo.

| # | Ferramenta | O que preciso que você autorize | Observação |
|---|---|---|---|
| 1 | **Cloudflare Pages** (`wrangler`) | Conta gratuita + `CLOUDFLARE_API_TOKEN` (permissão só **Pages:Edit**) + `CLOUDFLARE_ACCOUNT_ID`. Eu sugiro criar o projeto `previews-sites`. | Todas as prévias ficam num **único** projeto (`/<slug>-<token>/`): custo R$ 0 e sem estourar o limite de projetos. Rede: liberar `api.cloudflare.com`. |
| 2 | **Coleta de leads** | **Google Places API (New)**, chave com cota gratuita (`places.googleapis.com`). | Recomendo a API oficial em vez de raspar o Google Maps pelo navegador: raspagem viola os Termos e quebra com frequência. Se preferir o navegador, preciso do navegador embutido/Chrome liberado e aceito o risco. |
| 3 | **WhatsApp** | Escolher **uma** opção (ver abaixo). | O ponto que mais afeta o risco de banimento. |
| 4 | **CRM local** | Nada a autorizar: `crm/leads.csv`. | Está no `.gitignore`: telefones de terceiros não vão para o GitHub (o repositório pode ser público). |
| 5 | Chave Pix | Variável `PIX_KEY` e `SELLER_NAME` (seu nome nas mensagens). | Não guardo em arquivo. |

**Opções de WhatsApp (preciso da sua escolha):**

- **A. WhatsApp Business Cloud API (oficial):** sem risco de banimento por automação, mas o primeiro contato frio precisa de *template* aprovado pela Meta e tem custo por conversa (centavos). Mais seguro. **É a minha recomendação.**
- **B. WhatsApp Web automatizado (Baileys/whatsmeow):** custo zero, mas contra os Termos do WhatsApp. Mesmo com 20–25/dia e intervalos aleatórios, uma denúncia pode banir o número. Use um chip dedicado, nunca o número principal do negócio.
- **C. Semiautomático:** o sistema prepara a mensagem e abre `wa.me` com o texto pronto, e você clica em enviar. Risco mínimo, mas não é autônomo.

O adaptador real fica em `scripts/transport.py::WhatsAppCloudTransport`, bloqueado de propósito até você escolher.

## 3. Estrutura do CRM (`crm/leads.csv`)

Todas as colunas estão em `scripts/crm.py::COLUMNS`. O arquivo vem só com o cabeçalho (`crm/leads.template.csv`). Escrita atômica.

| Grupo | Colunas |
|---|---|
| Identificação | `id`, `nome`, `nicho`, `cidade`, `endereco`, `telefone_whatsapp`, `google_place_id`, `maps_url`, `nota`, `n_avaliacoes`, `instagram`, `tem_site`, `horarios_json`, `servicos` |
| **Funil** | **`status`**, **`data_envio`**, **`data_ultima_interacao`**, **`proxima_acao`**, `proxima_acao_em` |
| **Prévia** | **`link_preview`**, `preview_expira_em` |
| **Vendas** | **`objecao_identificada`**, `tentativas_objecao`, `followup_enviado`, `opt_out`, `valor_negociado`, **`observacoes`** |

`status`: `novo → qualificado → preview_pronta → contato_enviado → respondeu → em_negociacao → aguardando_pix → ganho`, com saídas `perdido`, `optout` e `preview_expirada`.
`proxima_acao`: `responder | followup_24h | ajustar_preview | cobrar_pix | encerrar | aguardar`. Mensagem que o robô não entende vira `proxima_acao=responder` com nota em `observacoes`, então nenhum lead fica esquecido.

## 4. Template do site + scripts

```
outbound-sites/
├─ template/index.html        # HTML + Tailwind (mobile-first), CSS compilado em style.css (sem CDN)
├─ scripts/rules.py           # preços, prazos, limites e o VALIDADOR das travas
├─ scripts/messages.py        # mensagens com variação + pitch/objeções (tudo passa pelo validador)
├─ scripts/replies.py         # classificador de intenção + política de resposta
├─ scripts/scheduler.py       # fila: respostas > follow-ups > primeiros contatos
├─ scripts/build_site.py      # lead -> dist/<slug>-<token>/index.html
├─ scripts/deploy_preview.sh  # wrangler pages deploy (Cloudflare Pages)
├─ scripts/expire_previews.py # remove prévias após 48h (a urgência é real)
├─ scripts/transport.py       # DryRun (padrão) + gancho do WhatsApp (bloqueado)
└─ tests/test_travas.py       # 19 testes, todos passando
```

**Site:** herói com nome, nota e nº de avaliações reais, botão de WhatsApp com o número real do estabelecimento (também flutuante), serviços inferidos do nicho (**sem inventar preços**), horários, endereço + link do Maps, JSON-LD `LocalBusiness`. Faixa "Prévia de demonstração · fotos ilustrativas" e `noindex` na prévia. Verifiquei a renderização mobile (390 px) com um lead fictício.

### Como cada trava está implementada (e testada)

| Regra | Implementação |
|---|---|
| **#1 Transparência** | `rules.validate_message` roda em **toda** mensagem. Se citar R$ 290 ou R$ 145 sem "R$ 78,00/mês" na mesma mensagem, ou sem a justificativa, **levanta erro e não envia**. Valores fora da tabela (ex.: R$ 200) também bloqueiam. |
| **#2 Zero vácuo** | A resposta ao lead sai em 20–90 s (dentro dos 3 min) e **pausa a fila fria** enquanto houver resposta pendente. Mensagem que o robô não classifica recebe um aviso imediato e fica marcada para você assumir. Medimos o SLA e registramos estouros. |
| **#3 Não desistir** | 1º "não": pergunta diagnóstica + 1 frase sobre buscas locais. "Sem tempo": prévia some em 48h + opção de 50% (R$ 145). Desconto: não baixa o preço, ancora em R$ 900 e oferece 145+145 com a 1ª mensalidade em 30 dias. Sem resposta: follow-up após 24h (prévia ativa por mais 24h). |
| **Anti-ban** | Meta de 20–25 por dia (sorteada diariamente), intervalo aleatório de 4–9 min, só em horário comercial (seg–sex 9–18h, sáb 9–13h). Nenhum texto repete: dedupe por hash contra tudo que já saiu. |

### Dois ajustes que fiz e que você precisa conhecer

1. **Pedido para parar encerra na hora.** "Pare", "não me mande mais", "spam" e similares viram `optout` imediato, sem pergunta diagnóstica. Insistir depois disso é o caminho mais curto para denúncia, banimento do número e problema com a LGPD. Todo primeiro contato também traz uma frase de saída. O 2º "não" comum (depois da pergunta) encerra educadamente.
2. **Urgência de 48h é real.** `expire_previews.py` realmente tira a prévia do ar (menos para quem está em negociação/pagamento). Assim a frase "fica 48h no servidor de testes" não é blefe.

### Exemplos de saída reais (gerados pelo código)

Primeiro contato (sem preço, com saída e aviso de foto ilustrativa):
```
Bom dia! Arthur por aqui.

Encontrei a Barbearia Exemplo no Google Maps e a nota 4.8 (132 avaliações) me chamou atenção, parabéns! Notei que hoje vocês têm o Instagram, mas ainda não um site próprio com botão direto de WhatsApp.

Fiz uma prévia de um site para vocês, dá uma olhada: https://previews-sites.pages.dev/barbearia-exemplo-d04c15/ (As fotos são ilustrativas, só para dar ideia.)

Caso não queira, me avise com um 'não' e eu paro por aqui, sem problema.
```
Resposta a "pode mandar / como funciona": usa a justificativa literal de `rules.JUSTIFICATIVA` (R$ 290 **e** R$ 78/mês juntos) + opção 145 + 145.

## Pontos para decidir antes de ligar

- "Alterações ilimitadas pelo WhatsApp" é uma promessa aberta. Sugiro prever na prática um uso razoável, para um único cliente não consumir seu tempo.
- A âncora "acima de R$ 900 no mercado" é afirmação sua. Vale ter 2–3 orçamentos de concorrentes à mão se um cliente questionar.
- Cobrança: o plano usa Pix manual. Cobrar a mensalidade de R$ 78 de forma recorrente (Asaas/Mercado Pago) é uma etapa posterior.

## Como rodar (depois de aprovado)

```bash
cd outbound-sites
python3 -m unittest discover -s tests        # travas
python3 scripts/build_site.py                # gera prévias dos leads "qualificado"
CLOUDFLARE_API_TOKEN=... CLOUDFLARE_ACCOUNT_ID=... scripts/deploy_preview.sh
python3 scripts/scheduler.py                 # DRY-RUN; --live só com APROVADO.flag
```
Recompilar CSS após mudar o template: `cd template && npx tailwindcss@3.4.17 -c tailwind.config.js -i input.css -o style.css --minify`
