# Rascunho (ciclo 63, 01/12): página /esfiha/. Publicar em 09/12: colar o dict na lista do build.py,
# opção no menu (<option value="esfiha/">Esfiha</option>), link na /quantos-salgados/ e na /coxinha/; sitemap sai do build.
# Conta conferida com python no ciclo 63: material (48+6+5)/40 = 1,475; tempo 3 h x 15 / 40 = 1,125; custo 2,60;
# preço 2,60/0,75 = 3,4667 (R$ 3,47); 10 unidades 34,67; mínimo 2,60/0,95 = 2,7368 (R$ 2,74); lucro 10%: /0,85 = 3,0588 (R$ 3,06).
PAGINA = dict(slug="esfiha",title="Quanto cobrar por esfiha: calculadora grátis",
  desc="Vai vender esfiha de carne, frango ou queijo? Calcule o preço de cada uma: massa, recheio, embalagem, gás, seu tempo e taxas. Grátis.",
  h1="Quanto cobrar por esfiha?",
  sub="Esfiha vende bem em festa, no delivery e por encomenda. Preencha os custos de <b>uma fornada</b> e quantas esfihas ela rende. No exemplo, cada esfiha sai por <b>R$ 3,47</b>.",
  lab=["Ingredientes da fornada<small>farinha, fermento, óleo, carne moída, tomate, cebola e temperos</small>","Bandejas e sacos","Gás do forno","Esfihas que a fornada rende"],
  vals=[48,6,5,40,3,15,5,20],
  art="""<h2>Exemplo resolvido: 40 esfihas abertas de carne</h2>
<p>Os números abaixo são os que já vêm preenchidos na calculadora. São um <b>exemplo</b> com preços de mercado comuns (estimativa nossa): troque pelos valores das suas notas.</p>
<ul>
<li><b>Ingredientes:</b> R$ 48,00 para 40 esfihas médias (massa R$ 14,00; 1 kg de carne moída, tomate, cebola e temperos R$ 34,00).</li>
<li><b>Embalagem:</b> bandejas e sacos, R$ 6,00. <b>Gás:</b> cerca de 50 minutos de forno no total, R$ 5,00.</li>
<li><b>Tempo:</b> 3 h de trabalho (massa, recheio, abrir, assar e embalar), a R$ 15 por hora = R$ 45,00.</li>
<li><b>Taxa da maquininha:</b> 5%. <b>Lucro do negócio:</b> 20%.</li>
</ul>
<p><b>A conta por esfiha:</b> material = (48,00 + 6,00 + 5,00) ÷ 40 = R$ 1,475; tempo = 45,00 ÷ 40 = R$ 1,125; custo = R$ 2,60.<br>
Preço = 2,60 ÷ (1 − 0,05 − 0,20) = 2,60 ÷ 0,75 = <b>R$ 3,47 a esfiha</b> (R$ 34,67 a dezena).<br>
Abaixo de R$ 2,74 (2,60 ÷ 0,95) você não paga nem o material e as suas horas depois da taxa.</p>
<h2>Encomenda grande</h2>
<p>Para festa, use a <a href="/precifica/quantos-salgados/">calculadora de quantos salgados por pessoa</a> e multiplique pelo preço da unidade. Se quiser dar desconto no pedido grande, tire do lucro, nunca do custo: com 10% de lucro em vez de 20%, a esfiha sai por R$ 3,06 (2,60 ÷ 0,85).</p>
<h2>Erros comuns</h2>
<p><b>Usar o mesmo preço para todos os sabores.</b> Carne e queijo custam mais que escarola ou frango desfiado. Faça uma conta por sabor.</p>
<p><b>Esquecer a perda.</b> Esfiha que queima ou abre no forno não vende. Se perde 2 de 40, divida por 38.</p>
<p><b>Não contar o tempo da massa.</b> Sovar e esperar crescer também é trabalho: entra nas horas.</p>
<h2>Perguntas frequentes</h2>
<p><b>Quanto cobrar por uma esfiha?</b> Faça a conta com os seus custos. No exemplo, R$ 3,47 a esfiha aberta de carne de tamanho médio.</p>
<p><b>Mini esfiha para festa sai mais barata?</b> Sim, porque usa menos recheio, mas dá mais trabalho por unidade. Refaça a conta com o rendimento da fornada de mini.</p>
<p><b>Quanto vale a minha hora?</b> Divida quanto quer ganhar no mês pelas horas que trabalha. Ex.: R$ 2.000 ÷ 120 h ≈ R$ 16,67 por hora.</p>
<h2>Outras calculadoras</h2>
<p><a href="/precifica/quantos-salgados/">Quantos salgados por pessoa</a> · <a href="/precifica/torta-salgada/">Preço de torta salgada</a> · <a href="/precifica/">Calculadora geral de preço</a></p>""")
