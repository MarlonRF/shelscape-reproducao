<!-- nome: 4 · M1 -->
<!-- origem: 03_netlogo_2017_calibrado -->
# Tentativa 4: M1, o código de 2017 com quatro regras ajustadas

## 1. Descrição

Esta tentativa é a tentativa 3 com quatro regras alteradas. Para escolhê-las, foram testadas 22 alterações de regra, uma por vez, e depois combinações. O M1 é a combinação escolhida, confirmada com dez rodadas novas, que não tinham sido usadas na escolha. A busca completa está no [anexo](busca_das_regras.md).

## 2. Alterações em relação à tentativa de origem

| Regra | No código de 2017 | No M1 | Efeito |
|---|---|---|---|
| Autoprodução do proprietário rural | Permanece igual durante a enchente | Cai 70%, junto com a capacidade | Única alteração com efeito claro. A crise deixa de ser mais profunda que a publicada |
| Recuperação da capacidade | Um ano | Dois anos, como informa o texto do artigo | Depende de como se interpreta a Figura 12 |
| Sorteio do destino de quem migra | Favorece as cidades por um erro de soma | Probabilidades corrigidas | Pequeno |
| Débito da compra na poupança | Desconta a quantidade errada | Desconta o valor pago | Pequeno |

As quatro opções estão em [experimento.xml](experimento.xml): `selfprod-mode`, `recovery-ticks`, `mig-norm-mode` e `fix-buy-debit`.

## 3. Resultado esperado

Esperava-se que a crise deixasse de ser mais profunda que a publicada (consumo mínimo, queda da renda e pico de fome), sem perder o calendário que a tentativa 3 reproduziu.

<!-- resultados -->

## 6. Análise dos resultados

Junto com a [tentativa 6](../06_despensa_primeiro/RELATORIO.md), o M1 é o resultado mais próximo do artigo.

- **Consumo, fome e poupança acompanham o artigo.** O consumo mínimo é de 1.061 kcal (artigo: 919), e o pico de fome é de 83% (artigo: 86%). Os painéis e, g e h, que tratam da poupança, são os mais bem reproduzidos.
- **As vilas são mais bem reproduzidas que as cidades.** Nas cidades, a fome dura mais do que no artigo, e o preço fica acima do publicado durante todo o período.
- **O choque chega cedo demais.** A renda cai 53% no primeiro dia, enquanto no artigo a queda leva cerca de quatro meses.
- **O preço cai antes de subir.** Nos dez primeiros dias, ele cai pela metade, porque a renda dos compradores diminui antes de a oferta encolher. Depois, dobra. No artigo, o preço fica estável por dois meses e sobe 60%.
- **A migração é o ponto mais fraco.** A saída das vilas tem pouco mais de um terço da magnitude publicada, e o retorno chega um ano mais tarde, com um quinto do tamanho.

A tabela a seguir apresenta as causas prováveis de cada diferença. "Conferido no código" indica que a regra foi lida no programa dos autores ([shelscape_2014.nlogo](../../netlogo/config_2014/shelscape_2014.nlogo)), e "hipótese", uma suspeita ainda não testada. Nenhuma das causas foi medida, isto é, testada com uma rodada com e outra sem a regra.

| Gráfico | Diferença em relação ao artigo | Causa provável | Certeza |
|---|---|---|---|
| Renda (11a) | Cai 53% no primeiro dia. No artigo, a queda leva cerca de quatro meses | O salário é pago por unidade produzida no dia (`agents-pay`). Quando a enchente reduz a produção, o salário cai no mesmo dia | A regra foi conferida no código. Que ela explique toda a diferença é hipótese |
| Preço (11c) | Cai pela metade em dez dias e depois dobra. No artigo, fica estável por dois meses e sobe 60% | O preço segue a procura dividida pela oferta (`markets-update-price`). A renda diminui antes de a oferta encolher, e a procura cai primeiro. Depois, com o mercado vazio, o preço sobe 0,01 a cada atualização, com limite apenas em 200 | As regras foram conferidas no código. O peso de cada uma é hipótese |
| População rural (11d) e migração (13) | Menos trabalhadores saem das vilas. O retorno chega um ano depois, com um quinto do tamanho | Apenas oito trabalhadores por dia reavaliam onde morar (`mig-per-tick`), e a escolha depende da diferença de renda entre as localidades. A tentativa 3 errava no sentido oposto, com saída excessiva | Hipótese |
| Fome (11f) | Nas cidades, dura mais do que no artigo nos anos 2 e 3 | Causa não identificada. O preço nas cidades fica acima do publicado durante todo o período, o que pode manter o consumo abaixo do mínimo | Hipótese |

Há, porém, uma ressalva. O M1 só funciona porque o código dos autores atende toda compra, mesmo com o mercado vazio. No primeiro ano da crise, 46% do alimento consumido não foi produzido por ninguém. A [tentativa 5](../05_m2_sem_alimento_criado/RELATORIO.md) mostra o que acontece quando isso é proibido.

A tabela a seguir reúne as próximas tentativas possíveis, ainda não testadas. Cada uma corresponderia a uma pasta nova, copiada de [`_modelo`](../_modelo), com uma única alteração.

| Ideia | Alteração | Gráfico que deve se aproximar do artigo |
|---|---|---|
| Salário pago pelas vendas | O salário passa a sair do que o proprietário vende, e não do que se produz no dia. A opção já existe: `wage_mode="revenue"` | Renda (11a) e queda inicial do preço (11c) |
| Mais trabalhadores reavaliando a migração | Aumentar `mig_per_tick`, hoje com 8 trabalhadores por dia | População rural (11d) e migração (13) |
| Alta do preço mais contida | Um passo menor ou um teto para o preço quando o mercado está vazio. Exige uma regra nova no motor | Preço (11c) |
| Queda apenas parcial da autoprodução | Hoje a autoprodução do proprietário cai 70%, junto com a capacidade. Testar uma queda menor | Consumo (11b) e fome (11f) |

A ideia de consumir a despensa antes da poupança já foi testada na [tentativa 6](../06_despensa_primeiro/RELATORIO.md).

## 7. Como reproduzir

```
python tentativas/04_m1_quatro_regras/rodar.py
python -m shelscape.comparar tentativas/04_m1_quatro_regras
```

O `rodar.py` exige o NetLogo 6.4.0 e leva cerca de nove minutos, com dez rodadas (sementes 100 a 109) de 3.600 dias. O `series.npz` desta pasta vem de rodadas feitas em 13 de dezembro de 2026. Em 14 de dezembro de 2026, o `rodar.py` foi executado de novo, em outro computador, e reproduziu as dez rodadas sem nenhuma diferença. O M1 também foi implementado em Python, que roda em dois minutos, na [tentativa 4b](../04b_m1_em_python/RELATORIO.md).
