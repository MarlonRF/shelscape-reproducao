<!-- Gerado por `python -m shelscape.comparar`. Não edite este arquivo. -->
# Placar das tentativas

Cada número é o erro médio de uma tentativa em um gráfico do artigo, isto é, a distância média entre as duas curvas, em porcentagem da altura do eixo. O valor 0 corresponderia a uma cópia perfeita do artigo. A primeira coluna é a régua: o erro de uma linha reta no nível anterior à enchente, como se ela não tivesse ocorrido. O cálculo completo está em [como comparamos](docs/como_comparamos.md).

![Erro médio de cada tentativa em cada gráfico do artigo](placar.png)

| Tentativa | Erro médio, % | Relatório |
|---|---:|---:|
| 1 · Python, texto do artigo | 19,1 | [01_python_texto_do_artigo](tentativas/01_python_texto_do_artigo/RELATORIO.md) |
| 2 · Python, novos parâmetros | 15,9 | [02_python_novos_parametros](tentativas/02_python_novos_parametros/RELATORIO.md) |
| 3 · NetLogo de 2017 calibrado | 11,1 | [03_netlogo_2017_calibrado](tentativas/03_netlogo_2017_calibrado/RELATORIO.md) |
| 4 · M1 | 8,8 | [04_m1_quatro_regras](tentativas/04_m1_quatro_regras/RELATORIO.md) |
| 4b · M1 em Python | 9,7 | [04b_m1_em_python](tentativas/04b_m1_em_python/RELATORIO.md) |
| 5 · M2 | 57,6 | [05_m2_sem_alimento_criado](tentativas/05_m2_sem_alimento_criado/RELATORIO.md) |
| 6 · Despensa primeiro | 8,4 | [06_despensa_primeiro](tentativas/06_despensa_primeiro/RELATORIO.md) |

## Erro médio em cada gráfico do artigo

Valores em porcentagem da altura do eixo. O erro médio geral, na última linha, é a média das três linhas de figura acima dela.

| Gráfico do artigo | Sem enchente (régua) | 1 · Python, texto do artigo | 2 · Python, novos parâmetros | 3 · NetLogo de 2017 calibrado | 4 · M1 | 4b · M1 em Python | 5 · M2 | 6 · Despensa primeiro |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Fig. 11a · Renda | 38,7 | 17,4 | 16,6 | 15,4 | 11,7 | 12,1 | 9,5 | 11,7 |
| Fig. 11b · Consumo de alimento | 49,7 | 37,0 | 33,1 | 17,8 | 13,3 | 13,5 | 70,8 | 13,1 |
| Fig. 11c · Preço do alimento | 25,7 | 56,2 | 15,9 | 18,9 | 20,9 | 21,2 | 20,9 | 21,1 |
| Fig. 11d · População rural | 37,5 | 15,5 | 13,6 | 20,2 | 15,6 | 15,7 | 6,4 | 15,4 |
| Fig. 11e · Consumo pago com poupança | 22,2 | — | 14,9 | 11,0 | 5,4 | 5,6 | 18,2 | 5,7 |
| Fig. 11f · Trabalhadores com fome | 27,6 | 39,6 | 38,7 | 14,3 | 9,8 | 13,3 | 52,4 | 8,1 |
| Fig. 11g · Renda poupada | 44,0 | 26,1 | 25,6 | 14,9 | 11,7 | 12,3 | 494,3 | 11,1 |
| Fig. 11h · Poupança acumulada | 52,9 | 19,8 | 17,1 | 6,5 | 4,3 | 4,2 | 526,8 | 3,9 |
| Fig. 12a · Renda por faixa | 21,6 | 14,3 | — | 12,2 | 8,0 | 9,9 | 8,8 | 7,1 |
| Fig. 12b · Consumo por faixa | 21,7 | 19,6 | 17,4 | 10,8 | 7,5 | 9,4 | 23,1 | 6,9 |
| Fig. 13 · Migração | 7,9 | 10,1 | 8,2 | 6,9 | 7,1 | 7,1 | 7,0 | 7,1 |
| Figura 11 (média dos painéis medidos) | 37,3 | 30,2 | 21,9 | 14,9 | 11,6 | 12,2 | 149,9 | 11,2 |
| Figura 12 (média dos painéis medidos) | 21,7 | 17,0 | 17,4 | 11,5 | 7,7 | 9,6 | 16,0 | 7,0 |
| Figura 13 (1 painel) | 7,9 | 10,1 | 8,2 | 6,9 | 7,1 | 7,1 | 7,0 | 7,1 |
| **Erro médio geral (média das três figuras)** | 22,3 | 19,1 | 15,9 | 11,1 | 8,8 | 9,7 | 57,6 | 8,4 |

## Antes da enchente e marcos da crise

| Indicador | Artigo de 2014 | 1 · Python, texto do artigo | 2 · Python, novos parâmetros | 3 · NetLogo de 2017 calibrado | 4 · M1 | 4b · M1 em Python | 5 · M2 | 6 · Despensa primeiro |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Consumo antes, kcal por dia | 2.603 | 2.629 | 2.541 | 2.783 | 2.782 | 2.781 | 1.558 | 2.781 |
| Pessoas com fome antes, % | 4,1 | 0,0 | 0,0 | 1,7 | 2,2 | 0,3 | 48,3 | 0,3 |
| População rural antes, % | 75,1 | 75,5 | 72,9 | 75,4 | 75,0 | 74,9 | 75,4 | 75,0 |
| Poupança antes, em dias de renda | 166,5 | 106,8 | 36,0 | 159,6 | 159,6 | 160,9 | 975,7 | 161,5 |
| Renda poupada antes, % | 7,4 | 5,0 | 5,0 | 7,4 | 7,4 | 7,5 | 44,8 | 7,5 |
| Dias até o consumo médio ficar abaixo de 1.730 kcal | 139 | 5 | 5 | 52 | 89 | 95 | 0 | 98 |
| Dias até a poupança cair a um décimo | 383 | 10 | — | 324 | 397 | 377 | — | 389 |
| Consumo mínimo, kcal por dia | 919 | 602 | 828 | 749 | 1.061 | 1.063 | 413 | 1.056 |
| Dia do consumo mínimo | 420 | 135 | 93 | 380 | 387 | 385 | 292 | 382 |
| Pico de pessoas com fome, % | 86,1 | 100,0 | 100,0 | 93,9 | 82,6 | 85,3 | 100,0 | 81,0 |
| Dia do pico de fome | 480 | 19 | 10 | 486 | 513 | 499 | 79 | 498 |
| Fome média em 3,08 anos, % | 32,0 | 49,6 | 49,8 | 44,7 | 36,9 | 42,4 | 82,4 | 32,8 |
| Queda máxima da renda, % | 58,8 | 52,5 | 52,5 | 65,8 | 52,8 | 52,8 | 52,8 | 52,8 |
| Alta máxima do preço, % | 60,1 | 49.400,7 | 108,1 | 96,8 | 101,4 | 102,5 | 148,9 | 104,4 |
| População rural mínima, % | 43,9 | 41,8 | 48,5 | 37,0 | 54,5 | 53,4 | 47,3 | 54,1 |
| Pico de migração, % | 4,0 | 4,5 | 0,8 | 5,6 | 3,1 | 3,1 | 4,2 | 2,9 |
| Migração média em 3,08 anos, % | 0,9 | 1,3 | 0,1 | 0,5 | 0,3 | 0,3 | 0,4 | 0,3 |
