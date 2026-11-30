# Rascunho (ciclo 55, 30/11): página /sacole-gourmet/. Publicar em 06/12 (começo do verão).
# Colar o dict na lista do build.py, opção no menu (<option value="sacole-gourmet/">Sacolé gourmet</option>), links em brigadeiro/brownie/pudim; sitemap sai do build.
# Conta conferida com python no ciclo 55: material (60+5+6)/50 = 1,42; tempo 3 h x 15 / 50 = 0,90; custo 2,32;
# preço 2,32/0,75 = 3,0933 (R$ 3,09); pacote de 10 = 30,93; mínimo 2,32/0,95 = 2,4421 (R$ 2,44).
PAGINA = dict(slug="sacole-gourmet",title="Quanto cobrar por sacolé gourmet (geladinho)",
  desc="Vai vender sacolé gourmet ou geladinho no verão? Calcule o preço de cada um: leite condensado, fruta, saquinho, freezer, seu tempo e taxas. Grátis.",
  h1="Quanto cobrar por sacolé gourmet?",
  sub="Sacolé gourmet (geladinho, dindin, chupe-chupe) vende o verão inteiro. Preencha os custos de <b>um lote</b> e quantos sacolés ele rende. No exemplo, cada sacolé sai por <b>R$ 3,09</b> (o pacote de 10 por R$ 30,93).",
  lab=["Ingredientes do lote<small>leite condensado, creme de leite, leite, fruta, chocolate</small>","Saquinhos e etiquetas","Energia (liquidificador e freezer)","Sacolés que o lote rende"],
  vals=[60,5,6,50,3,15,5,20],
  art="""<h2>Exemplo resolvido: 50 sacolés gourmet</h2>
<p>Os números abaixo são os que já vêm preenchidos na calculadora. São um <b>exemplo</b> com preços de mercado comuns (estimativa nossa): troque pelos valores das suas notas.</p>
<ul>
<li><b>Ingredientes:</b> R$ 60,00 para 50 sacolés de uns 150 ml (leite condensado, creme de leite, leite, polpa ou fruta, chocolate e leite em pó em alguns sabores).</li>
<li><b>Saquinhos:</b> 50 saquinhos para geladinho e etiquetas = R$ 5,00. <b>Energia:</b> R$ 6,00 (liquidificador e um dia de freezer cheio).</li>
<li><b>Tempo:</b> 3 h de trabalho (bater, encher, amarrar, organizar no freezer), a R$ 15 por hora = R$ 45,00.</li>
<li><b>Taxa da maquininha:</b> 5%. <b>Lucro do negócio:</b> 20%.</li>
</ul>
<p><b>A conta por sacolé:</b> material = (60,00 + 5,00 + 6,00) ÷ 50 = R$ 1,42; tempo = 45,00 ÷ 50 = R$ 0,90; custo = R$ 2,32.<br>
Preço = 2,32 ÷ (1 − 0,05 − 0,20) = 2,32 ÷ 0,75 = <b>R$ 3,09 o sacolé</b>, ou <b>R$ 30,93 o pacote de 10</b>.<br>
Abaixo de R$ 2,44 o sacolé (2,32 ÷ 0,95) você não paga nem os ingredientes e as suas horas depois da taxa.</p>
<h2>Sabor caro, preço diferente</h2>
<p>Sacolé de morango com leite ninho ou de chocolate com creme de avelã custa bem mais que o de fruta simples. Faça uma conta para cada sabor (ou para cada grupo de sabores) em vez de cobrar tudo igual: no exemplo, o preço é a média do lote.</p>
<h2>Erros comuns</h2>
<p><b>Esquecer o freezer.</b> Freezer cheio o dia inteiro gasta energia: ponha um valor na conta.</p>
<p><b>Encher pouco ou demais.</b> Use sempre a mesma medida (um copo medidor ou funil) para o custo por sacolé não mudar.</p>
<p><b>Vender sem cuidado com a higiene.</b> Mãos limpas, utensílios fervidos e saquinho próprio para alimento. Para vender com frequência, procure as regras de alimento caseiro da vigilância sanitária da sua cidade.</p>
<h2>Perguntas frequentes</h2>
<p><b>Quanto cobrar por sacolé gourmet na porta da escola ou na rua?</b> Use a mesma conta e tire a taxa da maquininha se receber só em dinheiro ou Pix. No exemplo, sem taxa o preço cai para 2,32 ÷ 0,80 = R$ 2,90.</p>
<p><b>Quanto tempo o sacolé dura no freezer?</b> Depende da receita e do freezer; muita gente vende em até algumas semanas. Escreva a data de feitura na etiqueta.</p>
<p><b>Quanto vale a minha hora?</b> Divida quanto quer ganhar no mês pelas horas que trabalha. Ex.: R$ 2.000 ÷ 120 h ≈ R$ 16,67 por hora.</p>
<h2>Outras calculadoras</h2>
<p><a href="/precifica/brigadeiro/">Preço de brigadeiro</a> · <a href="/precifica/brownie/">Brownie</a> · <a href="/precifica/pudim/">Pudim</a></p>""")
