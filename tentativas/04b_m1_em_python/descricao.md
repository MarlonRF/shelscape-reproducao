<!-- nome: 4b · M1 em Python -->
<!-- origem: 04_m1_quatro_regras -->
# Tentativa 4b — M1 reescrito em Python

## 1. O que é

O mesmo modelo da tentativa 4, com as mesmas regras e os mesmos parâmetros, reescrito em Python ([motor.py](../../src/shelscape/motor.py)). Não é uma ideia nova: é a **base de comparação** para quem for testar mudanças em Python, que roda em dois minutos e não precisa do NetLogo.

## 2. O que muda em relação à tentativa de origem

| Ponto | Na tentativa 4 | Nesta tentativa | Por quê |
|---|---|---|---|
| Linguagem | NetLogo | Python | Rodar rápido e sem instalar o NetLogo |
| Regras e parâmetros | M1 | Os mesmos | É uma reescrita, não uma mudança |

## 3. O que esperávamos

Os mesmos resultados da tentativa 4, a menos das diferenças de sorteio entre os dois programas.

<!-- resultados -->

## 6. O que melhorou e o que continuou errado

**Quase igual à tentativa 4, com uma diferença na contagem da fome.**

- **Consumo, renda, preço, poupança e migração coincidem.** O consumo mínimo é de 1.063 kcal, contra 1.061 no NetLogo.
- **A fome média sai mais alta** (42% contra 37% em três anos), e por isso o erro médio é 9,7% e não 8,8%. O consumo médio é quase o mesmo nos dois programas; o que muda é quantas pessoas ficam logo abaixo ou logo acima de 1.730 kcal. Muitos trabalhadores ficam a menos de 1 kcal do corte, e a contagem de "com fome" é sensível a isso.

**O que isso significa para tentativas novas.** Uma mudança testada em Python deve ser comparada com esta tentativa, e não com a 4. Comparar com a 4 misturaria o efeito da mudança com o da troca de programa.

## 7. Como reproduzir

```
python tentativas/04b_m1_em_python/rodar.py
python -m shelscape.comparar tentativas/04b_m1_em_python
```

Dez rodadas (sementes 100 a 109), cerca de dois minutos.
