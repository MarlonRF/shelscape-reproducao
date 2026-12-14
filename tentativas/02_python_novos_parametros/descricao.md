<!-- nome: 2 · Python, novos parâmetros -->
<!-- origem: 01_python_texto_do_artigo -->
# Tentativa 2 — Python com outros parâmetros iniciais

## 1. O que é

Um segundo programa em Python, no notebook [modelo_naqvi_rehm_2014.ipynb](modelo_naqvi_rehm_2014.ipynb). As ideias são as mesmas da tentativa 1 (equações do artigo, mercado que só vende o que existe). Mudam as escolhas de partida.

## 2. O que muda em relação à tentativa de origem

| Escolha | Tentativa 1 | Tentativa 2 | Por quê |
|---|---|---|---|
| Produção máxima por proprietário | 8 kg, com a unidade reinterpretada | 45 kg | Para a produção alimentar a população sem mexer na unidade |
| Uso da poupança | Sem limite | No máximo 1/360 do saldo por dia | Para a poupança não acabar em dez dias |
| Pessoas que reavaliam onde morar, por dia | 10% | 5% | Para frear a migração |
| Período antes da enchente | 6 anos | 2 anos | Escolha de partida |

## 3. O que esperávamos

Que o fracasso da tentativa 1 fosse questão de calibragem: com mais produção e a poupança gasta aos poucos, a crise chegaria devagar, como no artigo.

<!-- resultados -->

## 6. O que melhorou e o que continuou errado

**Ajuda, mas não resolve.**

- **O preço melhora muito.** A alta máxima cai para 108%, contra 60% no artigo.
- **O fundo do consumo se aproxima.** O mínimo é de 828 kcal, perto das 919 do artigo.
- **A fome continua imediata.** O consumo cruza o mínimo no dia 5 e a fome chega a 100% no dia 10.
- **A poupança quase não é usada.** Com o limite de saque, o saldo só cai a 31% do inicial. No artigo, ele praticamente zera.

**O que aprendemos.** Trocar parâmetros corrige tamanhos, não o calendário. O problema é de regra. Uma comparação posterior com o código dos autores mostrou quatro regras diferentes:

| Regra | Nas tentativas 1 e 2 | No código dos autores |
|---|---|---|
| Quando falta alimento | Cada comprador leva só uma parte do que pediu | A compra é sempre atendida. A falta age apenas pelo preço |
| Poupança | Limitada, ou gasta de uma vez | Usada sem limite para pagar o mínimo de 1 kg por dia |
| Mercado | Vende o que chega no dia | Guarda estoque e libera 80% por dia |
| Preço | Salta com a relação entre procura e oferta | Ajusta-se aos poucos, um quarto da diferença por vez |

As quatro diferenças foram conferidas no código. Que sejam elas a causa do calendário errado é hipótese, testada na tentativa 3.

**Próxima pergunta.** O código dos autores refaz o artigo? É a [tentativa 3](../03_netlogo_2017_calibrado/RELATORIO.md).

## 7. Como reproduzir

```
python tentativas/02_python_novos_parametros/rodar.py
python -m shelscape.comparar tentativas/02_python_novos_parametros
```

`rodar.py` executa as funções do notebook sem alterá-lo: dez rodadas (sementes 0 a 9). Esta tentativa não registrou a renda por faixa nem o preço por local; esses painéis aparecem como "não medido". As faixas de consumo da Figura 12 são grupos fixos, formados pela renda na véspera da enchente. A Figura 13 mostra quem se mudou no dia, em média móvel de 15 dias.
