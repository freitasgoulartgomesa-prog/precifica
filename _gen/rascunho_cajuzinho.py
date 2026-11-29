# Rascunho (ciclo 49, 29/11): página /cajuzinho/. Publicar em 04/12.
# Colar o dict na lista do build.py, opção no menu (<option value="cajuzinho/">Cajuzinho</option>), links em brigadeiro/docinhos-e-bolo e no sitemap.
# Conta conferida com python no ciclo 49: material (31+3+3)/60 = 0,6167; tempo 2,5 h x 15 / 60 = 0,625; custo 1,2417;
# preço 1,2417/0,75 = 1,6556 (1,66); cento 165,56; mínimo 1,2417/0,95 = 1,307 (1,31; cento 130,70).
PAGINA = dict(slug="cajuzinho",title="Quanto cobrar por cajuzinho de amendoim: calculadora",
  desc="Vai vender cajuzinho? Calcule o preço da unidade e do cento: leite condensado, amendoim, forminhas, gás, seu tempo e taxas. Exemplo resolvido. Grátis.",
  h1="Quanto cobrar por cajuzinho?",
  sub="Cajuzinho é o docinho de amendoim que não falta em festa. Preencha os custos de <b>uma receita</b> e quantos docinhos ela rende. No exemplo, cada cajuzinho sai por <b>R$ 1,66</b> (cento R$ 165,56).",
  lab=["Ingredientes da receita<small>leite condensado, amendoim torrado moído, manteiga, chocolate em pó, açúcar para enrolar, amendoim para enfeitar</small>","Forminhas","Gás do fogão","Docinhos que a receita rende"],
  vals=[31,3,3,60,2.5,15,5,20],
  art="""<h2>Exemplo resolvido: 60 cajuzinhos de festa</h2>
<p>Os números abaixo são os que já vêm preenchidos na calculadora. São um <b>exemplo</b> com preços de mercado comuns (estimativa nossa): troque pelos valores das suas notas.</p>
<ul>
<li><b>Ingredientes:</b> R$ 31,00 (2 latas de leite condensado R$ 12,00; 250 g de amendoim torrado moído R$ 10,00; manteiga R$ 2,00; chocolate em pó R$ 3,00; açúcar para enrolar R$ 1,00; amendoim inteiro para enfeitar R$ 3,00).</li>
<li><b>Rendimento:</b> 60 cajuzinhos de cerca de 15 g.</li>
<li><b>Forminhas:</b> 60 a R$ 0,05 = R$ 3,00. <b>Gás:</b> R$ 3,00.</li>
<li><b>Tempo:</b> 2 h 30 de trabalho (cozinhar, esfriar, modelar em formato de caju, passar no açúcar, enfeitar), a R$ 15 por hora = R$ 37,50.</li>
<li><b>Taxa da maquininha:</b> 5%. <b>Lucro do negócio:</b> 20%.</li>
</ul>
<p><b>A conta por cajuzinho:</b> material = (31,00 + 3,00 + 3,00) ÷ 60 = R$ 0,62; tempo = 37,50 ÷ 60 = R$ 0,63; custo = R$ 1,24.<br>
Preço = 1,24 ÷ (1 − 0,05 − 0,20) = 1,24 ÷ 0,75 = <b>R$ 1,66 o cajuzinho</b>, ou <b>R$ 165,56 o cento</b>.<br>
Abaixo de R$ 1,31 a unidade (1,24 ÷ 0,95), ou R$ 130,70 o cento, você não paga nem o material e as suas horas depois da taxa.</p>
<h2>Erros comuns</h2>
<p><b>Esquecer que modelar leva tempo.</b> Dar o formato de caju é mais lento que enrolar bolinha: conte essas horas na conta.</p>
<p><b>Comprar amendoim inteiro e não contar a moagem.</b> Se você torra e mói em casa, some o gás e o tempo a mais.</p>
<p><b>Cobrar o mesmo que o brigadeiro sem fazer a conta.</b> O amendoim muda o custo: confira com os seus preços.</p>
<h2>Perguntas frequentes</h2>
<p><b>Quanto tempo dura o cajuzinho?</b> Uns 3 a 5 dias em pote fechado, em lugar fresco. Combine com o cliente quando entregar.</p>
<p><b>Quantos docinhos pedir para a festa?</b> Use a calculadora de <a href="/precifica/docinhos-e-bolo/">docinhos e bolo</a>, que diz quantos por convidado.</p>
<p><b>Quanto vale a minha hora?</b> Divida quanto quer ganhar no mês pelas horas que trabalha. Ex.: R$ 2.000 ÷ 120 h ≈ R$ 16,67 por hora.</p>
<h2>Outras calculadoras</h2>
<p><a href="/precifica/brigadeiro/">Preço de brigadeiro</a> · <a href="/precifica/trufa/">Preço de trufa</a> · <a href="/precifica/docinhos-e-bolo/">Docinhos para festa</a></p>""")
