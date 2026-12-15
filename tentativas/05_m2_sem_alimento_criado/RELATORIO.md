<!-- Gerado por `python -m shelscape.comparar` a partir de descricao.md e series.npz. Não edite este arquivo. -->
# Tentativa 5: M2, sem venda de alimento inexistente

## 1. Descrição

O M2 não busca se aproximar do artigo. Trata-se de um teste para identificar **de onde vem o acerto do M1**.

No código de 2017, um mercado pode vender mais do que recebeu, e um produtor pode vender mais do que tem. A figura e a tabela a seguir apresentam o balanço de alimento do M1.

![Produção, consumo com e sem origem em M1 e exportações em M1 e M2](anexo/trigo.png)

| Alimento no M1, mil kg por dia | Antes | Ano 1 | Ano 2 | Ano 3 | Ano 4 |
|---|---:|---:|---:|---:|---:|
| Produção | 2,61 | 0,79 | 1,24 | 2,15 | 2,61 |
| Exportação | 0,77 | 0,01 | 0,21 | 0,55 | 0,77 |
| Consumo | 2,16 | 1,51 | 1,34 | 1,88 | 2,16 |
| Alimento sem origem | 0,32 | 0,70 | 0,32 | 0,30 | 0,32 |
| Alimento sem origem em relação ao consumo | 15% | **46%** | 24% | 16% | 15% |

Observa-se que, no primeiro ano da crise, quase metade do alimento consumido não foi produzido nem saiu de estoques. O M2 é o M1 em Python ([tentativa 4b](../04b_m1_em_python/RELATORIO.md)) com essa criação de alimento proibida.

## 2. Alterações em relação à tentativa de origem

| Regra | No M1 (tentativa 4b) | No M2 |
|---|---|---|
| Venda do produtor | Pode vender mais do que tem | Só vende o que tem em estoque (`fix_sell_cap`) |
| Compra no mercado | Sempre atendida | Limitada ao estoque do mercado; na falta, é repartida (`fix_buy_ration`) |
| Débito da compra | Valor pago | Valor pago, como no M1 (`fix_buy_debit`) |

## 3. Resultado esperado

Buscava-se saber se a sequência do artigo, com meses de consumo no mínimo e fome só depois, se mantém quando só se consome o que foi produzido.

## 4. Resultados

**Erro médio: 57,6% da altura dos gráficos.** O valor 0 corresponderia a uma cópia perfeita do artigo. A régua, uma linha reta no nível anterior à enchente, tem erro de 22,3%. A tentativa de origem (4b · M1 em Python) teve 9,7%.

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


## 6. Análise dos resultados

O modelo colapsa, e já antes da enchente.

- **A economia parte de uma crise.** Antes da enchente, o consumo médio é de 1.558 kcal, e 48% dos trabalhadores estão abaixo do mínimo. No artigo, são 2.603 kcal e 4%.
- **O alimento não chega às cidades.** Antes da enchente, quem mora nas vilas consome 2.034 kcal, e quem mora nas cidades, 102 kcal: todos os trabalhadores urbanos passam fome. No M1, as cidades só se alimentam porque a compra é atendida com o mercado vazio.
- **A enchente eleva a fome a 100%.** O consumo cai a 413 kcal.
- **Sobra dinheiro.** Os trabalhadores não conseguem gastar o que ganham, e os painéis de poupança saem do quadro.
- **Renda e população rural ficam próximas do artigo.** Essas duas grandezas dependem pouco da quantidade de alimento que chega ao mercado.

A fome do M2 antes da enchente não decorre da falta de produção, que é a mesma do M1. O preço não reage aos pedidos não atendidos, e o alimento que não vai aos mercados locais é exportado: as exportações sobem de 0,77 para 1,26 mil kg por dia. Esses números foram medidos nas rodadas.

As mesmas rodadas foram repetidas sem a enchente. A figura e a tabela a seguir comparam os quatro casos.

![Consumo e fome em M1 e M2, com e sem enchente](anexo/com_sem_enchente.png)

| Em quatro anos | M1 sem enchente | M1 com enchente | M2 sem enchente | M2 com enchente |
|---|---:|---:|---:|---:|
| Consumo, kcal por dia | 2.781 | 2.051 | 1.558 | 1.041 |
| Com fome, % | 0,3 | 33,6 | 48,5 | 74,2 |

Observa-se que, no M2, metade dos trabalhadores já passa fome sem a enchente. Sendo assim, as duas tentativas que conservam o alimento (1 e 5) não reproduzem o artigo, e as duas que o reproduzem (3 e 4) criam alimento. O mais provável é que os gráficos de 2014 tenham sido gerados por um código com a mesma regra de compra. Trata-se de hipótese, que não pode ser confirmada porque esse código não é público.

O M2, porém, não foi calibrado e mantém a regra de exportação do código de 2017. Ele mostra que o abastecimento precisa ser refeito, mas não indica como seria a crise em um modelo coerente. A próxima pergunta é o que ocorre quando a exportação passa a ser apenas do que sobra depois de atendida a procura local, com uma nova calibração.

## 7. Como reproduzir

```
python tentativas/05_m2_sem_alimento_criado/rodar.py
python -m shelscape.comparar tentativas/05_m2_sem_alimento_criado
```

O `rodar.py` usa o motor em Python e leva cerca de dois minutos, com dez rodadas (sementes 100 a 109). As duas figuras desta página que não são do artigo (balanço de alimento e comparação com e sem enchente) vêm do material de trabalho original e não são refeitas pelos comandos deste repositório.
