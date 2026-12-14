# Críticas, limitações e achados: réplica do SHELscape (Naqvi & Rehm, 2014)

Este documento acompanha o notebook `naqvi_rehm_2014_shelscape.ipynb`, que reimplementa em Python (numpy e pandas) o modelo de Naqvi, A. A. e Rehm, M. (2014), *A multi-agent model of a low income economy: simulating the distributional effects of natural disasters*, Journal of Economic Interaction and Coordination, DOI 10.1007/s11403-014-0137-1.

A réplica segue o texto de 2014: todas as equações (1–23), as Tabelas 2, 3 e 7 e as Figs. 7–20. O mercado de comida segue as equações ao pé da letra: é fechado, a comida se conserva e não há importação. O código NetLogo de 2017 (v2.0, Naqvi 2017, *World Development*) foi lido apenas como referência, sem ser executado. Onde ele difere do texto de 2014, valeu o texto de 2014.

---

## 1. Críticas

### 1.1 O código de 2014 não foi publicado

O artigo informa que o modelo foi programado em NetLogo, mas o código da versão 1.0 nunca foi disponibilizado. O único código público é o da versão 2.0, publicado com Naqvi (2017), *Deep Impact: Geo-simulations as a policy toolkit for natural disasters* (DOI 10.1016/j.worlddev.2017.05.015). Ele é **outro modelo**: usa geografia GIS, simula um terremoto com perda de vidas e tem desemprego e tempo de viagem. A leitura do arquivo `.nlogo` mostra diferenças nas próprias regras que o artigo de 2014 descreve:

| Mecanismo | Texto de 2014 | Código v2.0 (2017) |
|---|---|---|
| Preço (eq. 18) | $p_t = D_{t-1}/S_{t-1}$ | ajuste parcial: $p \leftarrow p + 0{,}25\,(D/S - p)$; sem oferta, $p \leftarrow p + 0{,}01$; teto de 200 |
| Estoque no mercado | não existe | o mercado guarda estoque e libera 80% por dia |
| Oferta adaptativa (eqs. 13–14) | "aumenta aos poucos" | $+2$ unidades se o preço líquido da distância supera o custo, $-1$ caso contrário |
| Entesouramento (eq. 11) | $\beta=\max(d_h,\bar\beta)$ | venda fixa de 80% do estoque restante |
| Preço de reserva (eq. 12) | $\lambda/(1-\beta)+\hat\chi$ | $4\lambda/((1-\text{transf.})\cdot 0{,}8)$, com a distância subtraída do preço de venda |
| Demanda desejada (eq. 5) | $\max(\delta_F\bar C_F,\ \bar\alpha_F y/p)$ | $\max(7\,\bar C_F,\ \bar\alpha_F (y-\text{custo})/p)$, sem $\delta_F$ |
| Logística da renda (eq. 21) | $1/(1+1500\,e^{-3{,}6x})$ | $1/(1+1000\,e^{-3{,}5x})$ |
| Logística da distância (eq. 23) | $1-1/(1{,}05+30\,e^{-8{,}5d})$ | $1-1/(1+100\,e^{-12d})$ |
| Sorteios na migração | 5 | 3 (`trials?`) |
| Quem decide migrar | "cada trabalhador" | só 8 trabalhadores sorteados por tick |
| Mudança | não descrita | viagem pela rede, com velocidade fixa |
| Índice de preços da renda real (eq. 20) | $\sum_j\phi_j p_j$ com $\phi=0{,}5$ | só o preço do trigo |

O código também contém constantes comentadas como *"conversion rate for paper"* (salário × 4, consumo mínimo × 7), sem explicação. Isso confirma que os números publicados dependem de conversões de unidades que o texto não informa. Na prática, o artigo de 2014 **não é replicável numericamente**; só os mecanismos podem ser reproduzidos.

### 1.2 Parâmetros e regras essenciais que faltam no texto

- **Passo da oferta adaptativa** (eqs. 13–14): o texto diz só "incrementally". O notebook usa $\Delta$ = 1% da oferta normal por dia.
- **Frequência da decisão de migrar**: o texto não diz quantos trabalhadores decidem por dia. A leitura literal (todos, todo dia) leva a um ciclo de "liga e desliga" em que até 98% dos trabalhadores mudam de lugar num único dia (Seção 11 do notebook). O notebook usa $\nu$ = 10% por dia, calibrado no pico de migração da Fig. 13.
- **Excesso de demanda e falta de oferta**: o texto não diz o que acontece quando a demanda supera a oferta ou quando ninguém oferta num mercado.
- **Condições iniciais e aquecimento**: o texto não informa poupança, estoques e preços iniciais, nem o tempo de aquecimento. A poupança de ~40 USD na Fig. 11h só é compatível com cerca de 6 anos de acúmulo partindo de zero.
- **Políticas**: o texto não diz de onde vem a comida do programa (dos estoques? da produção? de fora?), nem a que preço ela é comprada, nem se a transferência em dinheiro é renda ou riqueza.

