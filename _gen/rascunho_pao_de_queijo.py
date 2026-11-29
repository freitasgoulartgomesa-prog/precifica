# Rascunho (ciclo 50, 29/11): página /pao-de-queijo/. Publicar em 04/12.
# Colar o dict na lista do build.py, opção no menu (<option value="pao-de-queijo/">Pão de queijo</option>), links em salgados/marmita e no sitemap.
# Conta conferida com python no ciclo 50: material (48,5+4+2)/80 = 0,6813; tempo 2 h x 15 / 80 = 0,375; custo 1,0562;
# preço 1,0562/0,75 = 1,4083 (1,41); pacote de 20 = 28,17 (~R$ 40,24 o kg de 700 g); mínimo 1,0562/0,95 = 1,1118 (pacote 22,24).
PAGINA = dict(slug="pao-de-queijo",title="Quanto cobrar por pão de queijo congelado: calculadora",
  desc="Vai vender pão de queijo congelado? Calcule o preço da unidade e do pacote: polvilho, queijo, ovos, saquinho, gás, seu tempo e taxas. Exemplo resolvido.",
  h1="Quanto cobrar por pão de queijo?",
  sub="Pão de queijo congelado vende o ano todo, por encomenda ou na vizinhança. Preencha os custos de <b>uma receita</b> e quantos pães ela rende. No exemplo, cada um sai por <b>R$ 1,41</b> (pacote de 20 por R$ 28,17).",
  lab=["Ingredientes da receita<small>polvilho, queijo meia cura, ovos, leite, óleo, sal</small>","Saquinhos para congelar","Gás do fogão","Pães que a receita rende"],
  vals=[48.5,4,2,80,2,15,5,20],
  art="""<h2>Exemplo resolvido: 80 pães de queijo congelados</h2>
<p>Os números abaixo são os que já vêm preenchidos na calculadora. São um <b>exemplo</b> com preços de mercado comuns (estimativa nossa): troque pelos valores das suas notas.</p>
<ul>
<li><b>Ingredientes:</b> R$ 48,50 (1 kg de polvilho R$ 12,00; 500 g de queijo meia cura R$ 25,00; 4 ovos R$ 4,00; 1 litro de leite R$ 5,00; óleo R$ 2,00; sal R$ 0,50).</li>
<li><b>Rendimento:</b> 80 pães de cerca de 35 g, em 4 pacotes de 20.</li>
<li><b>Saquinhos:</b> 4 a R$ 1,00 = R$ 4,00. <b>Gás:</b> R$ 2,00 (escaldar o polvilho).</li>
<li><b>Tempo:</b> 2 h de trabalho (escaldar, sovar, enrolar, congelar na assadeira, ensacar), a R$ 15 por hora = R$ 30,00.</li>
<li><b>Taxa da maquininha:</b> 5%. <b>Lucro do negócio:</b> 20%.</li>
</ul>
<p><b>A conta por pão de queijo:</b> material = (48,50 + 4,00 + 2,00) ÷ 80 = R$ 0,68; tempo = 30,00 ÷ 80 = R$ 0,38; custo = R$ 1,06.<br>
Preço = 1,06 ÷ (1 − 0,05 − 0,20) = 1,06 ÷ 0,75 = <b>R$ 1,41 o pão de queijo</b>, ou <b>R$ 28,17 o pacote de 20</b> (cerca de 700 g).<br>
Abaixo de R$ 1,11 a unidade (1,06 ÷ 0,95), ou R$ 22,24 o pacote, você não paga nem o material e as suas horas depois da taxa.</p>
<h2>Erros comuns</h2>
<p><b>Esquecer o queijo no preço.</b> O queijo é metade do custo: se ele subir, refaça a conta.</p>
<p><b>Vender por quilo sem pesar.</b> Pese um pacote antes e diga o peso na etiqueta: o cliente compara com o do mercado.</p>
<p><b>Não contar o tempo de enrolar.</b> Enrolar 80 bolinhas leva quase metade do trabalho.</p>
<h2>Perguntas frequentes</h2>
<p><b>Quanto tempo dura congelado?</b> Uns 3 meses no freezer, bem fechado. Escreva a data no pacote.</p>
<p><b>Vale vender assado?</b> Assado vende na hora, para café ou festa: some o gás do forno e o tempo de assar na calculadora.</p>
<p><b>Quanto vale a minha hora?</b> Divida quanto quer ganhar no mês pelas horas que trabalha. Ex.: R$ 2.000 ÷ 120 h ≈ R$ 16,67 por hora.</p>
<h2>Outras calculadoras</h2>
<p><a href="/precifica/quantos-salgados/">Salgados para festa</a> · <a href="/precifica/coxinha/">Preço de coxinha</a> · <a href="/precifica/marmita/">Preço de marmita</a></p>""")
