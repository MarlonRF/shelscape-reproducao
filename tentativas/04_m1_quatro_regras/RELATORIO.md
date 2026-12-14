<!-- Gerado por `python -m shelscape.comparar` a partir de descricao.md e series.npz. Não edite este arquivo. -->
# Tentativa 4 — M1: o código de 2017 com quatro regras ajustadas

## 1. O que é

A tentativa 3 com quatro regras mudadas. Para escolhê-las, testamos 22 mudanças de regra, uma por vez, e depois combinações. M1 é a combinação escolhida, conferida com dez rodadas novas, que não tinham sido usadas na escolha. A busca completa está em [busca_das_regras.md](busca_das_regras.md).

## 2. O que muda em relação à tentativa de origem

| Regra | No código de 2017 | Em M1 | Efeito |
|---|---|---|---|
| Produção própria do proprietário rural | Continua igual durante a enchente | Cai 70%, junto com a capacidade | É a única mudança com efeito claro. A crise deixa de ser funda demais |
| Recuperação da capacidade | Um ano | Dois anos, como diz o texto do artigo | Depende de como se lê a Figura 12 |
| Sorteio do destino de quem migra | Favorece as cidades por um erro de soma | Probabilidades corrigidas | Pequeno |
| Débito da compra na poupança | Desconta a quantidade errada | Desconta o valor pago | Pequeno |

Os quatro interruptores estão em [experimento.xml](experimento.xml): `selfprod-mode`, `recovery-ticks`, `mig-norm-mode` e `fix-buy-debit`.

## 3. O que esperávamos

Que a crise deixasse de ser funda demais (consumo mínimo, queda da renda, pico de fome) sem perder o calendário que a tentativa 3 acertou.

## 4. Resultado

**Nota: 8,8.** Zero seria igual ao artigo; 22,3 é a nota de quem finge que a enchente não aconteceu. A tentativa de origem (3 · NetLogo de 2017 calibrado) teve 11,1.

Nos gráficos, a linha laranja é o artigo e a azul é a média das rodadas desta tentativa. A faixa azul clara vai da menor à maior rodada.

### Figura 11 do artigo: médias de todos os trabalhadores

![Figura 11 do artigo: médias de todos os trabalhadores](figuras/fig11.png)

### Figura 11 do artigo: vilas e cidades em separado

![Figura 11 do artigo: vilas e cidades em separado](figuras/fig11_vilas_cidades.png)

### Figura 12 do artigo: renda e consumo em cinco faixas de renda

![Figura 12 do artigo: renda e consumo em cinco faixas de renda](figuras/fig12.png)

### Figura 13 do artigo: pessoas migrando, por direção

![Figura 13 do artigo: pessoas migrando, por direção](figuras/fig13.png)

### Distância a cada gráfico do artigo

Em % da altura do eixo do gráfico. Quanto menor, mais perto do artigo.

| Gráfico do artigo | Sem enchente (régua) | Origem: 3 · NetLogo de 2017 calibrado | Esta tentativa |
|---|---:|---:|---:|
| Fig. 11a · Renda | 38,7 | 15,4 | 11,7 |
| Fig. 11b · Consumo de alimento | 49,7 | 17,8 | 13,3 |
| Fig. 11c · Preço do alimento | 25,7 | 18,9 | 20,9 |
| Fig. 11d · População rural | 37,5 | 20,2 | 15,6 |
| Fig. 11e · Consumo pago com poupança | 22,2 | 11,0 | 5,4 |
| Fig. 11f · Trabalhadores com fome | 27,6 | 14,3 | 9,8 |
| Fig. 11g · Renda poupada | 44,0 | 14,9 | 11,7 |
| Fig. 11h · Poupança acumulada | 52,9 | 6,5 | 4,3 |
| Fig. 12a · Renda por faixa | 21,6 | 12,2 | 8,0 |
| Fig. 12b · Consumo por faixa | 21,7 | 10,8 | 7,5 |
| Fig. 13 · Migração | 7,9 | 6,9 | 7,1 |
| **Nota (média das três figuras)** | 22,3 | 11,1 | 8,8 |

