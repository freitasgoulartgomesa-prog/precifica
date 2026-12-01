# Rascunho (ciclo 62, 01/12): página /pizza-caseira/. Publicar em 08/12: colar o dict na lista do build.py,
# opção no menu (<option value="pizza-caseira/">Pizza caseira</option>), link na /marmita/ e na /torta-salgada/; sitemap sai do build.
# Conta conferida com python no ciclo 62: material (135+12,50+8)/5 = 31,10; tempo 3 h x 15 / 5 = 9,00; custo 40,10;
# preço 40,10/0,75 = 53,4667 (R$ 53,47); 2 pizzas = 106,93; mínimo 40,10/0,95 = 42,2105 (R$ 42,21); lucro 10%: /0,85 = 47,18.
PAGINA = dict(slug="pizza-caseira",title="Quanto cobrar por pizza caseira: calculadora",
  desc="Vai vender pizza caseira por encomenda ou delivery? Calcule o preço de cada pizza: massa, queijo, recheio, caixa, gás, seu tempo e taxas.",
  h1="Quanto cobrar por pizza caseira?",
  sub="Pizza caseira vende bem no fim de semana, por encomenda ou delivery. Preencha os custos de <b>uma fornada</b> e quantas pizzas ela rende. No exemplo, cada pizza grande sai por <b>R$ 53,47</b>.",
  lab=["Ingredientes da fornada<small>farinha, fermento, molho, queijo, recheios e temperos</small>","Caixas de pizza e etiquetas","Gás do forno","Pizzas que a fornada rende"],
  vals=[135,12.5,8,5,3,15,5,20],
  art="""<h2>Exemplo resolvido: fornada de 5 pizzas grandes</h2>
<p>Os números abaixo são os que já vêm preenchidos na calculadora. São um <b>exemplo</b> com preços de mercado comuns (estimativa nossa): troque pelos valores das suas notas.</p>
<ul>
<li><b>Ingredientes:</b> R$ 135,00 (massa: farinha 2 kg, fermento e óleo R$ 16,00; molho de tomate R$ 8,00; mussarela 2 kg R$ 80,00; calabresa e presunto R$ 25,00; orégano e azeitona R$ 6,00).</li>
<li><b>Rendimento:</b> 5 pizzas grandes de 8 pedaços.</li>
<li><b>Embalagem:</b> 5 caixas de pizza a R$ 2,50 = R$ 12,50. <b>Gás:</b> forno ligado por mais de 1 hora, R$ 8,00.</li>
<li><b>Tempo:</b> 3 h de trabalho (massa, molho, montar, assar e embalar), a R$ 15 por hora = R$ 45,00.</li>
<li><b>Taxa da maquininha:</b> 5%. <b>Lucro do negócio:</b> 20%.</li>
</ul>
<p><b>A conta por pizza:</b> material = (135,00 + 12,50 + 8,00) ÷ 5 = R$ 31,10; tempo = 45,00 ÷ 5 = R$ 9,00; custo = R$ 40,10.<br>
Preço = 40,10 ÷ (1 − 0,05 − 0,20) = 40,10 ÷ 0,75 = <b>R$ 53,47 a pizza</b>.<br>
Abaixo de R$ 42,21 (40,10 ÷ 0,95) você não paga nem o material e as suas horas depois da taxa.</p>
<h2>Promoção de 2 pizzas</h2>
<p>No exemplo, 2 pizzas saem por cerca de <b>R$ 106,93</b>. Se quiser fazer combo, tire o desconto do lucro, nunca do custo: com 10% de lucro em vez de 20%, cada pizza sai por R$ 47,18 (40,10 ÷ 0,85).</p>
<h2>Vai vender no iFood?</h2>
<p>A taxa do aplicativo é bem maior que a da maquininha. Use a <a href="/precifica/ifood/">calculadora de preço para iFood</a> para não perder dinheiro em cada pedido.</p>
<h2>Erros comuns</h2>
<p><b>Não pesar o queijo.</b> O queijo é o item mais caro. Se cada pizza leva um punhado diferente, a fornada rende menos que o previsto: pese a porção.</p>
<p><b>Cobrar o mesmo por todos os sabores.</b> Calabresa, frango com catupiry, quatro queijos e portuguesa custam diferente: faça um preço para cada sabor.</p>
<p><b>Esquecer a caixa e a entrega.</b> Caixa, sachê e a ida até o cliente entram no custo de cada pizza.</p>
<h2>Perguntas frequentes</h2>
<p><b>Quanto cobrar por uma pizza caseira?</b> Faça a conta com os seus custos. No exemplo, R$ 53,47 a pizza grande; com fornada maior ou queijo mais barato, o preço cai.</p>
<p><b>Quanto queijo vai numa pizza grande?</b> No exemplo, cerca de 400 g por pizza (2 kg para 5). Ajuste ao tamanho da sua fôrma.</p>
<p><b>Quanto vale a minha hora?</b> Divida quanto quer ganhar no mês pelas horas que trabalha. Ex.: R$ 2.000 ÷ 120 h ≈ R$ 16,67 por hora.</p>
<h2>Outras calculadoras</h2>
<p><a href="/precifica/marmita/">Preço de marmita</a> · <a href="/precifica/torta-salgada/">Preço de torta salgada</a> · <a href="/precifica/ifood/">Preço para iFood</a></p>""")
