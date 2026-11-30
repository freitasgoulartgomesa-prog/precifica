# Rascunho (ciclo 56, 30/11): página /acai-no-copo/. Publicar em 06/12 (começo do verão).
# Colar o dict na lista do build.py, opção no menu (<option value="acai-no-copo/">Açaí no copo</option>), links em sacolé/brownie/marmita; sitemap sai do build.
# Conta conferida com python no ciclo 56: material (90+12+4)/20 = 5,30; tempo 2 h x 15 / 20 = 1,50; custo 6,80;
# preço 6,80/0,75 = 9,0667 (R$ 9,07); mínimo 6,80/0,95 = 7,1579 (R$ 7,16); sem taxa 6,80/0,80 = 8,50.
PAGINA = dict(slug="acai-no-copo",title="Quanto cobrar pelo açaí no copo (300 ml)",
  desc="Vai vender açaí no copo no verão? Calcule o preço de cada copo: polpa, acompanhamentos, copo, colher, energia, seu tempo e taxas. Grátis.",
  h1="Quanto cobrar pelo açaí no copo?",
  sub="Açaí no copo vende muito no calor, em casa, na rua ou por delivery. Preencha os custos de <b>um lote</b> e quantos copos ele rende. No exemplo, cada copo de 300 ml sai por <b>R$ 9,07</b>.",
  lab=["Ingredientes do lote<small>polpa de açaí, banana, granola, leite em pó, leite condensado</small>","Copos, tampas e colheres","Energia (liquidificador e freezer)","Copos que o lote rende"],
  vals=[90,12,4,20,2,15,5,20],
  art="""<h2>Exemplo resolvido: 20 copos de 300 ml</h2>
<p>Os números abaixo são os que já vêm preenchidos na calculadora. São um <b>exemplo</b> com preços de mercado comuns (estimativa nossa): troque pelos valores das suas notas.</p>
<ul>
<li><b>Ingredientes:</b> R$ 90,00 para 20 copos (polpa de açaí, banana, granola, leite em pó e leite condensado na medida de cada copo).</li>
<li><b>Embalagem:</b> 20 copos de 300 ml com tampa e colher = R$ 12,00. <b>Energia:</b> R$ 4,00 (liquidificador e freezer).</li>
<li><b>Tempo:</b> 2 h de trabalho (bater, montar os copos, limpar), a R$ 15 por hora = R$ 30,00.</li>
<li><b>Taxa da maquininha:</b> 5%. <b>Lucro do negócio:</b> 20%.</li>
</ul>
<p><b>A conta por copo:</b> material = (90,00 + 12,00 + 4,00) ÷ 20 = R$ 5,30; tempo = 30,00 ÷ 20 = R$ 1,50; custo = R$ 6,80.<br>
Preço = 6,80 ÷ (1 − 0,05 − 0,20) = 6,80 ÷ 0,75 = <b>R$ 9,07 o copo de 300 ml</b>.<br>
Abaixo de R$ 7,16 o copo (6,80 ÷ 0,95) você não paga nem os ingredientes e as suas horas depois da taxa.</p>
<h2>Acompanhamento extra, preço extra</h2>
<p>Morango, paçoca, creme de avelã e leite ninho encarecem o copo. Cobre cada adicional à parte (some o custo dele, divida por 0,75) em vez de pôr tudo no preço base.</p>
<h2>Erros comuns</h2>
<p><b>Esquecer o copo e a colher.</b> Num copo barato, a embalagem pesa bastante: ponha na conta.</p>
<p><b>Montar a olho.</b> Use sempre a mesma medida de polpa e de acompanhamento para o custo por copo não mudar.</p>
<p><b>Vender por delivery com o preço do balcão.</b> O app fica com uma parte: veja a <a href="/precifica/ifood/">calculadora do iFood</a>.</p>
<h2>Perguntas frequentes</h2>
<p><b>E se eu receber só em dinheiro ou Pix?</b> Tire a taxa da maquininha. No exemplo, o preço cai para 6,80 ÷ 0,80 = R$ 8,50.</p>
<p><b>Posso cobrar mais que a conta?</b> Pode. A conta dá o preço que paga tudo com lucro; se na sua região o copo vende mais caro, o preço de mercado também vale.</p>
<p><b>Quanto vale a minha hora?</b> Divida quanto quer ganhar no mês pelas horas que trabalha. Ex.: R$ 2.000 ÷ 120 h ≈ R$ 16,67 por hora.</p>
<h2>Outras calculadoras</h2>
<p><a href="/precifica/sacole-gourmet/">Sacolé gourmet</a> · <a href="/precifica/brownie/">Brownie</a> · <a href="/precifica/ifood/">iFood</a></p>""")
