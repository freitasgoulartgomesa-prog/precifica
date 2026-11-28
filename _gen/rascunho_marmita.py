# Rascunho (ciclo 42, 28/11): página /marmita/. Publicar em 01/12: colar o dict na lista do build.py,
# opção no menu (<option value="marmita/">Marmita</option>), link na /ifood/ e na /farofa-de-natal/; sitemap sai do build.
# Conta conferida com python no ciclo 42: material (85+12+6)/10 = 10,30; tempo 3 h x 15 / 10 = 4,50; custo 14,80;
# preço 14,80/0,75 = 19,7333 (R$ 19,73); 5 marmitas = 98,67; mínimo 14,80/0,95 = 15,5789 (R$ 15,58).
PAGINA = dict(slug="marmita",title="Quanto cobrar por marmita: calculadora grátis",
  desc="Vai vender marmita para fazer renda extra? Calcule o preço de cada uma: arroz, feijão, carne, legumes, embalagem, gás, seu tempo e taxas. Grátis.",
  h1="Quanto cobrar por marmita?",
  sub="Marmita é uma das rendas extras mais procuradas: vende o ano todo, para vizinhos, obras e escritórios. Preencha os custos de <b>um lote</b> e quantas marmitas ele rende. No exemplo, cada marmita sai por <b>R$ 19,73</b>.",
  lab=["Ingredientes do lote<small>arroz, feijão, carne ou frango, legumes, salada, óleo e temperos</small>","Embalagens (marmitex com tampa), talheres e etiquetas","Gás do fogão e do forno","Marmitas que o lote rende"],
  vals=[85,12,6,10,3,15,5,20],
  art="""<h2>Exemplo resolvido: lote de 10 marmitas de cerca de 500 g</h2>
<p>Os números abaixo são os que já vêm preenchidos na calculadora. São um <b>exemplo</b> com preços de mercado comuns (estimativa nossa): troque pelos valores das suas notas.</p>
<ul>
<li><b>Ingredientes:</b> R$ 85,00 (frango 1,5 kg R$ 30,00, arroz 1 kg R$ 6,00, feijão 500 g R$ 5,00, legumes e salada R$ 22,00, farofa ou macarrão R$ 8,00, óleo, alho, cebola e temperos R$ 14,00).</li>
<li><b>Rendimento:</b> 10 marmitas de cerca de 500 g (arroz, feijão, mistura, legume e salada).</li>
<li><b>Embalagem:</b> 10 marmitex de alumínio ou plástico com tampa, talher e etiqueta a R$ 1,20 = R$ 12,00. <b>Gás:</b> R$ 6,00 (fogão por cerca de 2 h e um pouco de forno).</li>
<li><b>Tempo:</b> 3 h de trabalho (pré-preparo, cozinhar, montar, fechar e etiquetar), a R$ 15 por hora = R$ 45,00.</li>
<li><b>Taxa da maquininha ou Pix com taxa:</b> 5%. <b>Lucro do negócio:</b> 20%.</li>
</ul>
<p><b>A conta por marmita:</b> material = (85,00 + 12,00 + 6,00) ÷ 10 = R$ 10,30; tempo = 45,00 ÷ 10 = R$ 4,50; custo = R$ 14,80.<br>
Preço = 14,80 ÷ (1 − 0,05 − 0,20) = 14,80 ÷ 0,75 = <b>R$ 19,73 a marmita</b>.<br>
Abaixo de R$ 15,58 (14,80 ÷ 0,95) você não paga nem o material e as suas horas depois da taxa.</p>
<h2>Pacote da semana</h2>
<p>Muita gente compra 5 marmitas de uma vez (segunda a sexta). No exemplo, 5 marmitas saem por cerca de <b>R$ 98,67</b>. Se quiser dar desconto no pacote, tire do lucro, nunca do custo: com 10% de lucro em vez de 20%, cada uma sai por R$ 17,41 (14,80 ÷ 0,85).</p>
<h2>Vender por aplicativo</h2>
<p>No iFood e em outros aplicativos a comissão é bem maior que a da maquininha, e o preço precisa subir para o lucro não sumir. Faça a conta com a taxa do seu plano na <a href="/precifica/ifood/">calculadora de preço para iFood</a>.</p>
<h2>Erros comuns</h2>
<p><b>Não pesar a porção.</b> Se uma marmita leva 150 g de frango e outra 250 g, o lote rende menos que o previsto. Pese a mistura e use sempre a mesma concha.</p>
<p><b>Esquecer a embalagem e o talher.</b> Marmitex, tampa, talher, guardanapo e etiqueta somam mais de R$ 1 por marmita: entram no custo.</p>
<p><b>Cobrar o mesmo com carne mais cara.</b> Bife, costela ou peixe custam bem mais que frango: faça um preço para cada cardápio ou um "dia especial" mais caro.</p>
<h2>Perguntas frequentes</h2>
<p><b>Quanto cobrar por uma marmita?</b> Faça a conta com os seus custos. No exemplo, R$ 19,73 a marmita de 500 g com frango; com carne vermelha o preço sobe, com ovo ou linguiça cai.</p>
<p><b>Preciso de licença para vender marmita?</b> Para vender com regularidade, o comum é abrir um MEI e seguir as regras da vigilância sanitária da sua cidade (cozinha limpa, comida bem guardada, validade na etiqueta). Confira na prefeitura.</p>
<p><b>Quanto tempo a marmita dura?</b> Na geladeira, o comum é consumir em poucos dias; congelada, dura bem mais. Escreva na etiqueta a data de preparo e como guardar.</p>
<p><b>Quanto vale a minha hora?</b> Divida quanto quer ganhar no mês pelas horas que trabalha. Ex.: R$ 2.000 ÷ 120 h ≈ R$ 16,67 por hora.</p>
<h2>Outras calculadoras</h2>
<p><a href="/precifica/ifood/">Preço para iFood</a> · <a href="/precifica/quantos-salgados/">Quantos salgados por pessoa</a> · <a href="/precifica/pernil-assado/">Preço de pernil assado</a></p>""")
