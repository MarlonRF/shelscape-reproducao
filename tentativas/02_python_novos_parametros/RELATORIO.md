<!-- Gerado por `python -m shelscape.comparar` a partir de descricao.md e series.npz. Não edite este arquivo. -->
# Tentativa 2 — Python com outros parâmetros iniciais

## 1. O que é

Um segundo programa em Python, no notebook [modelo_naqvi_rehm_2014.ipynb](modelo_naqvi_rehm_2014.ipynb). As ideias são as mesmas da tentativa 1 (equações do artigo, mercado que só vende o que existe). Mudam as escolhas de partida.

## 2. O que muda em relação à tentativa de origem

| Escolha | Tentativa 1 | Tentativa 2 | Por quê |
|---|---|---|---|
| Produção máxima por proprietário | 8 kg, com a unidade reinterpretada | 45 kg | Para a produção alimentar a população sem mexer na unidade |
| Uso da poupança | Sem limite | No máximo 1/360 do saldo por dia | Para a poupança não acabar em dez dias |
| Pessoas que reavaliam onde morar, por dia | 10% | 5% | Para frear a migração |
| Período antes da enchente | 6 anos | 2 anos | Escolha de partida |

## 3. O que esperávamos

Que o fracasso da tentativa 1 fosse questão de calibragem: com mais produção e a poupança gasta aos poucos, a crise chegaria devagar, como no artigo.

## 4. Resultado

**Erro médio: 15,9% da altura dos gráficos.** Zero seria igual ao artigo; 22,3% é o erro de quem finge que a enchente não aconteceu. A tentativa de origem (1 · Python, texto do artigo) teve 19,1%.

Nos gráficos, a linha laranja é o artigo e a azul é a média das rodadas desta tentativa. A faixa azul clara vai da menor à maior rodada.

### Figura 11 do artigo: médias de todos os trabalhadores

![Figura 11 do artigo: médias de todos os trabalhadores](figuras/fig11.png)

### Figura 12 do artigo: renda e consumo em cinco faixas de renda

![Figura 12 do artigo: renda e consumo em cinco faixas de renda](figuras/fig12.png)

### Figura 13 do artigo: pessoas migrando, por direção

![Figura 13 do artigo: pessoas migrando, por direção](figuras/fig13.png)

### Erro médio em cada gráfico do artigo

A primeira coluna de números é o erro desta tentativa na unidade do próprio gráfico. As outras estão em % da altura do eixo, para que gráficos diferentes possam ser comparados. Quanto menor, mais perto do artigo.

O erro médio geral é a última linha: a média das três linhas de figura acima dela. A regra, com um exemplo de conta, está em [como comparamos](../../docs/como_comparamos.md).

| Gráfico do artigo | Esta tentativa, na unidade do gráfico | Sem enchente (régua) | Origem: 1 · Python, texto do artigo | Esta tentativa |
|---|---:|---:|---:|---:|
| Fig. 11a · Renda | 0,033 dólar por dia | 38,7 | 17,4 | 16,6 |
| Fig. 11b · Consumo de alimento | 497 kcal por dia | 49,7 | 37,0 | 33,1 |
| Fig. 11c · Preço do alimento | 0,032 dólar por kg | 25,7 | 56,2 | 15,9 |
| Fig. 11d · População rural | 5,4 pontos | 37,5 | 15,5 | 13,6 |
| Fig. 11e · Consumo pago com poupança | 8,9 pontos | 22,2 | — | 14,9 |
| Fig. 11f · Trabalhadores com fome | 38,7 pontos | 27,6 | 39,6 | 38,7 |
| Fig. 11g · Renda poupada | 2,05 pontos | 44,0 | 26,1 | 25,6 |
| Fig. 11h · Poupança acumulada | 8,6 dólares | 52,9 | 19,8 | 17,1 |
| Fig. 12a · Renda por faixa | — | 21,6 | 14,3 | — |
| Fig. 12b · Consumo por faixa | 695 kcal por dia | 21,7 | 19,6 | 17,4 |
| Fig. 13 · Migração | 0,33 pontos | 7,9 | 10,1 | 8,2 |
| Figura 11 (média dos painéis medidos) | — | 37,3 | 30,2 | 21,9 |
| Figura 12 (média dos painéis medidos) | — | 21,7 | 17,0 | 17,4 |
| Figura 13 (1 painel) | — | 7,9 | 10,1 | 8,2 |
| **Erro médio geral (média das três figuras)** | — | 22,3 | 19,1 | 15,9 |

