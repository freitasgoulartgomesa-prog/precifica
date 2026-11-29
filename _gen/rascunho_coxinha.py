# Rascunho (ciclo 45, 28/11): página /coxinha/. Publicar em 02/12: colar o dict na lista do build.py,
# opção no menu (<option value="coxinha/">Coxinha (cento)</option>), link em quantos-salgados; sitemap sai do build.
# Conta conferida com python no ciclo 45: material (40+4+4)/100 = 0,48; tempo 45/100 = 0,45; custo 0,93;
# preço 0,93/0,75 = 1,24 (cento R$ 124,00; 25 por R$ 31,00); mínimo 0,93/0,95 = 0,9789 (cento R$ 97,89).
PAGINA = dict(slug="coxinha",title="Quanto cobrar pelo cento de coxinha para festa",
  desc="Vai vender coxinha de festa? Calcule o preço do cento: frango, massa, óleo, embalagem, gás, o seu tempo e as taxas. Grátis, sem cadastro.",
  h1="Quanto cobrar pelo cento de coxinha?",
  sub="Preencha os custos de <b>um lote</b> de coxinhas de festa e quantas ele rende. No exemplo, cada coxinha sai por <b>R$ 1,24</b> (cento R$ 124,00).",
  lab=["Ingredientes do lote<small>frango, massa, tempero, empanar e óleo</small>","Embalagem (bandeja ou caixa)","Gás do fogão","Quantas coxinhas o lote rende"],
  vals=[40,4,4,100,3,15,5,20],
  art="""<h2>Exemplo resolvido: 100 coxinhas de festa (cerca de 20 g)</h2>
<p>Os números abaixo são os que já vêm preenchidos na calculadora. São um <b>exemplo</b> com preços de mercado comuns (estimativa nossa): troque pelos valores das suas notas.</p>
<ul>
<li><b>Ingredientes:</b> R$ 40,00 (peito de frango, farinha de trigo, caldo, tempero, farinha de rosca e óleo para fritar).</li>
<li><b>Rende:</b> 100 coxinhas de festa.</li>
<li><b>Embalagem:</b> R$ 4,00. <b>Gás:</b> cozinhar o frango, a massa e fritar, R$ 4,00.</li>
<li><b>Tempo:</b> 3 h de trabalho (cozinhar, desfiar, modelar, empanar e fritar), a R$ 15 por hora = R$ 45,00.</li>
<li><b>Taxa da maquininha:</b> 5%. <b>Lucro do negócio:</b> 20%.</li>
</ul>
<p><b>A conta por coxinha:</b> material = (40,00 + 4,00 + 4,00) ÷ 100 = R$ 0,48; tempo = 45,00 ÷ 100 = R$ 0,45; custo = R$ 0,93.<br>
Preço = 0,93 ÷ (1 − 0,05 − 0,20) = 0,93 ÷ 0,75 = <b>R$ 1,24 cada</b>. O cento sai por R$ 124,00 (25 por R$ 31,00).<br>
Abaixo de R$ 97,89 o cento (0,93 ÷ 0,95 × 100) você não paga nem o material e as suas horas depois da taxa.</p>
<h2>Frita, congelada ou com catupiry</h2>
<p>Coxinha congelada para a cliente fritar dá menos trabalho no dia, mas pede embalagem para freezer. Recheio com requeijão ou catupiry encarece o lote: some no campo de ingredientes e a calculadora refaz o preço.</p>
<h2>Erros comuns</h2>
<p><b>Esquecer o óleo.</b> O óleo da fritura é um dos itens mais caros do lote. Ponha no custo.</p>
<p><b>Não contar o tempo de modelar.</b> Modelar e empanar 100 coxinhas leva horas. Cronometre um lote.</p>
<p><b>Cobrar o mesmo preço para tamanhos diferentes.</b> Coxinha de lanche (100 g ou mais) é outro produto: faça outra conta.</p>
<h2>Perguntas frequentes</h2>
<p><b>Quanto custa o cento de coxinha?</b> Depende dos seus custos. No exemplo, R$ 124,00 o cento de coxinha de festa.</p>
<p><b>Quantos salgados por pessoa na festa?</b> Veja a <a href="/precifica/quantos-salgados/">calculadora de salgados para festa</a>.</p>
<p><b>Quanto vale a minha hora?</b> Divida quanto quer ganhar no mês pelas horas que trabalha. Ex.: R$ 2.000 ÷ 120 h ≈ R$ 16,67 por hora.</p>
<h2>Outras calculadoras</h2>
<p><a href="/precifica/quantos-salgados/">Quantos salgados para festa</a> · <a href="/precifica/festa-infantil/">Lista da festa infantil</a> · <a href="/precifica/torta-salgada/">Preço de torta salgada</a></p>""")
