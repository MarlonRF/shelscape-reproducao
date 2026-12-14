# Anexo da tentativa 4 — a busca das regras de M1

Este anexo registra como as quatro regras de M1 foram escolhidas e quão firme é a escolha. Os números vêm do material de trabalho original (sementes 0 a 9 para escolher, 100 a 109 para conferir) e **não são refeitos pelos comandos deste repositório**.

Aqui a medida é o "escore": a mesma distância ao artigo usada no erro médio, dividida por 100 e calculada por uma regra um pouco diferente, que também iguala o consumo ao nível do artigo antes da enchente. Por isso M1 aparece com 0,091 neste anexo e com erro médio de 8,8% no placar.

## A busca

Com a economia calibrada, o projeto aplicou a enchente no dia 2.160 e simulou mais quatro anos. Cada variante muda uma regra do código de 2017. O escore abaixo foi recalculado com a mesma definição para todas as variantes, a dos percentis. A triagem original usou outra definição da Figura 12, discutida mais abaixo.

![Escore das 22 variantes da triagem e das dez combinações e controles](anexo/triagem.png)

| Mudança em relação ao código de 2017 | Escore | Erro antes da enchente | Pico de fome, % | Dias com consumo médio abaixo de 1.730 kcal | Pico de migração, % |
|---|---:|---:|---:|---:|---:|
| Autoprodução cai na proporção do choque | 0,097 ± 0,004 | 0,029 | 83,1 | 580 | 4,67 |
| Salário calculado sobre a receita | 0,106 ± 0,003 | 0,082 | 37,3 | 353 | 1,73 |
| Produtor libera 100% do estoque | 0,111 ± 0,002 | 0,028 | 94,7 | 653 | 5,37 |
| Rede na escala 144 | 0,112 ± 0,007 | 0,029 | 94,5 | 663 | 8,20 |
| Piso de demanda por reposição do estoque | 0,112 ± 0,005 | 0,029 | 93,2 | 666 | 5,23 |
| 16 partidas por dia, escala 144 | 0,113 ± 0,002 | 0,030 | 93,5 | 642 | 12,90 |
| Uma atualização de preço por dia | 0,113 ± 0,003 | 0,029 | 93,3 | 660 | 5,37 |
| 16 partidas por dia | 0,116 ± 0,004 | 0,030 | 94,9 | 648 | 8,80 |
| 20% de população urbana inicial | 0,117 ± 0,004 | 0,032 | 94,2 | 659 | 5,63 |
| Recuperação em 360 dias | 0,121 ± 0,005 | 0,029 | 90,7 | 476 | 5,17 |
| Probabilidades de migração normalizadas | 0,122 ± 0,012 | 0,029 | 94,9 | 658 | 4,10 |
| Débito da compra corrigido | 0,123 ± 0,022 | 0,031 | 93,7 | 627 | 4,77 |
| Divisor do consumo acrescido de 1 | 0,124 ± 0,017 | 0,029 | 94,6 | 650 | 5,17 |
| **Código de 2017, sem mudança** | **0,124 ± 0,017** | 0,029 | 94,6 | 658 | 5,17 |
| Exportação ao custo unitário | 0,131 ± 0,010 | 0,029 | 93,7 | 655 | 5,83 |
| Venda limitada ao estoque do produtor | 0,140 ± 0,003 | 0,028 | 99,3 | 714 | 5,43 |
| Saque da poupança com teto | 0,143 ± 0,008 | 0,030 | 99,9 | 658 | 5,03 |
| Demanda sem o autoconsumo | 0,143 ± 0,003 | 0,031 | 96,4 | 701 | 5,67 |
| Preço sem suavização | 0,174 ± 0,001 | 0,343 | 99,0 | 677 | 3,73 |
| Piso de demanda de 10 dias | 0,179 ± 0,015 | 0,301 | 100,0 | 681 | 5,70 |
| Venda com prioridade para a margem | 0,382 ± 0,013 | 0,527 | 100,0 | 1.440 | 6,07 |
| Compra racionada pela oferta | 0,587 ± 0,004 | 1,339 | 100,0 | 1.440 | 5,23 |

*Três sementes por variante. O alvo do artigo para o pico de fome é 86% e para o pico de migração, 4%.*

- **Uma mudança se destaca.** No código de 2017, os proprietários rurais mantêm a produção própria mesmo com a capacidade reduzida em 70%. Quando essa produção cai na mesma proporção, o escore passa de 0,124 para 0,097 e o pico de fome passa de 95% para 83%, perto dos 86% do artigo.
- **O salário sobre a receita engana.** O escore melhora, mas a economia anterior à enchente se afasta do alvo e o pico de fome fica em 37%. A variante foi descartada.
- **A maioria das mudanças não faz diferença.** Onze variantes ficam a menos de um erro-padrão do código sem mudança. Com três sementes, o erro-padrão da referência é 0,017.
- **Respeitar os estoques piora tudo.** Limitar as vendas ao estoque ou racionar as compras leva a fome a 100%. Essa é a origem do modelo M2, que é a [tentativa 5](../05_m2_sem_alimento_criado/RELATORIO.md).

As combinações juntaram a autoprodução proporcional a outros ajustes. Seis variantes seguiram para dez sementes novas, que não tinham sido usadas na escolha.

