# Rascunho (ciclo 48, 29/11): página /beijinho/. Publicar em 04/12.
# Colar o dict na lista do build.py, opção no menu (<option value="beijinho/">Beijinho</option>), links em brigadeiro/docinhos-e-bolo e no sitemap.
# Conta conferida com python no ciclo 48: material (50+5+4)/100 = 0,59; tempo 3 h x 15 / 100 = 0,45; custo 1,04;
# preço 1,04/0,75 = 1,3867 (1,39); cento 138,67; mínimo 1,04/0,95 = 1,0947 (1,09; cento 109,47).
PAGINA = dict(slug="beijinho",title="Quanto cobrar por beijinho de coco: calculadora",
  desc="Vai vender beijinho? Calcule o preço da unidade e do cento: leite condensado, coco, forminhas, gás, seu tempo e taxas. Exemplo resolvido. Grátis.",
  h1="Quanto cobrar por beijinho?",
  sub="Beijinho é o par do brigadeiro em toda festa. Preencha os custos de <b>uma receita</b> e quantos docinhos ela rende. No exemplo, cada beijinho sai por <b>R$ 1,39</b> (cento R$ 138,67).",
  lab=["Ingredientes da receita<small>leite condensado, coco ralado, manteiga, coco para enrolar, cravo (se usar)</small>","Forminhas","Gás do fogão","Docinhos que a receita rende"],
  vals=[50,5,4,100,3,15,5,20],
  art="""<h2>Exemplo resolvido: 100 beijinhos de festa</h2>
<p>Os números abaixo são os que já vêm preenchidos na calculadora. São um <b>exemplo</b> com preços de mercado comuns (estimativa nossa): troque pelos valores das suas notas.</p>
<ul>
<li><b>Ingredientes:</b> R$ 50,00 (4 latas de leite condensado R$ 24,00; 400 g de coco ralado R$ 16,00; manteiga R$ 4,00; coco para enrolar R$ 6,00).</li>
<li><b>Rendimento:</b> 100 beijinhos de cerca de 15 g.</li>
<li><b>Forminhas:</b> 100 a R$ 0,05 = R$ 5,00. <b>Gás:</b> R$ 4,00.</li>
<li><b>Tempo:</b> 3 h de trabalho (cozinhar, esfriar, enrolar, passar no coco, pôr na forminha), a R$ 15 por hora = R$ 45,00.</li>
<li><b>Taxa da maquininha:</b> 5%. <b>Lucro do negócio:</b> 20%.</li>
</ul>
<p><b>A conta por beijinho:</b> material = (50,00 + 5,00 + 4,00) ÷ 100 = R$ 0,59; tempo = 45,00 ÷ 100 = R$ 0,45; custo = R$ 1,04.<br>
Preço = 1,04 ÷ (1 − 0,05 − 0,20) = 1,04 ÷ 0,75 = <b>R$ 1,39 o beijinho</b>, ou <b>R$ 138,67 o cento</b>.<br>
Abaixo de R$ 1,09 a unidade (1,04 ÷ 0,95), ou R$ 109,47 o cento, você não paga nem o material e as suas horas depois da taxa.</p>
<h2>Erros comuns</h2>
<p><b>Cobrar o mesmo que o brigadeiro sem fazer a conta.</b> O coco pesa no custo: confira com os seus preços antes de igualar.</p>
<p><b>Enrolar docinhos de tamanhos diferentes.</b> Pese a primeira bolinha e use como medida: assim o rendimento da conta é o real.</p>
<p><b>Esquecer o coco de enrolar.</b> Ele entra nos ingredientes, mesmo sendo só por fora.</p>
<h2>Perguntas frequentes</h2>
<p><b>Quanto tempo dura o beijinho?</b> Uns 3 dias fora da geladeira em lugar fresco, ou mais na geladeira. Combine com o cliente quando entregar.</p>
<p><b>Quantos docinhos pedir para a festa?</b> Use a calculadora de <a href="/precifica/docinhos-e-bolo/">docinhos e bolo</a>, que diz quantos por convidado.</p>
<p><b>Quanto vale a minha hora?</b> Divida quanto quer ganhar no mês pelas horas que trabalha. Ex.: R$ 2.000 ÷ 120 h ≈ R$ 16,67 por hora.</p>
<h2>Outras calculadoras</h2>
<p><a href="/precifica/brigadeiro/">Preço de brigadeiro</a> · <a href="/precifica/trufa/">Preço de trufa</a> · <a href="/precifica/docinhos-e-bolo/">Docinhos para festa</a></p>""")