## 5. Marcos da crise

| Indicador | Artigo de 2014 | Origem: 3 · NetLogo de 2017 calibrado | Esta tentativa |
|---|---:|---:|---:|
| Consumo antes, kcal por dia | 2.603 | 2.783 | 2.782 |
| Pessoas com fome antes, % | 4,1 | 1,7 | 2,2 |
| População rural antes, % | 75,1 | 75,4 | 75,0 |
| Poupança antes, em dias de renda | 166,5 | 159,6 | 159,6 |
| Renda poupada antes, % | 7,4 | 7,4 | 7,4 |
| Dias até o consumo médio ficar abaixo de 1.730 kcal | 139 | 52 | 89 |
| Dias até a poupança cair a um décimo | 383 | 324 | 397 |
| Consumo mínimo, kcal por dia | 919 | 749 | 1.061 |
| Dia do consumo mínimo | 420 | 380 | 387 |
| Pico de pessoas com fome, % | 86,1 | 93,9 | 82,6 |
| Dia do pico de fome | 480 | 486 | 513 |
| Fome média em 3,08 anos, % | 32,0 | 44,7 | 36,9 |
| Queda máxima da renda, % | 58,8 | 65,8 | 52,8 |
| Alta máxima do preço, % | 60,1 | 96,8 | 101,4 |
| População rural mínima, % | 43,9 | 37,0 | 54,5 |
| Pico de migração, % | 4,0 | 5,6 | 3,1 |
| Migração média em 3,08 anos, % | 0,9 | 0,5 | 0,3 |


## 6. O que melhorou e o que continuou errado

**É a tentativa que mais se aproxima do artigo.**

- **Consumo, fome e poupança acompanham o artigo.** O consumo mínimo é de 1.061 kcal (artigo: 919). O pico de fome é de 83% (artigo: 86%). Os painéis e, g e h, sobre a poupança, são os mais bem reproduzidos.
- **As vilas saem melhor que as cidades.** Nas cidades, a fome dura mais do que no artigo e o preço fica acima do publicado o tempo todo.
- **O choque chega cedo demais.** A renda cai 53% no primeiro dia. No artigo, leva cerca de quatro meses.
- **O preço cai antes de subir.** Nos dez primeiros dias ele cai pela metade, porque a renda dos compradores desaba antes de a oferta encolher. Depois dobra. No artigo, fica estável por dois meses e sobe 60%.
- **A migração é o ponto mais fraco.** A saída das vilas tem pouco mais de um terço da altura do artigo. A volta chega um ano mais tarde, com um quinto do tamanho.

**O porém.** M1 só funciona porque o código dos autores atende toda compra, mesmo com o mercado vazio. No primeiro ano da crise, 46% do alimento consumido não foi produzido por ninguém. A [tentativa 5](../05_m2_sem_alimento_criado/RELATORIO.md) mostra o que acontece quando isso é proibido.

**Próximas perguntas, ainda sem teste.** A produção própria do proprietário cair só em parte; mais pessoas reavaliando onde morar por dia; salário pago pelo que se vende, para a renda cair aos poucos. A pasta [`_modelo`](../_modelo) serve de ponto de partida para testá-las em Python.

## 7. Como reproduzir

```
python tentativas/04_m1_quatro_regras/rodar.py
python -m shelscape.comparar tentativas/04_m1_quatro_regras
```

`rodar.py` precisa do NetLogo 6.4.0 e faz dez rodadas (sementes 100 a 109) de 3.600 dias, bem mais demoradas que as das tentativas em Python. O `series.npz` desta pasta vem dessas dez rodadas, feitas em 13 de dezembro de 2026 com o mesmo modelo e o mesmo `experimento.xml`. **Não conferido:** o `rodar.py` em si ainda não foi executado de ponta a ponta, porque a máquina em que o repositório foi montado não tem o NetLogo. M1 também existe em Python, que roda em dois minutos: é a [tentativa 4b](../04b_m1_em_python/RELATORIO.md).
