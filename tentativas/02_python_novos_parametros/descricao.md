<!-- nome: 2 · Python, novos parâmetros -->
<!-- origem: 01_python_texto_do_artigo -->
# Tentativa 2: Python com outros parâmetros iniciais

## 1. Descrição

Esta tentativa é um segundo programa em Python, no notebook [modelo_naqvi_rehm_2014.ipynb](modelo_naqvi_rehm_2014.ipynb). Os princípios são os mesmos da tentativa 1, isto é, as equações do artigo e um mercado que só vende o que existe. Mudam as escolhas de partida.

## 2. Alterações em relação à tentativa de origem

| Escolha | Tentativa 1 | Tentativa 2 | Justificativa |
|---|---|---|---|
| Produção máxima por proprietário | 8 kg, com a unidade reinterpretada | 45 kg | Permitir que a produção alimente a população sem alterar a unidade |
| Uso da poupança | Sem limite | No máximo 1/360 do saldo por dia | Evitar que a poupança se esgote em dez dias |
| Trabalhadores que reavaliam onde morar, por dia | 10% | 5% | Reduzir a migração |
| Período anterior à enchente | 6 anos | 2 anos | Escolha de partida |

## 3. Resultado esperado

Esperava-se que o fracasso da tentativa 1 fosse uma questão de calibração: com mais produção e a poupança gasta aos poucos, a crise chegaria lentamente, como no artigo.

<!-- resultados -->

## 6. Análise dos resultados

Os novos parâmetros aproximam alguns valores do artigo, mas não corrigem o calendário da crise.

- **O preço melhora muito.** A alta máxima cai para 108%, contra 60% no artigo.
- **O consumo mínimo se aproxima do publicado.** O menor valor é de 828 kcal, perto das 919 kcal do artigo.
- **A fome continua imediata.** O consumo cruza o mínimo no dia 5, e a fome atinge 100% no dia 10.
- **A poupança quase não é usada.** Com o limite de saque, o saldo só cai a 31% do inicial. No artigo, ele praticamente se esgota.

Conclui-se que a troca de parâmetros corrige magnitudes, mas não o calendário. Sendo assim, o problema está nas regras. Uma comparação posterior com o código dos autores mostrou quatro regras diferentes, apresentadas na tabela a seguir.

| Regra | Nas tentativas 1 e 2 | No código dos autores |
|---|---|---|
| Falta de alimento | Cada comprador recebe só uma parte do que pediu | A compra é sempre atendida. A falta age apenas pelo preço |
| Poupança | Limitada, ou gasta de uma vez | Usada sem limite para pagar o mínimo de 1 kg por dia |
| Mercado | Vende o que chega no dia | Guarda estoque e libera 80% por dia |
| Preço | Varia bruscamente com a relação entre procura e oferta | Ajusta-se aos poucos, um quarto da diferença por vez |

As quatro diferenças foram conferidas no código. Que elas sejam a causa do calendário incorreto é hipótese, testada na tentativa seguinte.

A próxima pergunta é se o código dos autores reproduz o artigo, o que é examinado na [tentativa 3](../03_netlogo_2017_calibrado/RELATORIO.md).

## 7. Como reproduzir

```
python tentativas/02_python_novos_parametros/rodar.py
python -m shelscape.comparar tentativas/02_python_novos_parametros
```

O `rodar.py` executa as funções do notebook sem alterá-las, com dez rodadas (sementes 0 a 9). Esta tentativa não registrou a renda por faixa nem o preço por localidade; por isso, esses painéis aparecem como "não medido". As faixas de consumo da Figura 12 são grupos fixos, formados pela renda na véspera da enchente. A Figura 13 mostra quem se mudou no dia, em média móvel de 15 dias.