| Variante | Escore nas sementes 0 a 9 | Escore nas sementes 100 a 109 | Fig. 11 | Fig. 12 | Fig. 13 | Erro eliminado |
|---|---:|---:|---:|---:|---:|---:|
| **M1** · autoprodução proporcional, 720 dias, normalização da migração, débito corrigido | 0,0906 | 0,0906 ± 0,0030 | 0,124 | 0,077 | 0,071 | **62%** |
| Só autoprodução proporcional | 0,0934 | 0,0952 ± 0,0027 | 0,129 | 0,080 | 0,076 | 60% |
| M1 com recuperação em 360 dias | 0,1055 | 0,1046 ± 0,0026 | 0,133 | 0,114 | 0,067 | 56% |
| 360 dias, sem normalização | 0,1049 | 0,1099 ± 0,0048 | 0,133 | 0,131 | 0,065 | 54% |
| Autoprodução fixa, 360 dias | 0,1166 | 0,1153 ± 0,0040 | 0,167 | 0,133 | 0,046 | 52% |
| Código de 2017, sem mudança | 0,1199 | 0,1190 ± 0,0041 | 0,172 | 0,116 | 0,069 | 50% |

**O resultado se repete com sementes novas.** A ordem das variantes é quase a mesma e os escores mudam pouco. A última coluna compara cada variante com uma curva em que a enchente não acontece e cada série permanece no nível anterior. Essa curva tem escore 0,238. O código de 2017 já elimina metade desse erro. Toda a busca de mecanismos acrescenta 12 pontos.

## Quão firme é a escolha

### A escolha entre 720 e 360 dias depende de como se mede a Figura 12

A Figura 12 do artigo mostra renda e consumo por quintil, sem dizer como os grupos foram formados. O projeto testou três definições: os percentis 20 a 100 dos ocupados, as médias de cinco grupos ordenados pela renda de cada dia e as médias de cinco grupos fixados na véspera da enchente.

![Erro eliminado por painel em M1 e no código de 2017, e escore das seis variantes nas três definições da Figura 12](anexo/confirmacao.png)

| Diferença de escore em relação a M1 | Percentis | Quintis do dia | Quintis da véspera |
|---|---:|---:|---:|
| Só autoprodução proporcional | +0,0046 ± 0,0040 · 8 de 10 | +0,0045 ± 0,0004 · 10 de 10 | +0,0034 ± 0,0004 · 10 de 10 |
| M1 com 360 dias | +0,0141 ± 0,0019 · 10 de 10 | **−0,0043 ± 0,0006 · 0 de 10** | +0,0037 ± 0,0008 · 9 de 10 |
| Autoprodução fixa, 360 dias | +0,0247 ± 0,0046 · 10 de 10 | +0,0048 ± 0,0006 · 10 de 10 | +0,0156 ± 0,0005 · 10 de 10 |
| Código de 2017, sem mudança | +0,0285 ± 0,0058 · 9 de 10 | +0,0284 ± 0,0007 · 10 de 10 | +0,0277 ± 0,0006 · 10 de 10 |

*Diferença média entre pares de mesma semente, erro-padrão e número de sementes em que M1 tem o menor erro. Valores positivos favorecem M1.*

- **A autoprodução proporcional é firme.** A vantagem sobre o código de 2017 é a mesma nas três definições e aparece em quase todas as sementes.
- **O prazo de recuperação não está identificado.** Duas definições preferem 720 dias e uma prefere 360, sempre em nove ou dez das dez sementes. A severidade publicada também fica entre as duas: a fome média em três anos é 32,0% no artigo, 36,9% com 720 dias e 22,5% com 360.
- **Os outros dois ajustes de M1 ajudam pouco.** A normalização da migração e a correção do débito melhoram o escore em cerca de 0,004, ou 5%. A diferença é consistente, mas pequena.
- **Os percentis são ruidosos.** O erro-padrão do escore é 0,003 com percentis e 0,0004 com médias de quintis. O valor máximo da distribuição muda muito de uma semente para outra.

### O que cada painel sustenta

| Painel do artigo | Erro eliminado por M1 | Erro eliminado pelo código de 2017 |
|---|---:|---:|
| 11h · Poupança acumulada | 92% | 88% |
| 11e · Consumo pago com poupança | 76% | 50% |
| 11g · Renda poupada | 74% | 66% |
| 12b · Consumo por quintil | 71% | 57% |
| 11a · Renda | 70% | 61% |
| 12a · Renda por quintil | 69% | 52% |
| 11b · Consumo de alimento | 69% | 56% |
| 11f · Trabalhadores com fome | 67% | 52% |
| 11d · População rural | 41% | 2% |
| 11c · Preço do alimento | 19% | 27% |
| 13 · Migração | 19% | 21% |

No preço e na migração, M1 fica perto de uma previsão de que nada acontece e não melhora o código de 2017.

### Outras ressalvas

- **A data da enchente nunca foi variada.** Os 47 experimentos com choque usam o dia 2.160 e a redução de 70%. A reserva de 160 dias de renda, que paga 36% do trigo do primeiro ano, é produto dessa data. Com um aquecimento mais curto, a crise seria mais funda.
- **O registro de localização perde trabalhadores.** No fim da simulação, 217 dos 1.000 trabalhadores de M1 não constam nem em vilas nem em cidades. A população rural registrada é 59%, contra 71% pelo saldo de partidas e chegadas. Os relatórios deste repositório usam o saldo. As séries separadas por vila e cidade continuam afetadas.
- **O indicador de fome é sensível a 1 kcal.** No primeiro ano, a fome média é 14,7% em NetLogo e 26,7% em Python, com consumo médio quase igual. Muitos trabalhadores ficam a menos de 1 kcal do corte.
