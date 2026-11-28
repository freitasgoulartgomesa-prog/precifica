# Rascunho (ciclo 43, 28/11): página /bombom/. Publicar em 01/12: colar o dict na lista do build.py,
# opção no menu (<option value="bombom/">Bombom</option>), link na /trufa/ e na /cesta-de-natal/; sitemap sai do build.
# Conta conferida com python no ciclo 43: material (85+12+3)/40 = 2,50; tempo 3 h x 15 / 40 = 1,125; custo 3,625;
# preço 3,625/0,75 = 4,8333 (R$ 4,83); caixa de 6 = 29,00; mínimo 3,625/0,95 = 3,8158 (R$ 3,82).
PAGINA = dict(slug="bombom",title="Quanto cobrar por bombom recheado: calculadora",
  desc="Vai vender bombom recheado no Natal ou na Páscoa? Calcule o preço de cada um: chocolate, recheio, forminha, embalagem, seu tempo e taxas. Grátis.",
  h1="Quanto cobrar por bombom recheado?",
  sub="Bombom recheado vende muito em caixinha de presente, no Natal e o ano todo. Preencha os custos de <b>um lote</b> e quantos bombons ele rende. No exemplo, cada bombom sai por <b>R$ 4,83</b>.",
  lab=["Ingredientes do lote<small>chocolate, leite condensado, creme de leite, leite em pó, manteiga</small>","Forminhas, papel e caixinhas","Gás do fogão","Bombons que o lote rende"],
  vals=[85,12,3,40,3,15,5,20],
  art="""<h2>Exemplo resolvido: lote de 40 bombons de cerca de 25 g</h2>
<p>Os números abaixo são os que já vêm preenchidos na calculadora. São um <b>exemplo</b> com preços de mercado comuns (estimativa nossa): troque pelos valores das suas notas.</p>
<ul>
<li><b>Ingredientes:</b> R$ 85,00 (chocolate ao leite para cobertura 1 kg R$ 45,00, 2 leites condensados R$ 14,00, 2 cremes de leite R$ 8,00, leite em pó 200 g R$ 12,00, manteiga e essência R$ 6,00).</li>
<li><b>Rendimento:</b> 40 bombons de cerca de 25 g, com casca de chocolate e recheio cremoso.</li>
<li><b>Embalagem:</b> 40 forminhas e papel chumbo a R$ 0,30 = R$ 12,00. <b>Gás:</b> R$ 3,00 (recheio no fogão e banho-maria).</li>
<li><b>Tempo:</b> 3 h de trabalho (recheio, temperar o chocolate, encher as forminhas, desenformar e embrulhar), a R$ 15 por hora = R$ 45,00.</li>
<li><b>Taxa da maquininha ou Pix com taxa:</b> 5%. <b>Lucro do negócio:</b> 20%.</li>
</ul>
<p><b>A conta por bombom:</b> material = (85,00 + 12,00 + 3,00) ÷ 40 = R$ 2,50; tempo = 45,00 ÷ 40 = R$ 1,13; custo = R$ 3,63 (R$ 3,625).<br>
Preço = 3,625 ÷ (1 − 0,05 − 0,20) = 3,625 ÷ 0,75 = <b>R$ 4,83 o bombom</b>.<br>
Abaixo de R$ 3,82 (3,625 ÷ 0,95) você não paga nem o material e as suas horas depois da taxa.</p>
<h2>Caixinha de presente</h2>
<p>No Natal o bombom vende mais em caixa. No exemplo, uma caixa com 6 sai por cerca de <b>R$ 29,00</b>, mais o custo da caixa e da fita. Some a caixa (ex.: R$ 3,00) ao custo antes de dividir: (6 × 3,625 + 3,00) ÷ 0,75 = R$ 33,00 a caixa pronta.</p>
<h2>Erros comuns</h2>
<p><b>Usar o preço do chocolate nobre e cobrar como cobertura fracionada.</b> Chocolate nobre custa bem mais: troque o valor do quilo na conta e o preço sobe.</p>
<p><b>Não contar as perdas.</b> Casca que quebra e bombom que fica feio não vendem. Se perde 2 de 40, ponha 38 no rendimento.</p>
<p><b>Esquecer a embalagem de presente.</b> Caixa, fita e cartão podem custar mais que dois bombons: entram no preço da caixa.</p>
<h2>Perguntas frequentes</h2>
<p><b>Quanto cobrar por um bombom recheado?</b> Faça a conta com os seus custos. No exemplo, R$ 4,83 o bombom de 25 g com chocolate de cobertura; com chocolate nobre ou recheio de fruta o preço sobe.</p>
<p><b>Bombom precisa de geladeira?</b> Recheio cremoso dura menos fora da geladeira, ainda mais no calor. Escreva na etiqueta a data de preparo e como guardar.</p>
<p><b>Quanto vale a minha hora?</b> Divida quanto quer ganhar no mês pelas horas que trabalha. Ex.: R$ 2.000 ÷ 120 h ≈ R$ 16,67 por hora.</p>
<h2>Outras calculadoras</h2>
<p><a href="/precifica/trufa/">Preço de trufa</a> · <a href="/precifica/cesta-de-natal/">Preço de cesta de Natal</a> · <a href="/precifica/brigadeiro/">Preço de brigadeiro</a></p>""")
