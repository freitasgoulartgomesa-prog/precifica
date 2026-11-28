# Rascunho (ciclo 41, 28/11): página /torta-de-limao/. Publicar em 30/11 com /pudim/ e /brownie/: colar o dict na lista do build.py,
# opção no menu (<option value="torta-de-limao/">Torta de limão</option>), link no pudim/brownie; sitemap sai do build.
# Conta conferida com python no ciclo 41: material (56+14+4)/2 = 37,00; tempo 30/2 = 15,00; custo 52,00;
# preço 52/0,75 = 69,3333 (R$ 69,33); fatia (10) = 6,93; mínimo 52/0,95 = 54,7368 (R$ 54,74).
PAGINA = dict(slug="torta-de-limao",title="Quanto cobrar por torta de limão: calculadora",
  desc="Vai vender torta de limão no Natal ou por encomenda? Calcule o preço da torta inteira e da fatia: ingredientes, embalagem, gás, seu tempo e taxas.",
  h1="Quanto cobrar por torta de limão?",
  sub="Torta de limão é sobremesa certa na ceia e vende o ano todo. Preencha os custos de <b>uma fornada</b> e quantas tortas ela rende. No exemplo, cada torta de 24 cm sai por <b>R$ 69,33</b> (cerca de R$ 6,93 a fatia).",
  lab=["Ingredientes da fornada<small>biscoito, manteiga, leite condensado, creme de leite, limão e merengue</small>","Embalagens (base e tampa) e etiquetas","Gás do forno","Tortas que a fornada rende"],
  vals=[56,14,4,2,2,15,5,20],
  art="""<h2>Exemplo resolvido: 2 tortas de 24 cm</h2>
<p>Os números abaixo são os que já vêm preenchidos na calculadora. São um <b>exemplo</b> com preços de mercado comuns (estimativa nossa): troque pelos valores das suas notas.</p>
<ul>
<li><b>Ingredientes:</b> R$ 56,00 (biscoito 400 g R$ 10,00, manteiga 200 g R$ 12,00, 2 leites condensados R$ 14,00, 2 cremes de leite R$ 8,00, limões R$ 6,00, ovos e açúcar do merengue R$ 6,00).</li>
<li><b>Rendimento:</b> 2 tortas de 24 cm, cerca de 10 fatias cada.</li>
<li><b>Embalagem:</b> 2 bases com tampa e etiqueta a R$ 7,00 = R$ 14,00. <b>Gás:</b> base e merengue no forno, R$ 4,00.</li>
<li><b>Tempo:</b> 2 h de trabalho (base, creme, merengue, montar e embalar), a R$ 15 por hora = R$ 30,00.</li>
<li><b>Taxa da maquininha:</b> 5%. <b>Lucro do negócio:</b> 20%.</li>
</ul>
<p><b>A conta por torta:</b> material = (56,00 + 14,00 + 4,00) ÷ 2 = R$ 37,00; tempo = 30,00 ÷ 2 = R$ 15,00; custo = R$ 52,00.<br>
Preço = 52,00 ÷ (1 − 0,05 − 0,20) = 52,00 ÷ 0,75 = <b>R$ 69,33 a torta</b>.<br>
Abaixo de R$ 54,74 (52,00 ÷ 0,95) você não paga nem o material e as suas horas depois da taxa.</p>
<h2>Preço da fatia</h2>
<p>Cortando em 10 fatias, cada uma sai por cerca de <b>R$ 6,93</b>. Para vender em fatias, ponha no rendimento o total de fatias da fornada (ex.: 20) e some os potinhos no campo de embalagem.</p>
<h2>Erros comuns</h2>
<p><b>Esquecer o merengue na conta.</b> Ovos, açúcar e gás do merengue somam; ponha tudo nos ingredientes.</p>
<p><b>Usar o preço do limão na safra o ano todo.</b> O limão varia muito; faça a conta com o preço do mês.</p>
<p><b>Não cobrar a embalagem de encomenda.</b> Base com tampa para levar custa caro: ela entra no preço.</p>
<h2>Perguntas frequentes</h2>
<p><b>Quanto cobrar por uma torta de limão?</b> Faça a conta com os seus custos. No exemplo, R$ 69,33 a torta de 24 cm; com forma menor ou ingredientes mais baratos, o preço cai.</p>
<p><b>Torta de limão dura quanto tempo?</b> Na geladeira, costuma durar poucos dias. Escreva a data de fabricação e "manter refrigerado" na etiqueta.</p>
<p><b>Quanto vale a minha hora?</b> Divida quanto quer ganhar no mês pelas horas que trabalha. Ex.: R$ 2.000 ÷ 120 h ≈ R$ 16,67 por hora.</p>
<h2>Outras calculadoras</h2>
<p><a href="/precifica/pudim/">Preço de pudim</a> · <a href="/precifica/brownie/">Preço de brownie</a> · <a href="/precifica/pave/">Preço de pavê</a></p>""")
