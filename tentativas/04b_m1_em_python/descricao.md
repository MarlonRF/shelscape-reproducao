<!-- nome: 4b · M1 em Python -->
<!-- origem: 04_m1_quatro_regras -->
# Tentativa 4b: M1 reescrito em Python

## 1. Descrição

Esta tentativa reescreve em Python ([motor.py](../../src/shelscape/motor.py)) o modelo da tentativa 4, com as mesmas regras e os mesmos parâmetros. Não se trata de uma hipótese nova, mas da **base de comparação** para quem testar alterações em Python, que roda em dois minutos e não exige o NetLogo.

## 2. Alterações em relação à tentativa de origem

| Aspecto | Na tentativa 4 | Nesta tentativa | Justificativa |
|---|---|---|---|
| Linguagem | NetLogo | Python | Rodar mais rápido e sem instalar o NetLogo |
| Regras e parâmetros | M1 | Os mesmos | Reescrita, sem alteração do modelo |

## 3. Resultado esperado

Esperavam-se os mesmos resultados da tentativa 4, a menos das diferenças de sorteio entre os dois programas.

<!-- resultados -->

## 6. Análise dos resultados

Os resultados são quase iguais aos da tentativa 4, com uma diferença na contagem da fome.

- **Consumo, renda, preço, poupança e migração coincidem.** O consumo mínimo é de 1.063 kcal, contra 1.061 kcal no NetLogo.
- **A fome média é mais alta** (42% contra 37% em três anos) e, por isso, o erro médio é de 9,7%, e não de 8,8%. O consumo médio é quase o mesmo nos dois programas; o que muda é quantos trabalhadores ficam logo abaixo ou logo acima de 1.730 kcal. Muitos ficam a menos de 1 kcal do limite, e a contagem de trabalhadores com fome é sensível a isso.

Sendo assim, uma alteração testada em Python deve ser comparada com esta tentativa, e não com a 4. Caso contrário, o efeito da alteração se misturaria com o da troca de programa.

## 7. Como reproduzir

```
python tentativas/04b_m1_em_python/rodar.py
python -m shelscape.comparar tentativas/04b_m1_em_python
```

Dez rodadas (sementes 100 a 109), em cerca de dois minutos.
