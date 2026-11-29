# Rascunho (ciclo 46, 29/11): página /cookie/. Publicar em 03/12 (02/12 já tem bolo de aniversário e coxinha: cookie é a 3ª).
# Colar o dict na lista do build.py, opção no menu (<option value="cookie/">Cookie</option>), links em brownie/biscoito e no sitemap.
# Conta conferida com python no ciclo 46: material (75+15+5)/30 = 3,1667; tempo 3 h x 15 / 30 = 1,50; custo 4,6667;
# preço 4,6667/0,75 = 6,22 (cookie de ~80 g); kit com 4 = 24,89; mínimo 4,6667/0,95 = 4,91.
PAGINA = dict(slug="cookie",title="Quanto cobrar por cookie: calculadora grátis",
  desc="Vai vender cookie artesanal? Calcule o preço por unidade e por kit: manteiga, chocolate, embalagem, gás, seu tempo e taxas. Grátis e sem cadastro.",
  h1="Quanto cobrar por cookie artesanal?",
  sub="Cookie recheado vende o ano todo e vira presente no Natal, avulso ou em kit. Preencha os custos de <b>uma fornada</b> e quantos cookies ela rende. No exemplo, cada um sai por <b>R$ 6,22</b> (kit com 4 por R$ 24,89).",
  lab=["Ingredientes da fornada<small>farinha, manteiga, açúcar mascavo, ovos, gotas ou pedaços de chocolate, recheio</small>","Saquinhos individuais e etiquetas","Gás do forno","Cookies que a fornada rende"],
  vals=[75,15,5,30,3,15,5,20],
  art="""<h2>Exemplo resolvido: 30 cookies de 80 g</h2>
<p>Os números abaixo são os que já vêm preenchidos na calculadora. São um <b>exemplo</b> com preços de mercado comuns (estimativa nossa): troque pelos valores das suas notas.</p>
<ul>
<li><b>Ingredientes:</b> R$ 75,00 (500 g de manteiga R$ 22,00; 1 kg de chocolate em gotas ou barra R$ 35,00; farinha, açúcar mascavo, ovos e essência R$ 18,00).</li>
<li><b>Rendimento:</b> 30 cookies de cerca de 80 g.</li>
<li><b>Embalagem:</b> saquinho individual com etiqueta a R$ 0,50 = R$ 15,00. <b>Gás:</b> R$ 5,00.</li>
<li><b>Tempo:</b> 3 h de trabalho (massa, descanso na geladeira, modelar, assar em levas, esfriar, embalar), a R$ 15 por hora = R$ 45,00.</li>
<li><b>Taxa da maquininha:</b> 5%. <b>Lucro do negócio:</b> 20%.</li>
</ul>
<p><b>A conta por cookie:</b> material = (75,00 + 15,00 + 5,00) ÷ 30 = R$ 3,17; tempo = 45,00 ÷ 30 = R$ 1,50; custo = R$ 4,67.<br>
Preço = 4,67 ÷ (1 − 0,05 − 0,20) = 4,67 ÷ 0,75 = <b>R$ 6,22 cada</b>, ou <b>R$ 24,89 o kit com 4</b>.<br>
Abaixo de R$ 4,91 cada (4,67 ÷ 0,95) você não paga nem o material e as suas horas depois da taxa.</p>
<h2>Cookie recheado custa mais</h2>
<p>Recheio de Nutella, doce de leite ou brigadeiro pode dobrar o custo do chocolate. Faça uma conta para cada sabor: some o recheio no campo de ingredientes e veja o preço novo na hora.</p>
<h2>Erros comuns</h2>
<p><b>Usar o preço do chocolate em promoção.</b> Se a próxima compra for mais cara, o lucro some. Calcule com o preço que você paga normalmente.</p>
<p><b>Esquecer os cookies que quebram ou ficam feios.</b> Se de 30 sobram 27 bons, ponha 27 no rendimento.</p>
<p><b>Vender sem saquinho fechado.</b> Cookie amolece em poucas horas no ar. O saquinho custa centavos e segura a venda.</p>
<h2>Perguntas frequentes</h2>
<p><b>Quanto tempo dura o cookie?</b> Em saquinho bem fechado, uns 5 a 7 dias. Escreva a validade na etiqueta.</p>
<p><b>Dá para vender cookie como renda extra no Natal?</b> Sim: kit com 4 ou 6 numa caixinha com fita vira presente de amigo secreto. Some a caixa e a fita no campo de embalagem.</p>
<p><b>Quanto vale a minha hora?</b> Divida quanto quer ganhar no mês pelas horas que trabalha. Ex.: R$ 2.000 ÷ 120 h ≈ R$ 16,67 por hora.</p>
<h2>Outras calculadoras</h2>
<p><a href="/precifica/brownie/">Preço de brownie</a> · <a href="/precifica/biscoito-de-natal/">Preço de biscoito de Natal</a> · <a href="/precifica/brigadeiro/">Preço de brigadeiro</a></p>""")
