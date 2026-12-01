# Rascunho (ciclo 62, 01/12): página /bolo-caseiro/. Publicar em 08/12: colar o dict na lista do build.py,
# opção no menu (<option value="bolo-caseiro/">Bolo caseiro</option>), link na /bolo-de-pote/ e na /bolo-de-aniversario/; sitemap sai do build.
# Conta conferida com python no ciclo 62: material (60+12+6)/3 = 26,00; tempo 2 h x 15 / 3 = 10,00; custo 36,00;
# preço 36/0,75 = 48,00; fatia (12 por bolo) 4,00; mínimo 36/0,95 = 37,8947 (R$ 37,89); lucro 10%: /0,85 = 42,35.
PAGINA = dict(slug="bolo-caseiro",title="Quanto cobrar por bolo caseiro: calculadora",
  desc="Vai vender bolo caseiro inteiro ou em fatia? Calcule o preço de cada bolo: ingredientes, cobertura, embalagem, gás, seu tempo e taxas. Grátis.",
  h1="Quanto cobrar por bolo caseiro?",
  sub="Bolo de cenoura, de fubá ou de chocolate vende o ano todo, inteiro ou em fatia. Preencha os custos de <b>uma fornada</b> e quantos bolos ela rende. No exemplo, cada bolo sai por <b>R$ 48,00</b> (R$ 4,00 a fatia).",
  lab=["Ingredientes da fornada<small>farinha, ovos, açúcar, óleo, cenoura ou fubá e cobertura</small>","Bandejas com tampa e etiquetas","Gás do forno","Bolos que a fornada rende"],
  vals=[60,12,6,3,2,15,5,20],
  art="""<h2>Exemplo resolvido: 3 bolos de cenoura com cobertura de chocolate</h2>
<p>Os números abaixo são os que já vêm preenchidos na calculadora. São um <b>exemplo</b> com preços de mercado comuns (estimativa nossa): troque pelos valores das suas notas.</p>
<ul>
<li><b>Ingredientes:</b> R$ 60,00 para 3 bolos de fôrma retangular média (cenoura, ovos, farinha, açúcar, óleo e fermento R$ 36,00; cobertura de chocolate R$ 24,00).</li>
<li><b>Rendimento:</b> 3 bolos de cerca de 12 fatias cada.</li>
<li><b>Embalagem:</b> 3 bandejas com tampa e etiqueta a R$ 4,00 = R$ 12,00. <b>Gás:</b> cerca de 1 hora de forno no total, R$ 6,00.</li>
<li><b>Tempo:</b> 2 h de trabalho (preparar, assar, cobrir e embalar), a R$ 15 por hora = R$ 30,00.</li>
<li><b>Taxa da maquininha:</b> 5%. <b>Lucro do negócio:</b> 20%.</li>
</ul>
<p><b>A conta por bolo:</b> material = (60,00 + 12,00 + 6,00) ÷ 3 = R$ 26,00; tempo = 30,00 ÷ 3 = R$ 10,00; custo = R$ 36,00.<br>
Preço = 36,00 ÷ (1 − 0,05 − 0,20) = 36,00 ÷ 0,75 = <b>R$ 48,00 o bolo</b>.<br>
Abaixo de R$ 37,89 (36,00 ÷ 0,95) você não paga nem o material e as suas horas depois da taxa.</p>
<h2>Vender em fatia</h2>
<p>Com 12 fatias por bolo, cada fatia sai por <b>R$ 4,00</b> (48,00 ÷ 12). Fatia vendida separada pede saquinho ou potinho: some esse custo na embalagem e refaça a conta por fatia.</p>
<p>Se quiser dar desconto para quem leva o bolo inteiro, tire do lucro, nunca do custo: com 10% de lucro em vez de 20%, o bolo sai por R$ 42,35 (36,00 ÷ 0,85).</p>
<h2>Erros comuns</h2>
<p><b>Esquecer a cobertura.</b> No exemplo, a cobertura de chocolate é 40% dos ingredientes. Bolo sem cobertura e com cobertura pedem preços diferentes.</p>
<p><b>Cortar fatias de tamanhos diferentes.</b> Marque a fôrma antes de cortar: se sair 10 fatias em vez de 12, cada uma precisa custar mais.</p>
<p><b>Não contar o gás.</b> Forno ligado por quase uma hora pesa no custo de cada bolo.</p>
<h2>Perguntas frequentes</h2>
<p><b>Quanto cobrar por um bolo caseiro?</b> Faça a conta com os seus custos. No exemplo, R$ 48,00 o bolo de cenoura com cobertura; bolo simples, sem cobertura, sai mais barato.</p>
<p><b>Quanto cobrar pela fatia?</b> Divida o preço do bolo pelo número de fatias e some a embalagem da fatia. No exemplo, R$ 4,00 mais o saquinho.</p>
<p><b>Quanto vale a minha hora?</b> Divida quanto quer ganhar no mês pelas horas que trabalha. Ex.: R$ 2.000 ÷ 120 h ≈ R$ 16,67 por hora.</p>
<h2>Outras calculadoras</h2>
<p><a href="/precifica/bolo-de-pote/">Preço de bolo de pote</a> · <a href="/precifica/brownie/">Preço de brownie</a> · <a href="/precifica/">Calculadora geral de preço</a></p>""")
