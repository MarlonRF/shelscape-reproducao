# Como as tentativas são comparadas com o artigo

Todas as tentativas são avaliadas da mesma forma, pelo código de [comparar.py](../src/shelscape/comparar.py). Este documento descreve o que é comparado, como ler os gráficos e como se calcula o erro médio.

## O que é comparado

O artigo tem 20 figuras. As Figuras 11, 12 e 13 trazem os resultados da enchente e são comparadas ponto a ponto:

- **Figura 11**, com oito painéis: renda, consumo, preço, população rural, consumo pago com poupança, trabalhadores com fome, renda poupada e poupança acumulada.
- **Figura 12**: renda e consumo em cinco faixas de renda.
- **Figura 13**: trabalhadores migrando, no total e em quatro direções.

Os pontos do artigo foram lidos mês a mês nos gráficos publicados e estão em [dados/alvos_2014.csv](../dados/alvos_2014.csv). São 37 curvas e 1.435 pontos, com erro de leitura de cerca de 1% da altura do eixo.

Ficam de fora as Figuras 1 a 10, que explicam o modelo, 14 e 15, que são capturas de tela das redes, sem números, e 16 a 20, que tratam das políticas de auxílio e de enchentes de outros tamanhos.

## Como ler os gráficos

- **Laranja:** o artigo.
- **Azul:** a tentativa. A linha é a média das rodadas, e a faixa clara vai da menor à maior rodada.
- **Eixo horizontal:** anos desde a enchente. Um ano do modelo tem 360 dias.
- **Linha pontilhada:** 1.730 kcal por dia, o consumo mínimo do artigo. Abaixo dela, o trabalhador é contado como "com fome".
- **"Fora da escala":** a curva azul ultrapassou o quadro, e o aviso informa o maior valor.
- **"Não medido":** a tentativa não registrou aquela grandeza.

## Regra de unidades

O consumo, em kcal, e os percentuais aparecem como saem da simulação, sem ajuste. A renda, o preço e a poupança, por outro lado, são igualados ao nível do artigo nos 90 dias anteriores à enchente, porque o artigo não informa uma conversão para dólares que feche suas próprias contas ([análise do artigo](inconsistencias_artigo_2014.md), itens 2 a 5). Nesses três casos, deve-se comparar a forma da curva, e não o ponto de partida.

## O erro médio

O erro médio indica a que distância, em média, a curva da tentativa passa da curva do artigo. Quanto menor, melhor. Trata-se do erro absoluto médio, dividido pela altura do eixo do gráfico. O cálculo tem quatro passos.

**Passo 1: o erro de uma curva.** Em cada mês, mede-se a diferença entre a tentativa e o artigo, em valor absoluto, isto é, sem sinal. Em seguida, calcula-se a média de todos os meses e de todas as rodadas.

A tabela a seguir apresenta, como exemplo, a curva de trabalhadores com fome (Figura 11f, todos os trabalhadores) na tentativa 4 (M1).

| Anos desde a enchente | Artigo, % | M1, % | Erro, em pontos |
|---|---:|---:|---:|
| 0,5 | 4,3 | 3,0 | 2,8 |
| 1,0 | 59,5 | 62,9 | 3,4 |
| 1,5 | 80,8 | 79,5 | 2,7 |
| 2,0 | 34,7 | 46,7 | 12,0 |
| 2,5 | 11,8 | 26,0 | 14,2 |

*A coluna M1 é a média das dez rodadas. O erro é medido em cada rodada e só depois se calcula a média; por isso, pode ser um pouco maior que a diferença entre as duas colunas.*

Na média dos 39 meses dessa curva, o erro é de **6,75 pontos**, ou seja, a curva do M1 passa, em média, a 6,75 pontos percentuais da curva do artigo.

