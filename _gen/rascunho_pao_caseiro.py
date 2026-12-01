# Rascunho (ciclo 60, 01/12): página /pao-caseiro/. Publicar em 08/12: colar o dict na lista do build.py,
# opção no menu (<option value="pao-caseiro/">Pão caseiro</option>), link na /marmita/ e na /pao-de-queijo/; sitemap sai do build.
# Conta conferida com python no ciclo 60: material (30+4,80+5)/6 = 6,6333; tempo 2,5 h x 15 / 6 = 6,25; custo 12,8833;
# preço 12,8833/0,75 = 17,1778 (R$ 17,18); 3 pães = 51,53; mínimo 12,8833/0,95 = 13,5614 (R$ 13,56); lucro 10%: /0,85 = 15,16.
PAGINA = dict(slug="pao-caseiro",title="Quanto cobrar por pão caseiro: calculadora",
  desc="Vai vender pão caseiro para fazer renda extra? Calcule o preço de cada pão: farinha, fermento, embalagem, gás, seu tempo e taxas. Grátis.",
  h1="Quanto cobrar por pão caseiro?",
  sub="Pão caseiro vende o ano todo para vizinhos, padarias de bairro e encomendas. Preencha os custos de <b>uma fornada</b> e quantos pães ela rende. No exemplo, cada pão de 500 g sai por <b>R$ 17,18</b>.",
  lab=["Ingredientes da fornada<small>farinha, fermento, açúcar, sal, óleo ou manteiga, ovos e leite</small>","Embalagens (saco com fecho) e etiquetas","Gás do forno","Pães que a fornada rende"],
  vals=[30,4.8,5,6,2.5,15,5,20],
  art="""<h2>Exemplo resolvido: fornada de 6 pães de cerca de 500 g</h2>
<p>Os números abaixo são os que já vêm preenchidos na calculadora. São um <b>exemplo</b> com preços de mercado comuns (estimativa nossa): troque pelos valores das suas notas.</p>
<ul>
<li><b>Ingredientes:</b> R$ 30,00 (farinha de trigo 3 kg R$ 15,00, fermento R$ 3,00, açúcar, sal, óleo, ovos e leite R$ 12,00).</li>
<li><b>Rendimento:</b> 6 pães de forma ou de fôrma redonda de cerca de 500 g.</li>
<li><b>Embalagem:</b> 6 sacos com fecho e etiqueta a R$ 0,80 = R$ 4,80. <b>Gás:</b> cerca de 40 min de forno, R$ 5,00.</li>
<li><b>Tempo:</b> 2 h 30 de trabalho (sovar, modelar, assar, esfriar e embalar; o tempo de crescer, em que você faz outra coisa, não entra), a R$ 15 por hora = R$ 37,50.</li>
<li><b>Taxa da maquininha:</b> 5%. <b>Lucro do negócio:</b> 20%.</li>
</ul>
<p><b>A conta por pão:</b> material = (30,00 + 4,80 + 5,00) ÷ 6 = R$ 6,63; tempo = 37,50 ÷ 6 = R$ 6,25; custo = R$ 12,88.<br>
Preço = 12,88 ÷ (1 − 0,05 − 0,20) = 12,88 ÷ 0,75 = <b>R$ 17,18 o pão</b>.<br>
Abaixo de R$ 13,56 (12,88 ÷ 0,95) você não paga nem o material e as suas horas depois da taxa.</p>
<h2>Leve 3</h2>
<p>No exemplo, 3 pães saem por cerca de <b>R$ 51,53</b>. Se quiser dar desconto para quem leva mais, tire do lucro, nunca do custo: com 10% de lucro em vez de 20%, cada pão sai por R$ 15,16 (12,88 ÷ 0,85).</p>
<h2>Erros comuns</h2>
<p><b>Não pesar a massa.</b> Se um pão tem 450 g e outro 600 g, a fornada rende menos que o previsto. Divida a massa na balança.</p>
<p><b>Esquecer o gás e a energia.</b> O forno ligado por 40 minutos ou mais pesa no custo de cada pão.</p>
<p><b>Cobrar o mesmo pelo pão recheado.</b> Queijo, calabresa, goiabada ou ervas custam mais: faça um preço para cada sabor.</p>
<h2>Perguntas frequentes</h2>
<p><b>Quanto cobrar por um pão caseiro?</b> Faça a conta com os seus custos. No exemplo, R$ 17,18 o pão de 500 g; com fornada maior ou farinha mais barata, o preço cai.</p>
<p><b>Pão caseiro dura quanto tempo?</b> Sem conservante, costuma durar poucos dias bem fechado. Escreva na etiqueta a data em que assou.</p>
<p><b>Quanto vale a minha hora?</b> Divida quanto quer ganhar no mês pelas horas que trabalha. Ex.: R$ 2.000 ÷ 120 h ≈ R$ 16,67 por hora.</p>
<h2>Outras calculadoras</h2>
<p><a href="/precifica/marmita/">Preço de marmita</a> · <a href="/precifica/torta-salgada/">Preço de torta salgada</a> · <a href="/precifica/">Calculadora geral de preço</a></p>""")