### 1.3 Equações com problemas de notação ou de unidades

- **Eq. 5** lida ao pé da letra ($\max(\delta_F\bar C_F, \ldots)$) faria cada agente comprar 10 dias de comida todo dia e gastar a poupança mesmo sem choque. Ela só faz sentido como meta de estoque.
- **Eq. 8** ignora o gasto com o bem G; sem ele o modelo não é consistente em estoque e fluxo.
- **Eq. 10** define o estoque de forma implícita ($x_{Ft}$ aparece dos dois lados).
- **Eq. 11** compara uma quantidade ($d_{ht}$, em unidades) com uma fração ($\bar\beta_j$).
- **Eqs. 16–17**: a exportação $E$ está em quantidade na eq. 16 e é somada a valores em moeda na eq. 17. Fica implícito que ela é vendida a $\lambda$.
- **Eq. 18** usa $D_{t-1}/S_{t-1}$, mas a eq. 9 converte o gasto de hoje em quantidade com o preço de hoje. Se a eq. 18 for aplicada literalmente, sem liquidar o mercado, a comida não se conserva.

### 1.4 Validação parcialmente circular

A Tabela 4 apresenta o consumo de 2611 kcal (1,51 kg) como validação. No entanto, a conversão entre unidades do modelo e kg/kcal só é possível fixando esse mesmo consumo. Na réplica, 2611 kcal é o alvo da calibração de $\bar C_F$, e portanto não pode servir de teste.

### 1.5 Afirmações do texto que não se confirmam

- "A densidade de probabilidade da logística é normal" (Seção 3.6): a derivada da função logística é a densidade **logística**, que tem caudas mais pesadas que a normal.
- "$\Gamma_{\hat y}\approx 0{,}5$ quando a renda dobra": o valor exato é 0,47. A diferença é pequena e aceitável.

---

## 2. Limitações e inconsistências

### 2.1 Interpretações adotadas

As 16 escolhas de interpretação estão na tabela "Leitura literal × interpretação adotada", no início do notebook. As que mais pesam no resultado:

1. **Eq. 5** como meta de estoque: $\tilde d=\max(\delta_F\bar C_F - x_F,\ \bar\alpha_F y/p_{t-1})$.
2. **Eq. 11** como fração: $\beta=\max(\tilde d_h/x_h,\bar\beta)$, com $\tilde d_h$ da eq. 5 aplicada ao dono (renda $\Pi_{t-1}$) e teto de 0,95.
3. **Eqs. 13–14**: a oferta parte do que foi **vendido** ontem, $q_{hk,t}=s_{hk,t-1}\pm\Delta$.
4. **Eq. 18** com mercado fechado: liquidação no dia com $P=D/S$, que vira o $p_{t-1}$ de amanhã.
5. **Migração**: moda de 5 sorteios, só uma fração $\nu$ reavalia por dia, chegada instantânea ao patrão de maior salário.
6. **Choque**: $x$ e $\bar\upsilon$ caem 70% juntos (com $\bar\upsilon$ fixo, a renda dos trabalhadores cairia 87%, contra ~60% na Fig. 11a).

### 2.2 Unidades incompatíveis

A Tabela 3 dá $\bar x$ = 8 kg/dia por dono e a Tabela 2 dá $\bar C_F$ = 1 kg. Com 60 donos, 1000 trabalhadores, $\lambda=1$ e $\bar\upsilon$ = 1,6, a renda média de um trabalhador é $6{,}4\cdot 60/1000 = 0{,}384$ unidades de moeda. Com o preço de reserva de $\lambda/(1-\bar\beta)=1{,}25$, isso compra cerca de 0,26 unidade de comida por dia, um quarto de 1 kg. A produção total (45 · 8 = 360 kg/dia) também não alimenta 1060 pessoas a 1,51 kg/dia (seriam 1600 kg/dia). A unidade de comida do modelo não pode ser o kg. Na réplica, $\bar C_F$ = 0,171 unidade e 1 unidade ≈ 5,8 kg.