## 5. Marcos da crise

| Indicador | Artigo de 2014 | Origem: 1 · Python, texto do artigo | Esta tentativa |
|---|---:|---:|---:|
| Consumo antes, kcal por dia | 2.603 | 2.629 | 2.541 |
| Pessoas com fome antes, % | 4,1 | 0,0 | 0,0 |
| População rural antes, % | 75,1 | 75,5 | 72,9 |
| Poupança antes, em dias de renda | 166,5 | 106,8 | 36,0 |
| Renda poupada antes, % | 7,4 | 5,0 | 5,0 |
| Dias até o consumo médio ficar abaixo de 1.730 kcal | 139 | 5 | 5 |
| Dias até a poupança cair a um décimo | 383 | 10 | — |
| Consumo mínimo, kcal por dia | 919 | 602 | 828 |
| Dia do consumo mínimo | 420 | 135 | 93 |
| Pico de pessoas com fome, % | 86,1 | 100,0 | 100,0 |
| Dia do pico de fome | 480 | 19 | 10 |
| Fome média em 3,08 anos, % | 32,0 | 49,6 | 49,8 |
| Queda máxima da renda, % | 58,8 | 52,5 | 52,5 |
| Alta máxima do preço, % | 60,1 | 49.400,7 | 108,1 |
| População rural mínima, % | 43,9 | 41,8 | 48,5 |
| Pico de migração, % | 4,0 | 4,5 | 0,8 |
| Migração média em 3,08 anos, % | 0,9 | 1,3 | 0,1 |


## 6. O que melhorou e o que continuou errado

**Ajuda, mas não resolve.**

- **O preço melhora muito.** A alta máxima cai para 108%, contra 60% no artigo.
- **O fundo do consumo se aproxima.** O mínimo é de 828 kcal, perto das 919 do artigo.
- **A fome continua imediata.** O consumo cruza o mínimo no dia 5 e a fome chega a 100% no dia 10.
- **A poupança quase não é usada.** Com o limite de saque, o saldo só cai a 31% do inicial. No artigo, ele praticamente zera.

**O que aprendemos.** Trocar parâmetros corrige tamanhos, não o calendário. O problema é de regra. Uma comparação posterior com o código dos autores mostrou quatro regras diferentes:

| Regra | Nas tentativas 1 e 2 | No código dos autores |
|---|---|---|
| Quando falta alimento | Cada comprador leva só uma parte do que pediu | A compra é sempre atendida. A falta age apenas pelo preço |
| Poupança | Limitada, ou gasta de uma vez | Usada sem limite para pagar o mínimo de 1 kg por dia |
| Mercado | Vende o que chega no dia | Guarda estoque e libera 80% por dia |
| Preço | Salta com a relação entre procura e oferta | Ajusta-se aos poucos, um quarto da diferença por vez |

As quatro diferenças foram conferidas no código. Que sejam elas a causa do calendário errado é hipótese, testada na tentativa 3.

**Próxima pergunta.** O código dos autores refaz o artigo? É a [tentativa 3](../03_netlogo_2017_calibrado/RELATORIO.md).

## 7. Como reproduzir

```
python tentativas/02_python_novos_parametros/rodar.py
python -m shelscape.comparar tentativas/02_python_novos_parametros
```

`rodar.py` executa as funções do notebook sem alterá-lo: dez rodadas (sementes 0 a 9). Esta tentativa não registrou a renda por faixa nem o preço por local; esses painéis aparecem como "não medido". As faixas de consumo da Figura 12 são grupos fixos, formados pela renda na véspera da enchente. A Figura 13 mostra quem se mudou no dia, em média móvel de 15 dias.
