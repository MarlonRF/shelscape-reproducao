# Análise do artigo de 2014 pelo protocolo ODD

O artigo de Naqvi e Rehm (2014) não pode ser reproduzido apenas com o que está escrito nele. O principal problema é a ausência do código: os autores informam que o SHELscape foi programado em NetLogo, mas não disponibilizam o programa nem indicam onde obtê-lo (seção 4, p. 291). Sendo assim, quem pretende reproduzir os resultados depende da descrição escrita e precisa preencher cada lacuna com uma hipótese própria. O único código encontrado é o de um modelo posterior do primeiro autor (Naqvi, 2017, apêndice D).

Este documento examina a descrição do modelo segundo o protocolo ODD (do inglês *Overview, Design concepts and Details*, isto é, visão geral, conceitos de projeto e detalhes), proposto por Grimm et al. (2020), e reúne os problemas encontrados em três grupos: inconsistências numéricas, regras que admitem mais de uma leitura e aspectos que o modelo não representa. Esses problemas foram identificados antes de qualquer simulação e explicam por que cada tentativa precisou fazer escolhas próprias.

## Avaliação pelos sete elementos do ODD

Os sete elementos do protocolo permitem distinguir o que os autores especificam daquilo que precisa ser decidido por quem implementa o modelo. A tabela a seguir apresenta a avaliação do artigo. Um elemento é considerado parcial quando reúne tanto regras descritas quanto escolhas em aberto.

| Elemento | Avaliação | Informações disponíveis e lacunas |
|---|---|---|
| Propósito e padrões | Parcial | O objetivo é explícito. As médias anteriores à enchente servem de referência, mas faltam séries observadas para a recuperação |
| Entidades, estados e escalas | Parcial | A rede, os agentes e o passo diário são informados. Falta a unidade da produção usada na simulação |
| Processos e ordem | Parcial | Os preços são atualizados no início do dia e os salários pagos após as vendas. A ordem das compras em relação ao pagamento fica em aberto |
| Conceitos de projeto | Atende | Há adaptação aos preços, interação por meio dos mercados e sorteio de destinos |
| Inicialização | Parcial | As populações totais são conhecidas. Faltam os saldos iniciais, as despensas e a duração do período de estabilização |
| Dados de entrada | Atende | O choque de 70% e o início da recuperação são informados |
| Submodelos | Parcial | Os seis processos são descritos. A conversão de estoques em compras e a divisão de uma oferta insuficiente exigem hipóteses adicionais |

Observa-se que dois dos sete elementos são atendidos e cinco estão descritos apenas em parte. As lacunas que mais pesaram na reprodução estão na inicialização, na ordem das compras em relação ao pagamento e na divisão de uma oferta insuficiente.

## Inconsistências numéricas

O primeiro grupo de problemas está nos números. Ao refazer as contas com os valores publicados, foram identificadas as inconsistências reunidas na tabela a seguir.

| # | O artigo informa | A conta resulta em | Consequência |
|---|---|---|---|
| 1 | Cada propriedade rural produz até 8 kg de alimento por dia (Tabela 3) | Mesmo que os 60 proprietários produzissem alimento, o teto seria de 480 kg por dia. O consumo mínimo dos 1.000 trabalhadores exige 1.000 kg, e o consumo médio, 1.510 kg (Tabela 4) | Faltam de 520 a 1.030 kg por dia. Com 8 kg, a economia colapsa antes da enchente, e foi preciso adotar outro valor |
| 2 | Os trabalhadores são 94,84% da população (Tabela 4) | Com 1.000 trabalhadores e 60 proprietários, a proporção é de 94,34% | Indica que os números publicados passaram por conversões não descritas |
| 3 | Renda de US$ 0,254 por dia e preço de US$ 0,231 por kg (Tabela 4) | Gastando 90% da renda, compra-se 0,99 kg por dia, mas a mesma tabela informa 1,51 kg | Não há uma conversão única para dólares que feche a tabela |
| 4 | Poupa-se 5,5% da renda (Tabela 4) | A Figura 11g indica cerca de 7,5% antes da enchente | Não se sabe qual taxa vale antes do choque |
| 5 | Poupança de cerca de US$ 41 por trabalhador às vésperas da enchente (Figura 11h) | O saldo equivale a 161 dias de renda. Poupando 5,5% da renda, seriam necessários 8,2 anos; com 7,5%, cerca de seis | O saldo inicial e a duração da estabilização não são informados |
| 6 | Distâncias entre as localidades (Tabela 7) | Duas células não coincidem com a soma das estradas | Erros de digitação, sem efeito relevante |

A diferença entre produção e consumo (item 1) parece decorrer da unidade adotada na simulação, e não de uma falha do modelo. O código de 2017 multiplica a produção por um fator 7, anotado como conversão "para o artigo". Na reprodução, a economia só se sustentou com 58 kg diários por propriedade ([tentativa 3](../tentativas/03_netlogo_2017_calibrado/RELATORIO.md)), e 58 dividido por 7 resulta em 8,3, valor próximo dos 8 kg publicados. Sendo assim, é provável que os 8 kg estejam em outra unidade.

## Regras que admitem mais de uma leitura

O segundo grupo de problemas está nas regras de comportamento. Em vários pontos, as equações do artigo admitem mais de uma leitura, como mostra a tabela a seguir.

