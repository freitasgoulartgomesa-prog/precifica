# Rascunho (ciclo 47, 29/11): página /palha-italiana/. Publicar em 03/12 (com cookie e empadinha).
# Colar o dict na lista do build.py, opção no menu (<option value="palha-italiana/">Palha italiana</option>), links em brigadeiro/brownie e no sitemap.
# Conta conferida com python no ciclo 47: material (38+8+3)/20 = 2,45; tempo 2 h x 15 / 20 = 1,50; custo 3,95;
# preço 3,95/0,75 = 5,2667 (5,27); caixinha com 6 = 31,60; mínimo 3,95/0,95 = 4,1579 (4,16).
PAGINA = dict(slug="palha-italiana",title="Quanto cobrar por palha italiana: calculadora",
  desc="Vai vender palha italiana? Calcule o preço do pedaço e da caixinha: leite condensado, chocolate, biscoito, embalagem, gás, seu tempo e taxas. Grátis.",
  h1="Quanto cobrar por palha italiana?",
  sub="Palha italiana é fácil de fazer, aguenta bem fora da geladeira e vende em escola, trabalho e kit de Natal. Preencha os custos de <b>uma forma</b> e quantos pedaços ela rende. No exemplo, cada pedaço sai por <b>R$ 5,27</b>.",
  lab=["Ingredientes da forma<small>leite condensado, creme de leite, chocolate em pó, manteiga, biscoito maisena, açúcar de confeiteiro</small>","Saquinhos e etiquetas","Gás do fogão","Pedaços que a forma rende"],
  vals=[38,8,3,20,2,15,5,20],
  art="""<h2>Exemplo resolvido: forma de 20 x 30 cm</h2>
<p>Os números abaixo são os que já vêm preenchidos na calculadora. São um <b>exemplo</b> com preços de mercado comuns (estimativa nossa): troque pelos valores das suas notas.</p>
<ul>
<li><b>Ingredientes:</b> R$ 38,00 (2 latas de leite condensado R$ 12,00; creme de leite R$ 4,00; chocolate em pó R$ 8,00; manteiga R$ 4,00; 400 g de biscoito maisena R$ 8,00; açúcar de confeiteiro R$ 2,00).</li>
<li><b>Rendimento:</b> 20 pedaços de cerca de 6 x 5 cm.</li>
<li><b>Embalagem:</b> saquinho com etiqueta a R$ 0,40 = R$ 8,00. <b>Gás:</b> R$ 3,00.</li>
<li><b>Tempo:</b> 2 h de trabalho (mexer o brigadeiro, misturar o biscoito, esperar firmar, cortar, passar no açúcar, embalar), a R$ 15 por hora = R$ 30,00.</li>
<li><b>Taxa da maquininha:</b> 5%. <b>Lucro do negócio:</b> 20%.</li>
</ul>
<p><b>A conta por pedaço:</b> material = (38,00 + 8,00 + 3,00) ÷ 20 = R$ 2,45; tempo = 30,00 ÷ 20 = R$ 1,50; custo = R$ 3,95.<br>
Preço = 3,95 ÷ (1 − 0,05 − 0,20) = 3,95 ÷ 0,75 = <b>R$ 5,27 o pedaço</b>, ou <b>R$ 31,60 a caixinha com 6</b>.<br>
Abaixo de R$ 4,16 o pedaço (3,95 ÷ 0,95) você não paga nem o material e as suas horas depois da taxa.</p>
<h2>Erros comuns</h2>
<p><b>Cortar pedaços de tamanhos diferentes.</b> Marque a forma com régua antes de cortar: assim o rendimento da conta é o real.</p>
<p><b>Usar mistura láctea no lugar de leite condensado sem refazer a conta.</b> Fica mais barato, mas o ponto e o sabor mudam. Ponha o preço do que você usa de verdade.</p>
<p><b>Esquecer as aparas.</b> As bordas que sobram não entram no rendimento, a não ser que você venda à parte.</p>
<h2>Perguntas frequentes</h2>
<p><b>Quanto tempo dura a palha italiana?</b> Uns 5 dias em saquinho fechado, em lugar fresco. Escreva a validade na etiqueta.</p>
<p><b>Dá para vender no Natal?</b> Sim: caixinha com 6 pedaços e fita vira presente. Some a caixa e a fita no campo de embalagem.</p>
<p><b>Quanto vale a minha hora?</b> Divida quanto quer ganhar no mês pelas horas que trabalha. Ex.: R$ 2.000 ÷ 120 h ≈ R$ 16,67 por hora.</p>
<h2>Outras calculadoras</h2>
<p><a href="/precifica/brigadeiro/">Preço de brigadeiro</a> · <a href="/precifica/brownie/">Preço de brownie</a> · <a href="/precifica/cookie/">Preço de cookie</a></p>""")
