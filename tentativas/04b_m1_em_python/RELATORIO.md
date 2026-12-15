<!-- Gerado por `python -m shelscape.comparar` a partir de descricao.md e series.npz. Não edite este arquivo. -->
# Tentativa 4b: M1 reescrito em Python

## 1. Descrição

Esta tentativa reescreve em Python ([motor.py](../../src/shelscape/motor.py)) o modelo da tentativa 4, com as mesmas regras e os mesmos parâmetros. Não se trata de uma hipótese nova, mas da **base de comparação** para quem testar alterações em Python, que roda em dois minutos e não exige o NetLogo.

## 2. Alterações em relação à tentativa de origem

| Aspecto | Na tentativa 4 | Nesta tentativa | Justificativa |
|---|---|---|---|
| Linguagem | NetLogo | Python | Rodar mais rápido e sem instalar o NetLogo |
| Regras e parâmetros | M1 | Os mesmos | Reescrita, sem alteração do modelo |

## 3. Resultado esperado

Esperavam-se os mesmos resultados da tentativa 4, a menos das diferenças de sorteio entre os dois programas.

## 4. Resultados

**Erro médio: 9,7% da altura dos gráficos.** O valor 0 corresponderia a uma cópia perfeita do artigo. A régua, uma linha reta no nível anterior à enchente, tem erro de 22,3%. A tentativa de origem (4 · M1) teve 8,8%.

Nos gráficos a seguir, a linha laranja representa o artigo, e a azul, a média das rodadas desta tentativa. A faixa azul clara vai da menor à maior rodada.

### Figura 11 do artigo: médias de todos os trabalhadores

![Figura 11 do artigo: médias de todos os trabalhadores](figuras/fig11.png)

### Figura 11 do artigo: vilas e cidades em separado

![Figura 11 do artigo: vilas e cidades em separado](figuras/fig11_vilas_cidades.png)

### Figura 12 do artigo: renda e consumo em cinco faixas de renda

![Figura 12 do artigo: renda e consumo em cinco faixas de renda](figuras/fig12.png)

### Figura 13 do artigo: pessoas migrando, por direção

![Figura 13 do artigo: pessoas migrando, por direção](figuras/fig13.png)

### Erro médio em cada gráfico do artigo

A tabela a seguir apresenta o erro em cada painel. A primeira coluna numérica traz o erro desta tentativa na unidade do próprio gráfico; as demais, em porcentagem da altura do eixo, o que permite comparar gráficos diferentes. Quanto menor o valor, mais próxima a curva do artigo.

O erro médio geral, na última linha, é a média das três linhas de figura acima dela. O cálculo, com um exemplo, está em [como comparamos](../../docs/como_comparamos.md).

| Gráfico do artigo | Esta tentativa, na unidade do gráfico | Sem enchente (régua) | Origem: 4 · M1 | Esta tentativa |
|---|---:|---:|---:|---:|
| Fig. 11a · Renda | 0,024 dólar por dia | 38,7 | 11,7 | 12,1 |
| Fig. 11b · Consumo de alimento | 203 kcal por dia | 49,7 | 13,3 | 13,5 |
| Fig. 11c · Preço do alimento | 0,042 dólar por kg | 25,7 | 20,9 | 21,2 |
| Fig. 11d · População rural | 6,3 pontos | 37,5 | 15,6 | 15,7 |
| Fig. 11e · Consumo pago com poupança | 3,3 pontos | 22,2 | 5,4 | 5,6 |
| Fig. 11f · Trabalhadores com fome | 13,3 pontos | 27,6 | 9,8 | 13,3 |
| Fig. 11g · Renda poupada | 0,98 pontos | 44,0 | 11,7 | 12,3 |
| Fig. 11h · Poupança acumulada | 2,1 dólares | 52,9 | 4,3 | 4,2 |
| Fig. 12a · Renda por faixa | 0,040 dólar por dia | 21,6 | 8,0 | 9,9 |
| Fig. 12b · Consumo por faixa | 374 kcal por dia | 21,7 | 7,5 | 9,4 |
| Fig. 13 · Migração | 0,28 pontos | 7,9 | 7,1 | 7,1 |
| Figura 11 (média dos painéis medidos) | — | 37,3 | 11,6 | 12,2 |
| Figura 12 (média dos painéis medidos) | — | 21,7 | 7,7 | 9,6 |
| Figura 13 (1 painel) | — | 7,9 | 7,1 | 7,1 |
| **Erro médio geral (média das três figuras)** | — | 22,3 | 8,8 | 9,7 |

## 5. Marcos da crise

| Indicador | Artigo de 2014 | Origem: 4 · M1 | Esta tentativa |
|---|---:|---:|---:|
| Consumo antes, kcal por dia | 2.603 | 2.782 | 2.781 |
| Pessoas com fome antes, % | 4,1 | 2,2 | 0,3 |
| População rural antes, % | 75,1 | 75,0 | 74,9 |
| Poupança antes, em dias de renda | 166,5 | 159,6 | 160,9 |
| Renda poupada antes, % | 7,4 | 7,4 | 7,5 |
| Dias até o consumo médio ficar abaixo de 1.730 kcal | 139 | 89 | 95 |
| Dias até a poupança cair a um décimo | 383 | 397 | 377 |
| Consumo mínimo, kcal por dia | 919 | 1.061 | 1.063 |
| Dia do consumo mínimo | 420 | 387 | 385 |
| Pico de pessoas com fome, % | 86,1 | 82,6 | 85,3 |
| Dia do pico de fome | 480 | 513 | 499 |
| Fome média em 3,08 anos, % | 32,0 | 36,9 | 42,4 |
| Queda máxima da renda, % | 58,8 | 52,8 | 52,8 |
| Alta máxima do preço, % | 60,1 | 101,4 | 102,5 |
| População rural mínima, % | 43,9 | 54,5 | 53,4 |
| Pico de migração, % | 4,0 | 3,1 | 3,1 |
| Migração média em 3,08 anos, % | 0,9 | 0,3 | 0,3 |


## 6. Análise dos resultados

Os resultados são quase iguais aos da tentativa 4, com uma diferença na contagem da fome.

- **Consumo, renda, preço, poupança e migração coincidem.** O consumo mínimo é de 1.063 kcal, contra 1.061 kcal no NetLogo.
- **A fome média é mais alta** (42% contra 37% em três anos) e, por isso, o erro médio é de 9,7%, e não de 8,8%. O consumo médio é quase o mesmo nos dois programas; o que muda é quantos trabalhadores ficam logo abaixo ou logo acima de 1.730 kcal. Muitos ficam a menos de 1 kcal do limite, e a contagem de trabalhadores com fome é sensível a isso.

Sendo assim, uma alteração testada em Python deve ser comparada com esta tentativa, e não com a 4. Caso contrário, o efeito da alteração se misturaria com o da troca de programa.

## 7. Como reproduzir

```
python tentativas/04b_m1_em_python/rodar.py
python -m shelscape.comparar tentativas/04b_m1_em_python
```

Dez rodadas (sementes 100 a 109), em cerca de dois minutos.
