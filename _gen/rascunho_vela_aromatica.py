# Rascunho (ciclo 51, 29/11): página /vela-aromatica/. Publicar em 05/12.
# Colar o dict na lista do build.py, opção no menu (<option value="vela-aromatica/">Vela aromática</option>), links em cesta-de-natal/bijuteria/croche e no sitemap.
# Conta conferida com python no ciclo 51: material (83+35+2)/7 = 17,1429; tempo 2 h x 15 / 7 = 4,2857; custo 21,4286;
# preço 21,4286/0,75 = 28,5714 (28,57); kit de 3 = 85,71; mínimo 21,4286/0,95 = 22,5564 (22,56).
PAGINA = dict(slug="vela-aromatica",title="Quanto cobrar por vela aromática: calculadora grátis",
  desc="Vai vender vela aromática no Natal? Calcule o preço de cada vela: cera, essência, pavio, pote, rótulo, seu tempo e taxas. Exemplo resolvido.",
  h1="Quanto cobrar por vela aromática?",
  sub="Vela aromática em pote é presente de Natal, amigo secreto e cesta. Preencha os custos de <b>um lote</b> e quantas velas ele rende. No exemplo, cada vela sai por <b>R$ 28,57</b> (kit de 3 por R$ 85,71).",
  lab=["Materiais do lote<small>cera de soja, essência, pavios, corante</small>","Potes, tampas, rótulos e laço","Gás do fogão (banho-maria)","Velas que o lote rende"],
  vals=[83,35,2,7,2,15,5,20],
  art="""<h2>Exemplo resolvido: 7 velas de 140 g em pote de vidro</h2>
<p>Os números abaixo são os que já vêm preenchidos na calculadora. São um <b>exemplo</b> com preços de mercado comuns (estimativa nossa): troque pelos valores das suas notas.</p>
<ul>
<li><b>Materiais:</b> R$ 83,00 (1 kg de cera de soja R$ 45,00; essência 100 ml R$ 30,00; 10 pavios com base R$ 5,00; corante R$ 3,00).</li>
<li><b>Rendimento:</b> 7 velas de cerca de 140 g.</li>
<li><b>Embalagem:</b> 7 potes de vidro com tampa a R$ 4,00 = R$ 28,00, mais rótulos e laço R$ 7,00 = R$ 35,00. <b>Gás:</b> R$ 2,00.</li>
<li><b>Tempo:</b> 2 h de trabalho (derreter, perfumar, envasar, esperar firmar, rotular), a R$ 15 por hora = R$ 30,00.</li>
<li><b>Taxa da maquininha:</b> 5%. <b>Lucro do negócio:</b> 20%.</li>
</ul>
<p><b>A conta por vela:</b> material = (83,00 + 35,00 + 2,00) ÷ 7 = R$ 17,14; tempo = 30,00 ÷ 7 = R$ 4,29; custo = R$ 21,43.<br>
Preço = 21,43 ÷ (1 − 0,05 − 0,20) = 21,43 ÷ 0,75 = <b>R$ 28,57 a vela</b>, ou <b>R$ 85,71 o kit de 3</b>.<br>
Abaixo de R$ 22,56 a vela (21,43 ÷ 0,95), você não paga nem o material e as suas horas depois da taxa.</p>
<h2>Erros comuns</h2>
<p><b>Esquecer o pote no preço.</b> Pote, tampa e rótulo custam quase tanto quanto a cera: entram na conta.</p>
<p><b>Usar só um pouco de essência para economizar.</b> Vela sem cheiro volta como reclamação. Teste a dose antes e coloque o custo certo.</p>
<p><b>Não contar as velas que dão errado.</b> Se uma em cada lote racha ou afunda, divida pelo número de velas boas.</p>
<h2>Perguntas frequentes</h2>
<p><b>Precisa de autorização para vender vela?</b> Vela não é alimento. Para vender com nota, o MEI resolve; use rótulo com cuidados de uso (não deixar acesa sem ninguém perto).</p>
<p><b>Vale vender em kit?</b> Kit de 3 com aromas diferentes vende bem como presente: some uma caixa ou saquinho na embalagem.</p>
<p><b>Quanto vale a minha hora?</b> Divida quanto quer ganhar no mês pelas horas que trabalha. Ex.: R$ 2.000 ÷ 120 h ≈ R$ 16,67 por hora.</p>
<h2>Outras calculadoras</h2>
<p><a href="/precifica/cesta-de-natal/">Cesta de Natal</a> · <a href="/precifica/bijuteria/">Preço de bijuteria</a> · <a href="/precifica/croche/">Preço de crochê</a></p>""")