### 2.3 A Tabela 4 é inconsistente por dentro

- **Consumo**: $0{,}9 \cdot 0{,}254 / 0{,}231 = 0{,}99$ kg/dia, e não os 1,51 kg da tabela.
- **Participação dos trabalhadores**: $1000/1060 = 94{,}34\%$, e não 94,84%.
- **Renda**: com os parâmetros da Tabela 3 a renda média é forçosamente 0,384 unidade de moeda/dia, e não 0,254. Para o 0,254 aparecer é preciso uma conversão de moeda que não está no texto.

### 2.4 Déficit físico de comida depois do choque

Depois do choque, as vilas produzem $45 \cdot 2{,}4 = 108$ unidades/dia. Os donos retêm pelo menos 20%, então chegam ao mercado no máximo ~86 unidades. O mínimo dos trabalhadores é $1000\cdot\bar C_F\approx 171$ unidades/dia: a produção inteira cobre só 63% dele. Os estoques acumulados antes do choque (≈ 3000 unidades) cobrem a diferença por pouco mais de um mês. Por isso:

- o platô de seis meses em ~1730 kcal da Fig. 11b é **impossível** num mercado fechado;
- a Fig. 16, em que as duas políticas mantêm todos no mínimo por dois anos, também é impossível sem comida vinda de fora.

A conclusão é que o modelo de 2014 provavelmente tinha alguma entrada de comida (ou um amortecedor de preço e de estoque, como na v2), que o texto não descreve.

### 2.5 Dependência de parâmetros que não estão no artigo

- **$\Delta$** (passo da oferta). Com $\Delta$ = 0,02 a população rural mínima depois do choque é 50,6%; com $\Delta$ = 0,064, é 41,7%. Há também variação no preço pré-choque. Na leitura em que $q$ é um teto acumulado, e não a venda de ontem, $\Delta$ = 0,064 gerava ciclos de período 2 no mercado do bem G, que é pequeno, e desestabilizava toda a migração.
- **$\nu$** (fração que reavalia a migração). O pico de migração vai de 1% ($\nu$ = 0,02) a 4,4% ($\nu$ = 0,1) e a 98% ($\nu$ = 1, a leitura literal).
- **Teto de $\beta$** (0,95). Ele só é atingido na política de dinheiro, em que o lucro nominal explode.

### 2.6 Outras limitações da réplica

- **Mercado do bem G muito fino.** A demanda por G é só 5% da renda e a oferta potencial é grande, então poucos vendedores abastecem cada mercado. O preço de G oscila em período 2 e, com o peso $\phi_G=0{,}5$ na eq. 20, a renda real usada na migração oscila junto (a faixa larga na Fig. 17a).
- **Manada na chegada.** Todos os que chegam a uma localidade no mesmo dia vão para o mesmo patrão, o de maior salário no dia. É o que o texto diz, mas isso concentra trabalhadores e gera dispersão salarial.
- **Renda de localidade vazia.** A eq. 20 é calculada com a folha potencial $\sum\lambda(x-\bar\upsilon)/\max(N_k,1)$. Ela é igual à renda média quando todos os donos têm trabalhadores e continua finita numa localidade vazia.
- **Saldo dos donos.** O saldo de moeda dos donos pode ficar negativo (crédito implícito), porque o salário é pago antes de qualquer restrição de caixa.
- **Burn-in sem migração no 1º ano.** Os preços e estoques iniciais são arbitrários, e a migração ligada desde o início causava um êxodo espúrio. A v2 faz algo parecido (espera 50 ticks).
- **Preço sem oferta.** A regra *ad hoc* de +5% no preço quando há demanda e nenhuma oferta só é acionada em transientes.
- **Divergência.** A rodada é interrompida quando os preços passam de $10^{200}$ (isso só acontece na política de dinheiro).
- **Resíduo numérico.** Ofertas residuais de ponto flutuante (~$10^{-16}$) são zeradas; sem isso, $P=D/S$ chegava a $10^{14}$ por erro de arredondamento.

---

## 3. Achados

Os números vêm da execução completa do notebook: 10 sementes, números aleatórios comuns entre os cenários, choque de 70% no dia 0 depois de 6 anos de burn-in, ~2,5 min de execução com `nbconvert`.

### 3.1 Estado estacionário (Tabela 4)

Último ano do burn-in; média e erro-padrão entre as 10 sementes.

