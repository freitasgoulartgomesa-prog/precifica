# Retomada — máquina de outbound de sites (anotado em 30/11/2026)

Tudo está pronto e testado na pasta `outbound-sites/` (PR #1, rascunho). **Nada foi coletado, publicado ou enviado.**
Para continuar amanhã, siga o roteiro da seção 2. O detalhe técnico completo está em `outbound-sites/README.md`.

## 1. Onde paramos

| Item | Estado |
|---|---|
| Código (coleta, prévia, deploy, fila, respostas, alertas) | Pronto, **47 testes passando** |
| Site/template + `noindex, nofollow` nas prévias | Pronto |
| Copies (todas) | `outbound-sites/docs/COPIES.md` |
| Setup em 1 comando + diagnóstico | `scripts/bootstrap.sh` e `scripts/doctor.py` |
| Ponte WhatsApp (Baileys) | Escrita e sobe, **nunca testada com o WhatsApp real** (rede da nuvem bloqueia) |
| Coleta Google Places | Escrita, **nunca testada com a API real** (falta a chave) |
| Envio real | **Travado**: precisa de `--live` + arquivo `APROVADO.flag` |

Resultado do diagnóstico na nuvem: 13 ok · 3 atenção · 8 bloqueado (credenciais ausentes e rede bloqueada).
O computador `DESKTOP-31918VL` aparece no Remote Control, mas não oferece pastas a sessões na nuvem (provável versão do app desatualizada). Por isso o loop precisa rodar no seu PC ou numa VPS.

## 2. Roteiro de amanhã (no PC)

**Onde rodar:** o código é Python + Node e os scripts de setup/deploy são `bash`. No Windows, use **WSL2 (Ubuntu)** (`wsl --install` no PowerShell como administrador) ou uma **VPS Ubuntu**. Não testei em Windows nativo.

1. [ ] Abrir o terminal Ubuntu (WSL) e clonar: `git clone https://github.com/freitasgoulartgomesa-prog/precifica && cd precifica && git checkout ccr-1cff01b0-p6qa9f` (ou depois de mesclar o PR, a `main`).
2. [ ] Se faltar Python 3 / Node 22: `sudo apt update && sudo apt install -y python3 curl` e instalar o Node 22 (nodejs.org).
3. [ ] `cd outbound-sites && scripts/bootstrap.sh`. Cria o `.env`, instala tudo, roda os testes e o diagnóstico.
4. [ ] Preencher o `.env` (veja a lista de credenciais abaixo).
5. [ ] `python3 scripts/doctor.py`. Só devem restar o QR e o `APROVADO.flag`.
6. [ ] **Teste de ponta a ponta em dry-run:** `python3 scripts/pipeline.py` (sem `--live`) e conferir `crm/outbox.log`.
7. [ ] **Conectar o WhatsApp:** `cd bridge && npm start`, escanear o QR com o chip **dedicado** (WhatsApp → Aparelhos conectados).
8. [ ] **Primeiro teste real, pequeno:** com `APROVADO.flag` criado, mandar para **o seu próprio número** (cadastre um lead de teste no `crm/leads.csv`), responder "pode mandar", "como funciona?", "fecha por 200?", "faz aplicativo?" e conferir cada resposta.
9. [ ] Só então: `python3 scripts/pipeline.py --live`.
10. [ ] Para deixar 24/7: `deploy/*.service` (systemd, na VPS).

## 3. O que precisa ser providenciado

| O quê | Onde conseguir | Vai em |
|---|---|---|
| Token Cloudflare (permissão **só Pages:Edit**) + ID da conta | dash.cloudflare.com → My Profile → API Tokens | `CLOUDFLARE_API_TOKEN`, `CLOUDFLARE_ACCOUNT_ID` |
| Chave Google Places API (New) com faturamento ativo | console.cloud.google.com | `GOOGLE_PLACES_API_KEY` |
| Chip/número **dedicado** de WhatsApp | você | escanear o QR |
| Seu nome e chave Pix | você | `SELLER_NAME`, `PIX_KEY` |
| (Opcional) Bot do Telegram para alertas | @BotFather | `TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID` |

Nunca cole tokens no chat nem faça commit do `.env` (já está no `.gitignore`).

## 4. Decisões já tomadas (não mexer sem avisar)

- **Nicho/cidade:** barbearias em Goiânia (buscas por bairro em `outbound-sites/config/queries.txt`).
- **Preço (inviolável):** R$ 290,00 de implantação + R$ 78,00/mês **a partir de 30 dias**. Sempre os dois juntos, com a justificativa. Desconto: não baixa; oferece 50/50 (R$ 145 + R$ 145) e urgência de 48h.
- **Ritmo:** 15–20 novos contatos/dia, 5–11 min entre eles, seg–sex 9–18h e sáb 9–13h.
- **ICP:** celular válido (com o 9 depois do DDD), nota ≥ 4,3, ≥ 15 avaliações, sem site próprio. Só dados reais do Google; nada inventado (serviços/horários só se existirem).
- **1ª mensagem:** nunca leva link; pede permissão. O link sai depois do "sim".
- **Escala para você:** fora de escopo, NF, irritação e lead querendo fechar/pagar. Áudio/imagem: pede texto.
- **Segurança:** texto de cliente nunca é executado (marcado como `UNTRUSTED_CLIENT_TEXT`).

## 5. Pontos em aberto (responder amanhã)

1. **O `.com.br` está incluso nos R$ 78/mês?** As copies dizem que sim (o Registro.br cobra ~R$ 40/ano e exige CPF/CNPJ do titular).
2. **Você emite nota fiscal?** Preciso da resposta padrão para quando o lead perguntar.
3. **Pausa global ou só do lead** em caso de irritação/NF/fora de escopo? Hoje pausa **toda** a fila até `python3 scripts/scheduler.py --resume`.
4. **WhatsApp:** seguir com o Web via QR (risco de banimento do número) ou investir na API oficial da Meta (mais segura, exige verificação e template)? A oficial ainda não está implementada.
5. **"Alterações ilimitadas"** é uma promessa aberta. Vale definir um uso razoável.
6. **Âncora "acima de R$ 900"** vem de você. Convém ter 2–3 orçamentos de concorrentes à mão.
7. **Cobrança recorrente dos R$ 78** (Asaas/Mercado Pago) fica para uma etapa posterior; hoje é Pix manual.

## 6. Riscos para lembrar

- Automação do WhatsApp Web **viola os termos** do WhatsApp: use chip dedicado e comece devagar.
- "Pare/não me mande mais" encerra na hora (LGPD e anti-ban); "não" simples segue o playbook.
- Se o robô for pausado por alerta, **nada novo sai** até você retomar.
- Dados de leads (telefones) ficam em `crm/leads.csv`, fora do git. Não publique esse arquivo.

## 7. Mapa dos arquivos (em `outbound-sites/`)

```
README.md              plano completo + regras V1–V4
docs/COPIES.md         todas as mensagens geradas pelo código
scripts/pipeline.py    loop ponta a ponta          scripts/doctor.py     diagnóstico
scripts/scheduler.py   fila, respostas, pausas     scripts/bootstrap.sh  setup em 1 comando
scripts/replies.py     classificador + playbook    scripts/collect_places.py  coleta (Places API)
scripts/messages.py    copies + validador          scripts/build_site.py / deploy_preview.sh  prévias
scripts/rules.py       preços, limites, travas     bridge/wa_bridge.js   ponte WhatsApp (QR)
crm/leads.template.csv colunas do CRM              tests/                47 testes
```
