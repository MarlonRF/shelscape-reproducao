<!-- Gerado por `python -m shelscape.comparar` a partir de descricao.md e series.npz. Não edite este arquivo. -->
# Tentativa 5 — M2: e se o alimento não pudesse ser criado?

## 1. O que é

M2 não tenta chegar mais perto do artigo. É o teste que mostra **de onde vem o acerto de M1**.

No código de 2017, um mercado pode vender mais do que recebeu e um produtor pode vender mais do que tem. A conta do alimento em M1:

![Produção, consumo com e sem origem em M1 e exportações em M1 e M2](anexo/trigo.png)

| Alimento em M1, mil kg por dia | Antes | Ano 1 | Ano 2 | Ano 3 | Ano 4 |
|---|---:|---:|---:|---:|---:|
| Produção | 2,61 | 0,79 | 1,24 | 2,15 | 2,61 |
| Exportação | 0,77 | 0,01 | 0,21 | 0,55 | 0,77 |
| Consumo | 2,16 | 1,51 | 1,34 | 1,88 | 2,16 |
| Alimento sem origem | 0,32 | 0,70 | 0,32 | 0,30 | 0,32 |
| Alimento sem origem em relação ao consumo | 15% | **46%** | 24% | 16% | 15% |

No primeiro ano da crise, quase metade do que se come não foi produzido nem saiu de estoque. M2 é o M1 em Python ([tentativa 4b](../04b_m1_em_python/RELATORIO.md)) com essa criação de alimento proibida.

## 2. O que muda em relação à tentativa de origem

| Regra | Em M1 (tentativa 4b) | Em M2 |
|---|---|---|
| Venda do produtor | Pode vender mais do que tem | Só vende o que tem em estoque (`fix_sell_cap`) |
| Compra no mercado | Sempre atendida | Limitada ao que há no mercado; na falta, é repartida (`fix_buy_ration`) |
| Débito da compra | Valor pago | Valor pago, igual a M1 (`fix_buy_debit`) |

## 3. O que esperávamos

Saber se a sequência do artigo (meses de consumo no mínimo, fome só depois) sobrevive quando só se come o que foi produzido.

## 4. Resultado

**Erro médio: 57,6% da altura dos gráficos.** Zero seria igual ao artigo; 22,3% é o erro de quem finge que a enchente não aconteceu. A tentativa de origem (4b · M1 em Python) teve 9,7%.

Nos gráficos, a linha laranja é o artigo e a azul é a média das rodadas desta tentativa. A faixa azul clara vai da menor à maior rodada.

### Figura 11 do artigo: médias de todos os trabalhadores

![Figura 11 do artigo: médias de todos os trabalhadores](figuras/fig11.png)

### Figura 11 do artigo: vilas e cidades em separado

![Figura 11 do artigo: vilas e cidades em separado](figuras/fig11_vilas_cidades.png)

### Figura 12 do artigo: renda e consumo em cinco faixas de renda

![Figura 12 do artigo: renda e consumo em cinco faixas de renda](figuras/fig12.png)

### Figura 13 do artigo: pessoas migrando, por direção

![Figura 13 do artigo: pessoas migrando, por direção](figuras/fig13.png)

### Erro médio em cada gráfico do artigo

A primeira coluna de números é o erro desta tentativa na unidade do próprio gráfico. As outras estão em % da altura do eixo, para que gráficos diferentes possam ser comparados. Quanto menor, mais perto do artigo.

O erro médio geral é a última linha: a média das três linhas de figura acima dela. A regra, com um exemplo de conta, está em [como comparamos](../../docs/como_comparamos.md).

| Gráfico do artigo | Esta tentativa, na unidade do gráfico | Sem enchente (régua) | Origem: 4b · M1 em Python | Esta tentativa |
|---|---:|---:|---:|---:|
| Fig. 11a · Renda | 0,019 dólar por dia | 38,7 | 12,1 | 9,5 |
| Fig. 11b · Consumo de alimento | 1.062 kcal por dia | 49,7 | 13,5 | 70,8 |
| Fig. 11c · Preço do alimento | 0,042 dólar por kg | 25,7 | 21,2 | 20,9 |
| Fig. 11d · População rural | 2,6 pontos | 37,5 | 15,7 | 6,4 |
| Fig. 11e · Consumo pago com poupança | 10,9 pontos | 22,2 | 5,6 | 18,2 |
| Fig. 11f · Trabalhadores com fome | 52,4 pontos | 27,6 | 13,3 | 52,4 |
| Fig. 11g · Renda poupada | 39,55 pontos | 44,0 | 12,3 | 494,3 |
| Fig. 11h · Poupança acumulada | 263,4 dólares | 52,9 | 4,2 | 526,8 |
| Fig. 12a · Renda por faixa | 0,035 dólar por dia | 21,6 | 9,9 | 8,8 |
| Fig. 12b · Consumo por faixa | 923 kcal por dia | 21,7 | 9,4 | 23,1 |
| Fig. 13 · Migração | 0,28 pontos | 7,9 | 7,1 | 7,0 |
| Figura 11 (média dos painéis medidos) | — | 37,3 | 12,2 | 149,9 |
| Figura 12 (média dos painéis medidos) | — | 21,7 | 9,6 | 16,0 |
| Figura 13 (1 painel) | — | 7,9 | 7,1 | 7,0 |
| **Erro médio geral (média das três figuras)** | — | 22,3 | 9,7 | 57,6 |

