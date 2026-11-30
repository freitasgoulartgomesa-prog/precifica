# Rascunho (ciclo 59, 30/11): página /cachorro-quente/. Publicar em 07/12 (vende o ano todo: festa, porta de escola, evento, delivery).
# Colar o dict na lista do build.py, opção no menu (<option value="cachorro-quente/">Cachorro-quente</option>), links em pastel/festa-infantil/ifood; sitemap sai do build.
# Conta conferida com python no ciclo 59: material (71+9+4)/30 = 2,80; tempo 2 h x 15 / 30 = 1,00; custo 3,80;
# preço 3,80/0,75 = 5,0667 (R$ 5,07); mínimo 3,80/0,95 = 4,00; sem taxa 3,80/0,80 = 4,75.
PAGINA = dict(slug="cachorro-quente",title="Quanto cobrar por cachorro-quente para vender",
  desc="Vai vender cachorro-quente em festa, evento ou na porta de casa? Calcule o preço de cada um: pão, salsicha, molho, gás, seu tempo e taxas.",
  h1="Quanto cobrar por cachorro-quente?",
  sub="Cachorro-quente vende o ano todo: festa, porta de escola, evento ou delivery. Preencha os custos de <b>um lote</b> e quantos ele rende. No exemplo, cada cachorro-quente sai por <b>R$ 5,07</b>.",
  lab=["Ingredientes do lote<small>pão, salsicha, molho, complementos</small>","Guardanapos e saquinhos","Gás","Cachorros-quentes que o lote rende"],
  vals=[71,9,4,30,2,15,5,20],
  art="""<h2>Exemplo resolvido: 30 cachorros-quentes simples</h2>
<p>Os números abaixo são os que já vêm preenchidos na calculadora. São um <b>exemplo</b> com preços de mercado comuns (estimativa nossa): troque pelos valores das suas notas.</p>
<ul>
<li><b>Ingredientes:</b> R$ 71,00 para 30 (30 pães R$ 18,00; 30 salsichas R$ 22,00; molho de tomate, vinagrete, milho e batata palha R$ 31,00).</li>
<li><b>Embalagem:</b> guardanapos e saquinhos = R$ 9,00. <b>Gás:</b> R$ 4,00.</li>
<li><b>Tempo:</b> 2 h de trabalho (preparar molho e vinagrete, montar e limpar), a R$ 15 por hora = R$ 30,00.</li>
<li><b>Taxa da maquininha:</b> 5%. <b>Lucro do negócio:</b> 20%.</li>
</ul>
<p><b>A conta por cachorro-quente:</b> material = (71,00 + 9,00 + 4,00) ÷ 30 = R$ 2,80; tempo = 30,00 ÷ 30 = R$ 1,00; custo = R$ 3,80.<br>
Preço = 3,80 ÷ (1 − 0,05 − 0,20) = 3,80 ÷ 0,75 = <b>R$ 5,07 o cachorro-quente</b>.<br>
Abaixo de R$ 4,00 (3,80 ÷ 0,95) você não paga nem os ingredientes e as suas horas depois da taxa.</p>
<h2>Simples, duplo ou completo</h2>
<p>Duas salsichas, purê, queijo ralado ou bacon mudam o custo. Faça uma conta para cada versão e monte o cardápio com preços diferentes.</p>
<h2>Erros comuns</h2>
<p><b>Esquecer os complementos.</b> Batata palha, milho e molho somem rápido: conte o pacote inteiro no lote.</p>
<p><b>Montar a olho.</b> Use sempre a mesma colher de molho e de vinagrete para o custo não mudar.</p>
<p><b>Vender pelo preço do vizinho.</b> Se o seu custo é maior, o preço dele pode dar prejuízo para você.</p>
<h2>Perguntas frequentes</h2>
<p><b>E se eu receber só em dinheiro ou Pix?</b> Tire a taxa da maquininha. No exemplo, o preço cai para 3,80 ÷ 0,80 = R$ 4,75.</p>
<p><b>E para festa?</b> Para saber quantos fazer, veja a <a href="/precifica/festa-infantil/">calculadora de festa infantil</a>.</p>
<p><b>Quanto vale a minha hora?</b> Divida quanto quer ganhar no mês pelas horas que trabalha. Ex.: R$ 2.000 ÷ 120 h ≈ R$ 16,67 por hora.</p>
<h2>Outras calculadoras</h2>
<p><a href="/precifica/pastel/">Pastel</a> · <a href="/precifica/festa-infantil/">Festa infantil</a> · <a href="/precifica/ifood/">iFood</a></p>""")
