# Rascunho (ciclo 44, 28/11): página /bolo-de-aniversario/. Publicar em 02/12: colar o dict na lista do build.py,
# opção no menu (<option value="bolo-de-aniversario/">Bolo de aniversário</option>), link na festa-infantil/docinhos-e-bolo; sitemap sai do build.
# Conta conferida com python no ciclo 44: material (70+12+4)/2 = 43,00; tempo 60/2 = 30,00; custo 73,00 por kg;
# preço 73/0,75 = 97,3333 (R$ 97,33/kg); bolo de 2 kg = 194,67; fatia (20) ~9,73; mínimo 73/0,95 = 76,8421 (R$ 76,84/kg).
PAGINA = dict(slug="bolo-de-aniversario",title="Quanto cobrar por bolo de aniversário (por kg)",
  desc="Vai vender bolo de aniversário por encomenda? Calcule o preço do quilo: massa, recheio, cobertura, caixa, gás, o seu tempo e as taxas. Grátis.",
  h1="Quanto cobrar por bolo de aniversário?",
  sub="Bolo de aniversário costuma ser cobrado por quilo. Preencha os custos de <b>um bolo</b> e quantos quilos ele pesa. No exemplo, o quilo sai por <b>R$ 97,33</b> (bolo de 2 kg por R$ 194,67).",
  lab=["Ingredientes do bolo<small>massa, recheio, cobertura e decoração</small>","Base, caixa e topo","Gás do forno e do fogão","Peso do bolo em kg"],
  vals=[70,12,4,2,4,15,5,20],
  art="""<h2>Exemplo resolvido: bolo de 2 kg, cerca de 20 fatias</h2>
<p>Os números abaixo são os que já vêm preenchidos na calculadora. São um <b>exemplo</b> com preços de mercado comuns (estimativa nossa): troque pelos valores das suas notas.</p>
<ul>
<li><b>Ingredientes:</b> R$ 70,00 (massa de chocolate ou baunilha, 2 recheios, chantilly ou buttercream e decoração simples).</li>
<li><b>Peso:</b> 2 kg, cerca de 20 fatias.</li>
<li><b>Base, caixa e topo:</b> R$ 12,00. <b>Gás:</b> forno e recheios no fogão, R$ 4,00.</li>
<li><b>Tempo:</b> 4 h de trabalho (assar, rechear, cobrir, decorar e embalar), a R$ 15 por hora = R$ 60,00.</li>
<li><b>Taxa da maquininha:</b> 5%. <b>Lucro do negócio:</b> 20%.</li>
</ul>
<p><b>A conta por quilo:</b> material = (70,00 + 12,00 + 4,00) ÷ 2 = R$ 43,00; tempo = 60,00 ÷ 2 = R$ 30,00; custo = R$ 73,00.<br>
Preço = 73,00 ÷ (1 − 0,05 − 0,20) = 73,00 ÷ 0,75 = <b>R$ 97,33 o quilo</b>. O bolo de 2 kg sai por R$ 194,67 (cerca de R$ 9,73 a fatia).<br>
Abaixo de R$ 76,84 o quilo (73,00 ÷ 0,95) você não paga nem o material e as suas horas depois da taxa.</p>
<h2>Decoração e recheio especial</h2>
<p>Topo personalizado, flores, pasta americana ou recheio com fruta encarecem o bolo. Some o custo extra no campo de ingredientes ou de topo e as horas a mais no tempo: a calculadora refaz o preço do quilo.</p>
<h2>Erros comuns</h2>
<p><b>Cobrar o mesmo quilo para qualquer recheio.</b> Recheio com morango, nozes ou chocolate nobre custa mais: tenha um preço por tipo.</p>
<p><b>Esquecer o tempo de decorar.</b> Decoração pode levar mais tempo que assar. Conte todas as horas.</p>
<p><b>Pesar sem a caixa e cobrar a caixa de graça.</b> Ponha a base e a caixa no custo, sempre.</p>
<h2>Perguntas frequentes</h2>
<p><b>Quanto custa o quilo do bolo de aniversário?</b> Depende dos seus custos. No exemplo, R$ 97,33 o quilo; com recheio simples e menos decoração, o preço cai.</p>
<p><b>Quantos quilos de bolo para uma festa?</b> Uma conta comum é cerca de 100 g por pessoa. Veja a <a href="/precifica/docinhos-e-bolo/">calculadora de docinhos e bolo</a>.</p>
<p><b>Quanto vale a minha hora?</b> Divida quanto quer ganhar no mês pelas horas que trabalha. Ex.: R$ 2.000 ÷ 120 h ≈ R$ 16,67 por hora.</p>
<h2>Outras calculadoras</h2>
<p><a href="/precifica/festa-infantil/">Lista da festa infantil</a> · <a href="/precifica/docinhos-e-bolo/">Docinhos e bolo para festa</a> · <a href="/precifica/bolo-de-pote/">Preço de bolo de pote</a></p>""")
