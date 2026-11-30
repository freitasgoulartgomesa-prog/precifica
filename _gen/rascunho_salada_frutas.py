# Rascunho (ciclo 57, 30/11): página /salada-de-frutas/. Publicar em 07/12 (verão).
# Colar o dict na lista do build.py, opção no menu (<option value="salada-de-frutas/">Salada de frutas</option>), links em açaí/sacolé; sitemap sai do build.
# Conta conferida com python no ciclo 57: material (60+10+2)/20 = 3,60; tempo 2 h x 15 / 20 = 1,50; custo 5,10;
# preço 5,10/0,75 = 6,80; mínimo 5,10/0,95 = 5,3684 (R$ 5,37); sem taxa 5,10/0,80 = 6,375 (R$ 6,38). Título 43, descrição 131.
PAGINA = dict(slug="salada-de-frutas",title="Quanto cobrar pela salada de frutas no copo",
  desc="Vai vender salada de frutas no copo no verão? Calcule o preço de cada copo: frutas, creme, copo, colher, seu tempo e taxas. Grátis.",
  h1="Quanto cobrar pela salada de frutas no copo?",
  sub="Salada de frutas no copo vende bem no calor, na praia, na porta da escola ou por encomenda. Preencha os custos de <b>um lote</b> e quantos copos ele rende. No exemplo, cada copo de 300 ml sai por <b>R$ 6,80</b>.",
  lab=["Ingredientes do lote<small>frutas, leite condensado, creme de leite, granola</small>","Copos, tampas e colheres","Energia (geladeira)","Copos que o lote rende"],
  vals=[60,10,2,20,2,15,5,20],
  art="""<h2>Exemplo resolvido: 20 copos de 300 ml</h2>
<p>Os números abaixo são os que já vêm preenchidos na calculadora. São um <b>exemplo</b> com preços de mercado comuns (estimativa nossa): troque pelos valores das suas notas.</p>
<ul>
<li><b>Ingredientes:</b> R$ 60,00 para 20 copos (mamão, banana, maçã, manga, uva, laranja, leite condensado e creme de leite).</li>
<li><b>Embalagem:</b> 20 copos de 300 ml com tampa e colher = R$ 10,00. <b>Energia:</b> R$ 2,00 (geladeira).</li>
<li><b>Tempo:</b> 2 h de trabalho (lavar, descascar, picar, montar e limpar), a R$ 15 por hora = R$ 30,00.</li>
<li><b>Taxa da maquininha:</b> 5%. <b>Lucro do negócio:</b> 20%.</li>
</ul>
<p><b>A conta por copo:</b> material = (60,00 + 10,00 + 2,00) ÷ 20 = R$ 3,60; tempo = 30,00 ÷ 20 = R$ 1,50; custo = R$ 5,10.<br>
Preço = 5,10 ÷ (1 − 0,05 − 0,20) = 5,10 ÷ 0,75 = <b>R$ 6,80 o copo de 300 ml</b>.<br>
Abaixo de R$ 5,37 o copo (5,10 ÷ 0,95) você não paga nem as frutas e as suas horas depois da taxa.</p>
<h2>Fruta da época sai mais barata</h2>
<p>O preço das frutas muda muito ao longo do ano. Atualize a conta quando a feira mudar de preço e prefira as frutas da época para o copo não ficar caro.</p>
<h2>Erros comuns</h2>
<p><b>Esquecer a perda.</b> Casca, caroço e fruta machucada vão para o lixo: compre e conte o lote inteiro, não só o que vai no copo.</p>
<p><b>Montar a olho.</b> Use sempre a mesma medida por copo para o custo não mudar.</p>
<p><b>Deixar fora da geladeira.</b> Salada de frutas estraga rápido no calor: venda no mesmo dia e mantenha gelada.</p>
<h2>Perguntas frequentes</h2>
<p><b>E se eu receber só em dinheiro ou Pix?</b> Tire a taxa da maquininha. No exemplo, o preço cai para 5,10 ÷ 0,80 = R$ 6,38.</p>
<p><b>E com creme ou sorvete por cima?</b> Cobre como adicional: some o custo do extra e divida por 0,75.</p>
<p><b>Quanto vale a minha hora?</b> Divida quanto quer ganhar no mês pelas horas que trabalha. Ex.: R$ 2.000 ÷ 120 h ≈ R$ 16,67 por hora.</p>
<h2>Outras calculadoras</h2>
<p><a href="/precifica/acai-no-copo/">Açaí no copo</a> · <a href="/precifica/sacole-gourmet/">Sacolé gourmet</a> · <a href="/precifica/ifood/">iFood</a></p>""")