## 5. Marcos da crise

| Indicador | Artigo de 2014 | Origem: 4b · M1 em Python | Esta tentativa |
|---|---:|---:|---:|
| Consumo antes, kcal por dia | 2.603 | 2.781 | 1.558 |
| Pessoas com fome antes, % | 4,1 | 0,3 | 48,3 |
| População rural antes, % | 75,1 | 74,9 | 75,4 |
| Poupança antes, em dias de renda | 166,5 | 160,9 | 975,7 |
| Renda poupada antes, % | 7,4 | 7,5 | 44,8 |
| Dias até o consumo médio ficar abaixo de 1.730 kcal | 139 | 95 | 0 |
| Dias até a poupança cair a um décimo | 383 | 377 | — |
| Consumo mínimo, kcal por dia | 919 | 1.063 | 413 |
| Dia do consumo mínimo | 420 | 385 | 292 |
| Pico de pessoas com fome, % | 86,1 | 85,3 | 100,0 |
| Dia do pico de fome | 480 | 499 | 79 |
| Fome média em 3,08 anos, % | 32,0 | 42,4 | 82,4 |
| Queda máxima da renda, % | 58,8 | 52,8 | 52,8 |
| Alta máxima do preço, % | 60,1 | 102,5 | 148,9 |
| População rural mínima, % | 43,9 | 53,4 | 47,3 |
| Pico de migração, % | 4,0 | 3,1 | 4,2 |
| Migração média em 3,08 anos, % | 0,9 | 0,3 | 0,4 |


## 6. O que melhorou e o que continuou errado

**Desaba, e já antes da enchente.**

- **A economia parte em crise.** Antes da enchente, o consumo médio é de 1.558 kcal e 48% dos trabalhadores estão abaixo do mínimo. No artigo, são 2.603 kcal e 4%.
- **O alimento não chega às cidades.** Antes da enchente, quem mora nas vilas consome 2.034 kcal. Nas cidades, 102 kcal: todos passam fome. Em M1, as cidades só comem porque a compra é atendida com o mercado vazio.
- **A enchente leva a fome a 100%.** O consumo cai a 413 kcal.
- **O dinheiro sobra.** Os trabalhadores não conseguem gastar o que ganham, e os painéis de poupança saem do quadro.
- **Renda e população rural ficam parecidas com o artigo.** Essas duas dependem pouco de quanto alimento chega ao mercado.

A fome de M2 antes da enchente não vem de falta de produção, que é a mesma de M1. O preço não reage aos pedidos sem atendimento, e o alimento que não vai aos mercados locais é exportado: as exportações sobem de 0,77 para 1,26 mil kg por dia. Esses números foram medidos nas rodadas.

**Com e sem enchente.** As mesmas rodadas, repetidas sem o choque:

![Consumo e fome em M1 e M2, com e sem enchente](anexo/com_sem_enchente.png)

| Em quatro anos | M1 sem enchente | M1 com enchente | M2 sem enchente | M2 com enchente |
|---|---:|---:|---:|---:|
| Consumo, kcal por dia | 2.781 | 2.051 | 1.558 | 1.041 |
| Com fome, % | 0,3 | 33,6 | 48,5 | 74,2 |

**O que aprendemos.** As duas tentativas que conservam o alimento (1 e 5) não reproduzem o artigo. As duas que o reproduzem (3 e 4) criam alimento. O mais provável é que os gráficos de 2014 tenham saído de um código com a mesma regra de compra. É hipótese: não há como provar, porque esse código não é público.

**O que M2 não mostra.** M2 não foi calibrado e mantém a regra de exportação do código de 2017. Ele prova que o abastecimento precisa ser refeito. Não mede como seria a crise num modelo coerente.

**Próxima pergunta.** Mudar a regra de exportação, para só sair da região o que sobrar depois de atendida a procura local, e calibrar de novo.

## 7. Como reproduzir

```
python tentativas/05_m2_sem_alimento_criado/rodar.py
python -m shelscape.comparar tentativas/05_m2_sem_alimento_criado
```

`rodar.py` usa o motor em Python e leva cerca de dois minutos: dez rodadas (sementes 100 a 109). As duas figuras desta página que não são as do artigo (conta do alimento; com e sem enchente) vêm do material de trabalho original e não são refeitas pelos comandos deste repositório.
