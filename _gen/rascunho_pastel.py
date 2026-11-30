# Rascunho (ciclo 58, 30/11): página /pastel/. Publicar em 07/12 (vende o ano todo: feira, porta de casa, delivery).
# Colar o dict na lista do build.py, opção no menu (<option value="pastel/">Pastel</option>), links em coxinha/marmita/ifood; sitemap sai do build.
# Conta conferida com python no ciclo 58: material (97+6+8)/30 = 3,70; tempo 2,5 h x 15 / 30 = 1,25; custo 4,95;
# preço 4,95/0,75 = 6,60; mínimo 4,95/0,95 = 5,2105 (R$ 5,21); sem taxa 4,95/0,80 = 6,1875 (R$ 6,19).
PAGINA = dict(slug="pastel",title="Quanto cobrar por pastel para vender",
  desc="Vai vender pastel na feira, em casa ou no delivery? Calcule o preço de cada pastel: massa, recheio, óleo, gás, seu tempo e taxas. Grátis.",
  h1="Quanto cobrar por pastel?",
  sub="Pastel vende o ano todo: na feira, na porta de casa, em evento ou no delivery. Preencha os custos de <b>um lote</b> e quantos pastéis ele rende. No exemplo, cada pastel médio sai por <b>R$ 6,60</b>.",
  lab=["Ingredientes do lote<small>massa, recheios, óleo</small>","Saquinhos e guardanapos","Gás","Pastéis que o lote rende"],
  vals=[97,6,8,30,2.5,15,5,20],
  art="""<h2>Exemplo resolvido: 30 pastéis médios (carne e queijo)</h2>
<p>Os números abaixo são os que já vêm preenchidos na calculadora. São um <b>exemplo</b> com preços de mercado comuns (estimativa nossa): troque pelos valores das suas notas.</p>
<ul>
<li><b>Ingredientes:</b> R$ 97,00 para 30 pastéis (massa de pastel R$ 25,00; carne moída temperada e queijo R$ 60,00; óleo para fritar R$ 12,00).</li>
<li><b>Embalagem:</b> saquinhos de papel e guardanapos = R$ 6,00. <b>Gás:</b> R$ 8,00.</li>
<li><b>Tempo:</b> 2 h 30 de trabalho (preparar recheio, montar, fritar e limpar), a R$ 15 por hora = R$ 37,50.</li>
<li><b>Taxa da maquininha:</b> 5%. <b>Lucro do negócio:</b> 20%.</li>
</ul>
<p><b>A conta por pastel:</b> material = (97,00 + 6,00 + 8,00) ÷ 30 = R$ 3,70; tempo = 37,50 ÷ 30 = R$ 1,25; custo = R$ 4,95.<br>
Preço = 4,95 ÷ (1 − 0,05 − 0,20) = 4,95 ÷ 0,75 = <b>R$ 6,60 o pastel médio</b>.<br>
Abaixo de R$ 5,21 o pastel (4,95 ÷ 0,95) você não paga nem os ingredientes e as suas horas depois da taxa.</p>
<h2>Cada recheio tem um preço</h2>
<p>Pastel de queijo, de carne, de frango ou especial (camarão, carne seca) não custa o mesmo. Faça uma conta para cada recheio e monte o cardápio com preços diferentes.</p>
<h2>Erros comuns</h2>
<p><b>Esquecer o óleo.</b> O óleo de fritura acaba e precisa ser trocado: conte a garrafa inteira no lote.</p>
<p><b>Recheio a olho.</b> Use sempre a mesma colher de recheio por pastel para o custo não mudar.</p>
<p><b>Vender pelo preço do vizinho.</b> Se o seu custo é maior, o preço dele pode dar prejuízo para você.</p>
<h2>Perguntas frequentes</h2>
<p><b>E se eu receber só em dinheiro ou Pix?</b> Tire a taxa da maquininha. No exemplo, o preço cai para 4,95 ÷ 0,80 = R$ 6,19.</p>
<p><b>E no iFood?</b> A taxa do aplicativo é bem maior: use a <a href="/precifica/ifood/">calculadora do iFood</a>.</p>
<p><b>Quanto vale a minha hora?</b> Divida quanto quer ganhar no mês pelas horas que trabalha. Ex.: R$ 2.000 ÷ 120 h ≈ R$ 16,67 por hora.</p>
<h2>Outras calculadoras</h2>
<p><a href="/precifica/coxinha/">Coxinha</a> · <a href="/precifica/marmita/">Marmita</a> · <a href="/precifica/ifood/">iFood</a></p>""")