**Passo 2: o erro de um painel.** Calcula-se a média das curvas do painel. O resultado, na unidade do gráfico, é o que cada relatório mostra na coluna "na unidade do gráfico". Em seguida, divide-se esse valor pela altura do eixo do gráfico publicado, para expressá-lo em porcentagem. É essa conversão que permite reunir a renda, em dólares, e a fome, em porcentagem.

O painel 11f tem três curvas: todos os trabalhadores (6,75), vilas (4,59) e cidades (18,12). A média é de **9,8 pontos**. Como o eixo do painel vai de 0 a 100, o erro do painel é 9,82 ÷ 100 = **9,8%**.

Da mesma forma, no painel da renda (11a), o erro médio é de **0,023 dólar por dia**, e o eixo tem 0,20 dólar de altura: 0,023 ÷ 0,20 = 11,7%. A tabela a seguir apresenta a altura do eixo e o número de curvas de cada painel.

| Painel | Altura do eixo | Curvas |
|---|---:|---:|
| 11a · Renda | 0,20 dólar por dia | 3 |
| 11b · Consumo de alimento | 1.500 kcal por dia | 3 |
| 11c · Preço do alimento | 0,20 dólar por kg | 3 |
| 11d · População rural | 40 pontos percentuais | 1 |
| 11e · Consumo pago com poupança | 60 pontos | 3 |
| 11f · Trabalhadores com fome | 100 pontos | 3 |
| 11g · Renda poupada | 8 pontos | 3 |
| 11h · Poupança acumulada | 50 dólares | 3 |
| 12a · Renda por faixa | 0,40 dólar por dia | 5 |
| 12b · Consumo por faixa | 4.000 kcal por dia | 5 |
| 13 · Migração | 4 pontos | 5 |

**Passo 3: o erro de uma figura.** É a média dos seus painéis. Para o M1:

- Figura 11: média de 11,7 · 13,3 · 20,9 · 15,6 · 5,4 · 9,8 · 11,7 · 4,3 = **11,6**
- Figura 12: média de 8,0 · 7,5 = **7,7**
- Figura 13: um único painel = **7,1**

**Passo 4: o erro médio geral.** É a média das três figuras: (11,6 + 7,7 + 7,1) ÷ 3 = **8,8%**. Cada figura tem o mesmo peso, para que os oito painéis da Figura 11 não dominem o resultado.

Todo relatório traz esse cálculo na tabela "Erro médio em cada gráfico do artigo", com uma linha por painel, uma por figura e o erro médio geral ao final.

### Como interpretar o valor

O erro médio varia de 0, que corresponderia a uma cópia perfeita do artigo, a valores sem limite superior: uma curva que sai do quadro pode ultrapassar 100%. No caso do M1, 8,8% significa que, em média, a curva da tentativa passa a 8,8% da altura do gráfico de distância da curva do artigo.

Como referência, adota-se uma régua de **22,3%**. Esse é o erro de uma linha reta em cada gráfico, mantida no nível anterior à enchente, como se ela não tivesse ocorrido. Sendo assim, uma tentativa só explica algo além da régua quando seu erro fica abaixo desse valor.

## Marcos da crise

Além do erro médio, cada relatório traz uma tabela com a situação antes da enchente e as datas e magnitudes da crise: quando o consumo cruza o mínimo, o pico de fome, a queda da renda, entre outros. Os marcos são medidos da mesma forma no artigo e na tentativa, nos 3,08 anos cobertos pelos gráficos do artigo. A coluna do artigo é calculada a partir de pontos mensais; por isso, seus dias são múltiplos de 30.

## Limitações

- O erro médio mede a semelhança com os gráficos publicados, e não a coerência do modelo. A tentativa mais próxima do artigo atende compras com alimento que ninguém produziu ([tentativa 5](../tentativas/05_m2_sem_alimento_criado/RELATORIO.md)).
- O artigo não informa como formou as faixas da Figura 12. As tentativas que as formam de outra maneira registram isso no próprio relatório.
- Um painel não medido não entra no erro médio da tentativa.
