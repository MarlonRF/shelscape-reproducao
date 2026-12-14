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
- **"Fora da escala":** a curva azul passou do quadro, e a nota informa o maior valor.
- **"Não medido":** a tentativa não registrou aquela grandeza.

## A regra de unidades

- **Consumo (kcal) e percentuais** aparecem como saem da simulação, sem ajuste.
- **Renda, preço e poupança** são igualados ao nível do artigo nos 90 dias antes da enchente, porque o artigo não informa uma conversão para dólares que feche ([inconsistências](inconsistencias_artigo_2014.md), itens 3 a 5). Nesses três, compare a forma da curva, e não o ponto de partida.

## A nota

1. Para cada curva do artigo, mede-se a distância média entre a tentativa e o artigo, mês a mês.
2. Essa distância é dividida pela altura do eixo do gráfico publicado, e vira uma porcentagem. Assim, renda em dólares e fome em % ficam na mesma escala.
3. A distância de um painel é a média das suas curvas. A de uma figura é a média dos seus painéis.
4. **A nota é a média das três figuras.** Cada figura pesa o mesmo.

**Zero** seria uma cópia perfeita do artigo.

**A régua** é a nota de quem desenha uma linha reta em cada gráfico, como se a enchente não tivesse acontecido: 22,3. Uma tentativa só explica alguma coisa quando fica abaixo dela.

## Os marcos da crise

Além da nota, cada relatório traz uma tabela com a situação antes da enchente e as datas e tamanhos da crise (quando o consumo cruza o mínimo, o pico de fome, a queda da renda e outros), medidos do mesmo jeito no artigo e na tentativa, nos 3,08 anos que os gráficos do artigo cobrem. A coluna do artigo vem de pontos mensais, por isso seus dias são múltiplos de 30.

## Limites

- A nota mede semelhança com os gráficos publicados. Não mede se o modelo faz sentido: a tentativa mais parecida com o artigo cria alimento que ninguém produziu ([tentativa 5](../tentativas/05_m2_sem_alimento_criado/RELATORIO.md)).
- O artigo não diz como formou as faixas da Figura 12. Tentativas que as formam de outro jeito dizem isso no próprio relatório.
- Painel não medido não entra na nota daquela tentativa.
