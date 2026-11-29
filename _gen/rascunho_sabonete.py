# Rascunho (ciclo 52, 29/11): página /sabonete-artesanal/. Publicar em 05/12.
# Colar o dict na lista do build.py, opção no menu (<option value="sabonete-artesanal/">Sabonete artesanal</option>), links em vela-aromatica/cesta-de-natal/bijuteria e no sitemap.
# Conta conferida com python no ciclo 52: material (47+15+1)/10 = 6,30; tempo 1,5 h x 15 / 10 = 2,25; custo 8,55;
# preço 8,55/0,75 = 11,40; kit de 3 = 34,20; mínimo 8,55/0,95 = 9,00.
PAGINA = dict(slug="sabonete-artesanal",title="Quanto cobrar por sabonete artesanal: calculadora grátis",
  desc="Vai vender sabonete artesanal no Natal? Calcule o preço de cada sabonete: base, essência, corante, embalagem, seu tempo e taxas. Exemplo resolvido.",
  h1="Quanto cobrar por sabonete artesanal?",
  sub="Sabonete artesanal é lembrancinha, presente de Natal e item de cesta. Preencha os custos de <b>um lote</b> e quantos sabonetes ele rende. No exemplo, cada sabonete sai por <b>R$ 11,40</b> (kit de 3 por R$ 34,20).",
  lab=["Materiais do lote<small>base glicerinada, essência, corante</small>","Embalagens, rótulos e fita","Energia (micro-ondas ou banho-maria)","Sabonetes que o lote rende"],
  vals=[47,15,1,10,1.5,15,5,20],
  art="""<h2>Exemplo resolvido: 10 sabonetes de 90 g</h2>
<p>Os números abaixo são os que já vêm preenchidos na calculadora. São um <b>exemplo</b> com preços de mercado comuns (estimativa nossa): troque pelos valores das suas notas.</p>
<ul>
<li><b>Materiais:</b> R$ 47,00 (1 kg de base glicerinada R$ 32,00; essência 30 ml R$ 12,00; corante R$ 3,00).</li>
<li><b>Rendimento:</b> 10 sabonetes de cerca de 90 g (já descontada a sobra que fica na panela).</li>
<li><b>Embalagem:</b> 10 caixinhas ou papel com rótulo e fita a R$ 1,50 = R$ 15,00. <b>Energia:</b> R$ 1,00.</li>
<li><b>Tempo:</b> 1 h 30 de trabalho (derreter, perfumar, enformar, desenformar, embalar), a R$ 15 por hora = R$ 22,50.</li>
<li><b>Taxa da maquininha:</b> 5%. <b>Lucro do negócio:</b> 20%.</li>
</ul>
<p><b>A conta por sabonete:</b> material = (47,00 + 15,00 + 1,00) ÷ 10 = R$ 6,30; tempo = 22,50 ÷ 10 = R$ 2,25; custo = R$ 8,55.<br>
Preço = 8,55 ÷ (1 − 0,05 − 0,20) = 8,55 ÷ 0,75 = <b>R$ 11,40 o sabonete</b>, ou <b>R$ 34,20 o kit de 3</b>.<br>
Abaixo de R$ 9,00 o sabonete (8,55 ÷ 0,95), você não paga nem o material e as suas horas depois da taxa.</p>
<h2>Erros comuns</h2>
<p><b>Esquecer a embalagem no preço.</b> Caixinha, rótulo e fita pesam no custo de um sabonete pequeno: entram na conta.</p>
<p><b>Cobrar igual por tamanhos diferentes.</b> Sabonete de 50 g e de 90 g não custam o mesmo: refaça a conta para cada forma.</p>
<p><b>Não contar as peças que saem feias.</b> Bolha, rachadura ou forma que gruda: divida pelo número de sabonetes bons.</p>
<h2>Perguntas frequentes</h2>
<p><b>Precisa de autorização para vender sabonete?</b> Sabonete é cosmético e, para vender em loja ou com marca, a Anvisa tem regras próprias. Para vender pouco entre conhecidos, informe-se antes e use rótulo com ingredientes.</p>
<p><b>Vale vender em kit?</b> Kit de 3 aromas em caixinha vende bem como lembrancinha e presente de amigo secreto: some a caixa na embalagem.</p>
<p><b>Quanto vale a minha hora?</b> Divida quanto quer ganhar no mês pelas horas que trabalha. Ex.: R$ 2.000 ÷ 120 h ≈ R$ 16,67 por hora.</p>
<h2>Outras calculadoras</h2>
<p><a href="/precifica/vela-aromatica/">Vela aromática</a> · <a href="/precifica/cesta-de-natal/">Cesta de Natal</a> · <a href="/precifica/bijuteria/">Preço de bijuteria</a></p>""")
