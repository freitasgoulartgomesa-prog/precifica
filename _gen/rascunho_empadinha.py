# Rascunho (ciclo 47, 29/11): página /empadinha/. Publicar em 03/12 (com cookie e palha italiana).
# Colar o dict na lista do build.py, opção no menu (<option value="empadinha/">Empadinha</option>), links em coxinha/quantos-salgados e no sitemap.
# Conta conferida com python no ciclo 47: material (68+8+8)/100 = 0,84; tempo 4 h x 15 / 100 = 0,60; custo 1,44;
# preço 1,44/0,75 = 1,92; cento 192,00; mínimo 1,44/0,95 = 1,5158 (cento 151,58).
PAGINA = dict(slug="empadinha",title="Quanto cobrar por empadinha: cento e unidade",
  desc="Vai vender empadinha para festa? Calcule o preço do cento e da unidade: massa, recheio, forminha, gás, seu tempo e taxas. Grátis e sem cadastro.",
  h1="Quanto cobrar por empadinha de festa?",
  sub="Empadinha é um dos salgados mais pedidos em festa e costuma custar mais que a coxinha, porque a massa leva muita manteiga. Preencha os custos de <b>uma leva</b> e quantas ela rende. No exemplo, cada uma sai por <b>R$ 1,92</b> (cento R$ 192,00).",
  lab=["Ingredientes da leva<small>farinha, manteiga, ovos, frango, requeijão, milho, temperos</small>","Caixas para entrega","Gás do forno","Empadinhas que a leva rende"],
  vals=[68,8,8,100,4,15,5,20],
  art="""<h2>Exemplo resolvido: cento de empadinha de frango</h2>
<p>Os números abaixo são os que já vêm preenchidos na calculadora. São um <b>exemplo</b> com preços de mercado comuns (estimativa nossa): troque pelos valores das suas notas.</p>
<ul>
<li><b>Massa:</b> R$ 32,00 (1 kg de farinha R$ 6,00; 500 g de manteiga R$ 22,00; ovos R$ 4,00).</li>
<li><b>Recheio:</b> R$ 36,00 (1 kg de peito de frango R$ 22,00; requeijão, milho, cebola e temperos R$ 14,00).</li>
<li><b>Rendimento:</b> 100 empadinhas de festa (forminha nº 2). <b>Caixas:</b> R$ 8,00. <b>Gás:</b> R$ 8,00.</li>
<li><b>Tempo:</b> 4 h de trabalho (cozinhar e desfiar o frango, fazer a massa, forrar as forminhas, rechear, fechar, assar), a R$ 15 por hora = R$ 60,00.</li>
<li><b>Taxa da maquininha:</b> 5%. <b>Lucro do negócio:</b> 20%.</li>
</ul>
<p><b>A conta por empadinha:</b> material = (68,00 + 8,00 + 8,00) ÷ 100 = R$ 0,84; tempo = 60,00 ÷ 100 = R$ 0,60; custo = R$ 1,44.<br>
Preço = 1,44 ÷ (1 − 0,05 − 0,20) = 1,44 ÷ 0,75 = <b>R$ 1,92 cada</b>, ou <b>R$ 192,00 o cento</b>.<br>
Abaixo de R$ 151,58 o cento (1,44 ÷ 0,95 × 100) você não paga nem o material e as suas horas depois da taxa.</p>
<h2>Por que a empadinha custa mais que a coxinha</h2>
<p>A massa de empada leva muita manteiga e cada uma precisa ser forrada à mão na forminha. Por isso o cento costuma ser mais caro que o de coxinha. Se o cliente achar caro, mostre a conta: manteiga e tempo não têm atalho.</p>
<h2>Erros comuns</h2>
<p><b>Trocar manteiga por margarina sem refazer a conta.</b> O sabor muda e o custo cai: refaça a conta e diga ao cliente o que usou.</p>
<p><b>Esquecer as que quebram ao desenformar.</b> Se de 100 saem 95 inteiras, ponha 95 no rendimento.</p>
<p><b>Cobrar o mesmo preço para recheios caros.</b> Camarão e palmito custam bem mais que frango. Faça uma conta para cada recheio.</p>
<h2>Perguntas frequentes</h2>
<p><b>Quantas empadinhas por pessoa na festa?</b> Some todos os salgados: veja a <a href="/precifica/quantos-salgados/">calculadora de quantos salgados</a>.</p>
<p><b>Posso congelar empadinha?</b> Sim, crua ou assada, bem embalada. Congelada crua, asse direto do congelador com uns minutos a mais.</p>
<p><b>Quanto vale a minha hora?</b> Divida quanto quer ganhar no mês pelas horas que trabalha. Ex.: R$ 2.000 ÷ 120 h ≈ R$ 16,67 por hora.</p>
<h2>Outras calculadoras</h2>
<p><a href="/precifica/coxinha/">Preço de coxinha</a> · <a href="/precifica/quantos-salgados/">Quantos salgados para festa</a> · <a href="/precifica/torta-salgada/">Preço de torta salgada</a></p>""")
