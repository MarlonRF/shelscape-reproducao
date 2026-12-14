<!-- nome: 4 · M1 -->
<!-- origem: 03_netlogo_2017_calibrado -->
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

<!-- resultados -->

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