| Variável | Réplica | Artigo (modelo) | Empírico | Observação |
|---|---|---|---|---|
| Trabalhadores na população (%) | 94,34 (0) | 94,84 | 95 | o 94,84 do artigo não fecha com 1000/1060 |
| População rural (%) | 75,54 (0,05) | 74,81 | 75 | emergente, bate |
| Produção feita pelos trabalhadores (%) | 80,00 (0) | 79,03 | 80 | $(\bar x-\bar\upsilon)/\bar x$ por construção |
| Preço médio da comida (USD/kg) | 0,229 (0,000) | 0,231 | 0,23 | emergente, bate |
| Renda diária média (USD) | 0,384 (0) | 0,254 | 0,22 | forçada pela Tabela 3 (ver 2.3) |
| Renda poupada (%) | 5,00 (0) | 5,5 | 5 | $1-\bar\alpha_F-\bar\alpha_G$ |
| Comida consumida (kg/dia) | 1,52 (0,000) | 1,51 | 1,38 | calibrada |
| Consumo (kcal/dia) | 2629 (0,4) | 2611 | 2423 | calibrada (alvo 2611; o desvio vem da migração ligada) |

Também no estado estacionário: migração de ~0,05% dos trabalhadores por dia, coeficiente de variação do preço de ~1% e nenhuma fome. A autoverificação (`assert`) confirma isso e também a identidade estoque-fluxo da moeda a cada passo, nos três cenários.

### 3.2 Cenário base: choque de 70%

Média das 10 sementes; "dia" conta a partir do choque.

| Indicador | Réplica | Artigo | Leitura |
|---|---|---|---|
| Queda da renda nominal | 52,5% | ~60% (Fig. 11a) | próxima |
| Pico do preço da comida | ~357 × o pré-choque, no dia 7 | +55%, platô em ~6 meses (Fig. 11c) | **diverge**: queima de poupança num mercado fechado |
| Preço mediano no ano 1 | 2,8 × o pré-choque | ~1,6 × | diverge |
| Poupança média < 1 USD | a partir do dia 12 | ~1 ano (Fig. 11h) | **diverge** |
| Fome > 50% | a partir do dia 5 | ~0,8 ano (Fig. 11f) | **diverge** |
| Pico da fome | 100%, dia 126 | ~85%, ~1,2–1,3 ano | diverge em prazo e nível |
| Consumo mínimo | 632 kcal | ~950 kcal, ~1,1 ano (Fig. 11b) | mais fundo e mais cedo |
| População rural mínima | 44,9%, dia 238 | ~45%, ~1,2 ano (Fig. 11d) | **bate** no nível |
| Pico de migração | 4,4%/dia, logo após o choque | >4%/dia, ~4 meses (Fig. 13) | bate no nível (calibrado via $\nu$), diverge no prazo |
| Migração durante o choque | ~2%/dia de vai-e-vem | cai para ~0,3% depois do pico | diverge |
| Fome < 10% de novo | dia 652 (~1,8 ano) | ainda ~5–20% no ano 3 | recuperação mais completa |
| Fim do 3º ano | rural 74,2%, 2632 kcal, 0,229 USD/kg | rural ~72%, ~2450 kcal, ~0,24 USD/kg | volta ao estado estacionário |

**Achado principal.** Num mercado fechado, a combinação da meta de estoque (eq. 5) com o preço $D/S$ (eq. 18) transforma o choque de oferta numa disputa em que todos gastam a poupança ao mesmo tempo. O preço salta duas ordens de grandeza na primeira semana e a poupança acumulada em seis anos vai para os donos em menos de duas semanas. A "estratégia de suavização via poupança" que o artigo descreve só funciona se houver comida entrando de fora ou um amortecedor de preço.

**Distribuição (Fig. 12).** Os quintis de poupança não se separam depois do choque: como a poupança acaba em dias, não há diferença de capacidade de suavização entre eles. No artigo, o quintil mais rico escapa da fome. A diferença pré-choque entre quintis (0,36 a 0,41 USD) vem da dispersão salarial criada pela manada na chegada dos migrantes.

**Redes (Figs. 14 e 15).** O padrão qualitativo se reproduz. Antes do choque, 28 migrações em 60 dias, quase todas entre cada vila e a cidade mais próxima, e só as vilas próximas das cidades as abastecem (61 de 264 unidades/dia saem da vila de origem; vill1 abastece só a si mesma). Um ano depois, mais de 1100 migrações em 60 dias e uma rede de oferta densa, em que 57 das 65 unidades vendidas por dia saem da vila de origem e vão também para vilas distantes.

