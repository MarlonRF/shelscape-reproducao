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

**Com a [tentativa 6](../06_despensa_primeiro/RELATORIO.md), é a que mais se aproxima do artigo.**

- **Consumo, fome e poupança acompanham o artigo.** O consumo mínimo é de 1.061 kcal (artigo: 919). O pico de fome é de 83% (artigo: 86%). Os painéis e, g e h, sobre a poupança, são os mais bem reproduzidos.
- **As vilas saem melhor que as cidades.** Nas cidades, a fome dura mais do que no artigo e o preço fica acima do publicado o tempo todo.
- **O choque chega cedo demais.** A renda cai 53% no primeiro dia. No artigo, leva cerca de quatro meses.
- **O preço cai antes de subir.** Nos dez primeiros dias ele cai pela metade, porque a renda dos compradores desaba antes de a oferta encolher. Depois dobra. No artigo, fica estável por dois meses e sobe 60%.
- **A migração é o ponto mais fraco.** A saída das vilas tem pouco mais de um terço da altura do artigo. A volta chega um ano mais tarde, com um quinto do tamanho.

**Por que esses gráficos diferem.** "Conferido no código" quer dizer que a regra foi lida no programa dos autores ([shelscape_2014.nlogo](../../netlogo/config_2014/shelscape_2014.nlogo)). "Hipótese" é suspeita ainda sem teste. Nenhuma das causas abaixo foi medida, isto é, testada com uma rodada com e sem a regra.

| Gráfico | O que difere do artigo | Por quê | Certeza |
|---|---|---|---|
| Renda (11a) | Cai 53% no primeiro dia. No artigo, leva cerca de quatro meses | O salário é pago por unidade produzida no dia (`agents-pay`). Quando a enchente corta a produção, o salário cai no mesmo dia | A regra foi conferida no código. Que ela explique a diferença inteira é hipótese |
| Preço (11c) | Cai pela metade em dez dias e depois dobra. No artigo, fica estável por dois meses e sobe 60% | O preço segue a procura dividida pela oferta (`markets-update-price`). A renda some antes de a oferta encolher, então a procura cai primeiro. Depois, com a prateleira vazia, o preço sobe 0,01 a cada atualização, e o único limite é 200 | As regras foram conferidas no código. O peso de cada uma é hipótese |
| População rural (11d) e migração (13) | Sai menos gente das vilas. A volta chega um ano depois, com um quinto do tamanho | Só oito trabalhadores por dia reavaliam onde morar (`mig-per-tick`), e a escolha depende da diferença de renda entre os lugares. A tentativa 3 errava para o outro lado: saía gente demais | Hipótese |
| Fome (11f) | Nas cidades, dura mais do que no artigo nos anos 2 e 3 | Não sabemos. O preço nas cidades fica acima do publicado o tempo todo, o que pode segurar o consumo abaixo do mínimo | Hipótese |

**O porém.** M1 só funciona porque o código dos autores atende toda compra, mesmo com o mercado vazio. No primeiro ano da crise, 46% do alimento consumido não foi produzido por ninguém. A [tentativa 5](../05_m2_sem_alimento_criado/RELATORIO.md) mostra o que acontece quando isso é proibido.

**Próximas tentativas possíveis.** Nenhuma foi testada. Cada uma viraria uma pasta nova, copiada de [`_modelo`](../_modelo), com uma mudança só.

| Ideia | O que mudaria | Gráfico que deve melhorar |
|---|---|---|
| Salário pago pelas vendas | O salário passa a sair do que o proprietário vende, e não do que se produz no dia. O interruptor já existe: `wage_mode="revenue"` | Renda (11a) e a queda inicial do preço (11c) |
| Mais gente reavaliando a migração | Aumentar `mig_per_tick`, hoje 8 trabalhadores por dia | População rural (11d) e migração (13) |
| Subida do preço mais contida | Um passo menor ou um teto para o preço quando a prateleira está vazia. Pede uma regra nova no motor | Preço (11c) |
| Produção própria caindo só em parte | Hoje a produção própria do proprietário cai 70%, junto com a capacidade. Testar uma queda menor | Consumo (11b) e fome (11f) |

A ideia de gastar a despensa antes da poupança já foi testada: é a [tentativa 6](../06_despensa_primeiro/RELATORIO.md).

## 7. Como reproduzir

```
python tentativas/04_m1_quatro_regras/rodar.py
python -m shelscape.comparar tentativas/04_m1_quatro_regras
```

`rodar.py` precisa do NetLogo 6.4.0 e leva cerca de nove minutos: dez rodadas (sementes 100 a 109) de 3.600 dias. O `series.npz` desta pasta vem de rodadas feitas em 13 de dezembro de 2026. **Conferido** em 14 de dezembro de 2026: executado de novo, em outra máquina, o `rodar.py` reproduz as dez rodadas sem nenhuma diferença. M1 também existe em Python, que roda em dois minutos: é a [tentativa 4b](../04b_m1_em_python/RELATORIO.md).
