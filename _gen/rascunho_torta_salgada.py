# Rascunho (ciclo 43, 28/11): página /torta-salgada/. Publicar em 01/12: colar o dict na lista do build.py,
# opção no menu (<option value="torta-salgada/">Torta salgada</option>), link na /marmita/ e na /quantos-salgados/; sitemap sai do build.
# Conta conferida com python no ciclo 43: material (72+10+6)/2 = 44,00; tempo 2,5 h x 15 / 2 = 18,75; custo 62,75;
# preço 62,75/0,75 = 83,6667 (R$ 83,67); fatia /12 = 6,97; mínimo 62,75/0,95 = 66,0526 (R$ 66,05).
PAGINA = dict(slug="torta-salgada",title="Quanto cobrar por torta salgada: calculadora grátis",
  desc="Vai vender torta salgada de frango? Calcule o preço da torta inteira e da fatia: recheio, massa, forma, gás, seu tempo e taxas. Grátis, sem cadastro.",
  h1="Quanto cobrar por torta salgada?",
  sub="Torta salgada vende inteira para festa e em fatia no dia a dia. Preencha os custos de <b>um lote</b> e quantas tortas ele rende. No exemplo, cada torta sai por <b>R$ 83,67</b> (cerca de R$ 6,97 a fatia).",
  lab=["Ingredientes do lote<small>frango, farinha, ovos, leite, óleo, requeijão, milho, azeitona, queijo e temperos</small>","Formas descartáveis com tampa e etiquetas","Gás do fogão e do forno","Tortas que o lote rende"],
  vals=[72,10,6,2,2.5,15,5,20],
  art="""<h2>Exemplo resolvido: 2 tortas de frango de 30 × 20 cm</h2>
<p>Os números abaixo são os que já vêm preenchidos na calculadora. São um <b>exemplo</b> com preços de mercado comuns (estimativa nossa): troque pelos valores das suas notas.</p>
<ul>
<li><b>Ingredientes:</b> R$ 72,00 (peito de frango 1 kg R$ 20,00, farinha, ovos, leite e óleo da massa R$ 15,00, requeijão R$ 10,00, milho, ervilha e azeitona R$ 12,00, queijo, cebola, alho e temperos R$ 15,00).</li>
<li><b>Rendimento:</b> 2 tortas de 30 × 20 cm, cerca de 12 fatias cada.</li>
<li><b>Embalagem:</b> 2 formas descartáveis com tampa e etiqueta a R$ 5,00 = R$ 10,00. <b>Gás:</b> R$ 6,00 (recheio no fogão e cerca de 50 min de forno).</li>
<li><b>Tempo:</b> 2 h 30 de trabalho (cozinhar e desfiar o frango, fazer a massa, montar, assar e embalar), a R$ 15 por hora = R$ 37,50.</li>
<li><b>Taxa da maquininha ou Pix com taxa:</b> 5%. <b>Lucro do negócio:</b> 20%.</li>
</ul>
<p><b>A conta por torta:</b> material = (72,00 + 10,00 + 6,00) ÷ 2 = R$ 44,00; tempo = 37,50 ÷ 2 = R$ 18,75; custo = R$ 62,75.<br>
Preço = 62,75 ÷ (1 − 0,05 − 0,20) = 62,75 ÷ 0,75 = <b>R$ 83,67 a torta</b> (R$ 6,97 a fatia, se cortar em 12).<br>
Abaixo de R$ 66,05 (62,75 ÷ 0,95) você não paga nem o material e as suas horas depois da taxa.</p>
<h2>Inteira ou em fatia</h2>
<p>Vender em fatia dá mais trabalho (embalar uma a uma) e sobra no fim do dia. Se vender em fatia, ponha o custo de cada embalagem individual e conte as fatias que sobram como perda: com 10 fatias vendidas de 12, a fatia precisa custar R$ 8,37 (83,67 ÷ 10).</p>
<h2>Erros comuns</h2>
<p><b>Rechear pouco para baratear.</b> Torta com pouco recheio não volta a vender. Mantenha o recheio e ajuste o preço.</p>
<p><b>Usar o mesmo preço para recheios caros.</b> Palmito, camarão e bacalhau custam bem mais que frango: faça uma conta para cada sabor.</p>
<p><b>Esquecer a forma descartável.</b> Forma com tampa custa alguns reais: entra no custo de cada torta.</p>
<h2>Perguntas frequentes</h2>
<p><b>Quanto cobrar por uma torta salgada de frango?</b> Faça a conta com os seus custos. No exemplo, R$ 83,67 a torta de 30 × 20 cm; com palmito ou camarão o preço sobe.</p>
<p><b>Quantas pessoas serve uma torta de 30 × 20?</b> Cerca de 12 fatias médias. Numa festa com outros salgados, serve mais gente; veja <a href="/precifica/quantos-salgados/">quantos salgados por pessoa</a>.</p>
<p><b>Quanto vale a minha hora?</b> Divida quanto quer ganhar no mês pelas horas que trabalha. Ex.: R$ 2.000 ÷ 120 h ≈ R$ 16,67 por hora.</p>
<h2>Outras calculadoras</h2>
<p><a href="/precifica/marmita/">Preço de marmita</a> · <a href="/precifica/quantos-salgados/">Quantos salgados por pessoa</a> · <a href="/precifica/ifood/">Preço para iFood</a></p>""")