**Testes de leituras alternativas (registrados no notebook):**
- usar a eq. 13 como corte (vender zero quando falha) faz os mercados ligarem e desligarem dia sim, dia não, e as cidades ficam sem comida;
- tratar $q_{hk}$ como teto acumulado faz $q$ saturar em todos os mercados durante o choque, e depois da recuperação a alocação entra num ciclo de "teia de aranha" permanente (até 66% com fome com produção normal);
- com a leitura literal $\nu=1$, a economia não se recupera (99,7% com fome no fim do 3º ano e população rural de 49%).

### 3.3 Políticas (Figs. 16–19)

Médias dos dois primeiros anos depois do choque.

| Indicador | Sem intervenção | Dinheiro | Comida | Artigo |
|---|---|---|---|---|
| Fome média (%) | 76,4 | 98,8 | 65,7 | ambas eliminam a fome |
| Consumo médio (kcal) | 1185 | 473 | 1485 | ambas mantêm ~1730 |
| Preço mediano no ano 1 (× pré) | 2,8 | ~$10^{118}$ (diverge) | 3,2 | a comida **baixa** o preço |
| $\beta$ médio dos donos de vila (ano 1) | 0,36 | 0,56 | 0,38 | a comida reduz o entesouramento |
| Gini da renda | 0,11 | 0,39 | 0,11 | o dinheiro eleva o Gini |

- **Transferência de comida.** É a única que melhora o consumo (+300 kcal/dia em média) e reduz a fome (−11 pontos), porque redistribui o estoque retido pelos donos. Mas não baixa o preço: os donos vendidos voltam a reter, e o $\beta$ médio fica igual. Isso contraria a Fig. 17b e o argumento de que a política "reduz o entesouramento".
- **Transferência em dinheiro.** Indexada ao preço do dia, num mercado em que falta comida física, ela produz hiperinflação nominal: o preço cresce geometricamente e as 10 rodadas são interrompidas por divergência por volta de 1,1 ano. O efeito real é **pior** que não fazer nada. O lucro nominal dos donos explode e, pela eq. 11, eleva o entesouramento ($\beta$ de 0,36 para 0,56), de modo que sobra menos comida para os trabalhadores. A renda real e o Gini da renda sobem (0,39), como no artigo, mas o consumo cai.
- **Gini do consumo.** Ele sobe com o dinheiro (pico de ~0,38) e cai com a comida (~0,05), contra os ~0,08 do cenário base. O artigo reporta queda nas duas políticas.

### 3.4 Sensibilidade ao tamanho do choque (Fig. 20)

Valores um ano depois do choque; mediana de 10 sementes.

| Choque | Renda real | Preço (USD/kg) | Rural (%) | Consumo (kcal) | Fome (%) |
|---|---|---|---|---|---|
| 50% | 0,161 | 0,29 | 61,0 | 1326 | 94,8 |
| 60% | 0,114 | 0,35 | 53,1 | 1013 | 100 |
| 70% | 0,080 | 0,58 | 46,6 | 634 | 100 |
| 75% | 0,062 | 0,77 | 47,2 | 472 | 100 |

O artigo, para choques de 50% a 75%, reporta renda real em queda, preço de 0,27 a 0,39 USD/kg, população rural de ~62% a ~38%, consumo de ~1700 a ~1050 kcal e fome de ~5% a ~60%. A réplica reproduz a **direção** de todas as variáveis e o nível da população rural e do preço nos choques menores. A diferença no nível da fome é a mesma do cenário base: déficit físico num mercado fechado. Com choque de 50%, a produção vendável (~144 unidades/dia) ainda fica abaixo do mínimo (~171).

### 3.5 Sensibilidade aos parâmetros fora do artigo (semente 0)

| $\Delta$ | $\nu$ | Migração pré-choque (%/dia) | Pico pós-choque (%/dia) | Rural mínimo (%) | Fome no fim (%) |
|---|---|---|---|---|---|
| 0,064 | 0,10 | 0,05 | 4,4 | 41,7 | 0 |
| 0,020 | 0,10 | 0,01 | 4,7 | 50,6 | 0 |
| 0,064 | 0,02 | 0,01 | 1,0 | 44,3 | 0 |
| 0,064 | 0,05 | 0,02 | 2,4 | 44,0 | 0 |
| 0,064 | 1,00 | 69 | 98 | 25,7 | 99,7 |

O nível do deslocamento depende de $\Delta$ (de 42% a 51% de população rural mínima). A velocidade da migração depende de $\nu$. A leitura literal ($\nu=1$) é instável.