| # | Equações | Questão | Consequência |
|---|---|---|---|
| 7 | 1 a 4 | A autoprodução do proprietário permanece em 1,6 kg ou em 20% da colheita durante a crise? | Altera a produção remunerada e a folha salarial |
| 8 | 5 a 10 | A meta de estoque desconta a despensa? Em que momento se calcula o consumo? | Muda a compra desejada e a duração das reservas. Seguida ao pé da letra, a equação 5 faz cada pessoa comprar dez dias de alimento todos os dias |
| 9 | 11 e 12 | Como comparar uma quantidade em kg a uma fração da produção? | Altera a retenção e o preço mínimo de venda |
| 10 | 14 a 18 | Como repartir o estoque quando os pedidos excedem a oferta? As equações 16 e 17 somam quilos com dinheiro | Determina quem recebe alimento e quanto paga |
| 11 | Texto das seções 3 e 4 | Quantos trabalhadores decidem migrar por dia? Qual o tamanho do passo de ajuste da oferta? | Esses valores alteram o resultado e precisaram ser escolhidos |

Cada uma dessas dúvidas obriga quem implementa o modelo a fazer uma escolha, e a escolha altera o resultado. O caso da autoprodução (item 7) é o mais claro. O artigo fixa 1,6 kg para que os 80% restantes da capacidade de 8 kg correspondam à parcela produzida pelos trabalhadores (seção 4, p. 293). Não diz, porém, se após a enchente vale o valor fixo ou a proporção de 20%, quando a colheita cai para 2,4 kg. Se o valor for fixo, restam 0,8 kg para pagar os empregados; se for a proporção, restam 1,92 kg. Na reprodução, essa foi a escolha com maior efeito sobre a fome ([anexo da tentativa 4](../tentativas/04_m1_quatro_regras/busca_das_regras.md)).

Na regra de compra (item 8), a dúvida decorre de uma mudança entre as versões do modelo. A versão de 2012 desconta da reserva desejada o alimento já guardado (Naqvi e Rehm, 2012, equação 2.19), e a de 2014 deixa de fazer esse desconto.

## Aspectos que o modelo não representa

O terceiro grupo reúne as limitações do próprio modelo. A enchente reduz apenas a capacidade de produção agrícola: as despensas, a poupança, as estradas e as empresas urbanas escapam do dano inicial. Nas cidades, a hipótese de pleno emprego permite que os recém-chegados dividam a folha de pagamento com os demais. Além disso, a subalimentação não reduz a capacidade de trabalho nem aumenta a mortalidade. Dessa forma, a proporção de trabalhadores com fome mede a extensão da privação sem captar seus efeitos sobre a produção.

A validação também é limitada. Os autores comparam a simulação com dados do Paquistão anteriores à enchente, e faltam dados observados após o desastre.

Por fim, há um problema que só se revelou nas simulações. Após a enchente, o consumo médio permanece cerca de seis meses próximo do mínimo (Figura 11b). Pelas contas da tentativa 1, porém, a produção restante cobre 63% do mínimo, e os estoques duram pouco mais de um mês. Esse patamar só é possível com a entrada de alimento que o texto não explica.

## Onde cada problema reaparece nas tentativas

- **Ausência do código e regras ambíguas (itens 7 a 11).** A [tentativa 1](../tentativas/01_python_texto_do_artigo/RELATORIO.md) precisou de 16 escolhas declaradas. A [tentativa 2](../tentativas/02_python_novos_parametros/RELATORIO.md) alterou algumas delas, e o calendário da crise não mudou. A alternativa foi adotar as regras do código de 2017 ([tentativa 3](../tentativas/03_netlogo_2017_calibrado/RELATORIO.md)).
- **Os 8 kg (item 1).** A tentativa 1 reinterpretou a unidade, a 2 usou 45 kg e a 3 calibrou 58 kg.
- **A Tabela 4 (itens 2 a 5).** Como não há conversão única para dólares, a comparação iguala renda, preço e poupança ao nível do artigo antes da enchente ([como comparamos](como_comparamos.md)).
- **As faixas de renda da Figura 12.** A legenda traz "50–60" onde deveria estar "40–60", e a média das cinco curvas fica 14% acima da média da Figura 11. Portanto, as faixas não são médias de quintis, e o artigo não informa como foram formadas. As tentativas 3 a 6 usam os percentis de cada dia, como nos gráficos do código de 2017. Uma das regras do M1 depende dessa escolha ([anexo da tentativa 4](../tentativas/04_m1_quatro_regras/busca_das_regras.md)).
- **O alimento sem origem.** É o problema mais importante. As tentativas que conservam o alimento (1 e [5](../tentativas/05_m2_sem_alimento_criado/RELATORIO.md)) não reproduzem o patamar de consumo. As que o reproduzem (3 e [4](../tentativas/04_m1_quatro_regras/RELATORIO.md)) atendem compras com o mercado vazio.

## Referências

- Grimm, V., Railsback, S. F., Vincenot, C. E., Berger, U., Gallagher, C., DeAngelis, D. L., … Ayllón, D. (2020). The ODD protocol for describing agent-based and other simulation models: A second update to improve clarity, replication, and structural realism. *Journal of Artificial Societies and Social Simulation, 23*(2), 7. doi: 10.18564/jasss.4259
- Naqvi, A. (2017). Deep impact: Geo-simulations as a policy toolkit for natural disasters. *World Development, 99*, 395–418. doi: 10.1016/j.worlddev.2017.05.015
- Naqvi, A. A., & Rehm, M. (2012). *SHELscape: A multi-agent policy toolkit* (Working Paper No. 08/2012). The New School for Social Research, Department of Economics.
- Naqvi, A. A., & Rehm, M. (2014). A multi-agent model of a low income economy: Simulating the distributional effects of natural disasters. *Journal of Economic Interaction and Coordination, 9*(2), 275–309. doi: 10.1007/s11403-014-0137-1
