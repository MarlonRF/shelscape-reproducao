# Como comparamos uma tentativa com o artigo

Toda tentativa é medida do mesmo jeito, pelo código de [comparar.py](../src/shelscape/comparar.py).

## O que é comparado

O artigo tem 20 figuras. As Figuras 11, 12 e 13 trazem os resultados da enchente e são comparadas ponto a ponto:

- **Figura 11**, oito painéis: renda, consumo, preço, população rural, consumo pago com poupança, pessoas com fome, renda poupada e poupança acumulada.
- **Figura 12**: renda e consumo em cinco faixas de renda.
- **Figura 13**: pessoas migrando, no total e em quatro direções.

Os pontos do artigo foram lidos mês a mês nos gráficos publicados e estão em [dados/alvos_2014.csv](../dados/alvos_2014.csv): 37 curvas, 1.435 pontos, com erro de leitura de cerca de 1% da altura do eixo.

Ficam de fora as Figuras 1 a 10 (explicam o modelo), 14 e 15 (capturas de tela das redes, sem números) e 16 a 20 (políticas de auxílio e enchentes de outros tamanhos).

## Como ler os gráficos

- **Laranja:** o artigo.
- **Azul:** a tentativa. A linha é a média das rodadas, e a faixa clara vai da menor à maior.
- **Eixo horizontal:** anos desde a enchente. Um ano do modelo tem 360 dias.
- **Linha pontilhada:** 1.730 kcal por dia, o consumo mínimo do artigo. Abaixo dela, a pessoa conta como "com fome".
- **"Fora da escala":** a curva azul passou do quadro, e o aviso informa o maior valor.
- **"Não medido":** a tentativa não registrou aquela grandeza.

## A regra de unidades

- **Consumo (kcal) e percentuais** aparecem como saem da simulação, sem ajuste.
- **Renda, preço e poupança** são igualados ao nível do artigo nos 90 dias antes da enchente, porque o artigo não informa uma conversão para dólares que feche ([inconsistências](inconsistencias_artigo_2014.md), itens 3 a 5). Nesses três, compare a forma da curva, e não o ponto de partida.

## O erro médio

O erro médio responde a uma pergunta: **em média, a que distância a curva da tentativa passa da curva do artigo?** Quanto menor, melhor. O nome técnico é erro absoluto médio, dividido pela altura do eixo do gráfico. São quatro passos.

**Passo 1 — o erro em uma curva.** Em cada mês, mede-se quanto a tentativa está acima ou abaixo do artigo, sem sinal. Depois tira-se a média de todos os meses e de todas as rodadas.

Exemplo: a curva "pessoas com fome, todos os trabalhadores" (Fig. 11f) na tentativa 4 (M1).

| Anos desde a enchente | Artigo, % | M1, % | Erro, em pontos |
|---|---:|---:|---:|
| 0,5 | 4,3 | 3,0 | 2,8 |
| 1,0 | 59,5 | 62,9 | 3,4 |
| 1,5 | 80,8 | 79,5 | 2,7 |
| 2,0 | 34,7 | 46,7 | 12,0 |
| 2,5 | 11,8 | 26,0 | 14,2 |

*A coluna M1 é a média das dez rodadas. O erro é medido em cada rodada e depois tirada a média, por isso pode ser um pouco maior que a diferença entre as duas colunas.*

Na média dos 39 meses dessa curva, o erro é de **6,75 pontos**: a curva do M1 passa, em média, a 6,75 pontos percentuais da curva do artigo.

**Passo 2 — o erro de um painel.** Tira-se a média das curvas do painel. O resultado está na unidade do gráfico, e é o que cada relatório mostra na coluna "na unidade do gráfico". Depois divide-se pela altura do eixo do gráfico publicado, para virar uma porcentagem. É isso que permite juntar renda em dólares com fome em %.

O painel 11f tem três curvas: todos os trabalhadores (6,75), vilas (4,59) e cidades (18,12). A média é **9,8 pontos**. O eixo do painel vai de 0 a 100, altura 100. Erro do painel: 9,82 ÷ 100 = **9,8%**.

Outro exemplo: no painel da renda (11a), o erro médio é de **0,023 dólar por dia** e o eixo tem 0,20 dólar de altura: 0,023 ÷ 0,20 = 11,7%.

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

**Passo 3 — o erro de uma figura.** É a média dos seus painéis. Para o M1:

- Figura 11: média de 11,7 · 13,3 · 20,9 · 15,6 · 5,4 · 9,8 · 11,7 · 4,3 = **11,6**
- Figura 12: média de 8,0 · 7,5 = **7,7**
- Figura 13: um painel só = **7,1**

**Passo 4 — o erro médio geral.** É a média das três figuras: (11,6 + 7,7 + 7,1) ÷ 3 = **8,8%**. Cada figura pesa o mesmo, para que os oito painéis da Figura 11 não dominem a conta.

Todo relatório traz essa conta na tabela "Erro médio em cada gráfico do artigo": uma linha por painel, uma por figura e o erro médio geral no fim.

### Como ler o número

- **Zero** seria uma cópia perfeita do artigo.
- **8,8%** quer dizer: em média, a curva do M1 passa a 8,8% da altura do gráfico de distância da curva do artigo.
- **A régua (22,3%)** é o erro de quem desenha uma linha reta em cada gráfico, parada no nível de antes da enchente, como se ela não tivesse acontecido. Uma tentativa só explica alguma coisa quando fica abaixo da régua.
- Não há erro máximo: uma curva que sai do quadro pode passar de 100%.

## Os marcos da crise

Além do erro médio, cada relatório traz uma tabela com a situação antes da enchente e as datas e tamanhos da crise (quando o consumo cruza o mínimo, o pico de fome, a queda da renda e outros), medidos do mesmo jeito no artigo e na tentativa, nos 3,08 anos que os gráficos do artigo cobrem. A coluna do artigo vem de pontos mensais, por isso seus dias são múltiplos de 30.

## Limites

- O erro médio mede semelhança com os gráficos publicados. Não mede se o modelo faz sentido: a tentativa mais parecida com o artigo cria alimento que ninguém produziu ([tentativa 5](../tentativas/05_m2_sem_alimento_criado/RELATORIO.md)).
- O artigo não diz como formou as faixas da Figura 12. Tentativas que as formam de outro jeito dizem isso no próprio relatório.
- Painel não medido não entra no erro médio daquela tentativa.
