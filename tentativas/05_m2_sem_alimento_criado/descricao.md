<!-- nome: 5 · M2 -->
<!-- origem: 04b_m1_em_python -->
# Tentativa 5 — M2: e se o alimento não pudesse ser criado?

## 1. O que é

M2 não tenta chegar mais perto do artigo. É o teste que mostra **de onde vem o acerto de M1**.

No código de 2017, um mercado pode vender mais do que recebeu e um produtor pode vender mais do que tem. A conta do alimento em M1:

![Produção, consumo com e sem origem em M1 e exportações em M1 e M2](anexo/trigo.png)

| Alimento em M1, mil kg por dia | Antes | Ano 1 | Ano 2 | Ano 3 | Ano 4 |
|---|---:|---:|---:|---:|---:|
| Produção | 2,61 | 0,79 | 1,24 | 2,15 | 2,61 |
| Exportação | 0,77 | 0,01 | 0,21 | 0,55 | 0,77 |
| Consumo | 2,16 | 1,51 | 1,34 | 1,88 | 2,16 |
| Alimento sem origem | 0,32 | 0,70 | 0,32 | 0,30 | 0,32 |
| Alimento sem origem em relação ao consumo | 15% | **46%** | 24% | 16% | 15% |

No primeiro ano da crise, quase metade do que se come não foi produzido nem saiu de estoque. M2 é o M1 em Python ([tentativa 4b](../04b_m1_em_python/RELATORIO.md)) com essa criação de alimento proibida.

## 2. O que muda em relação à tentativa de origem

| Regra | Em M1 (tentativa 4b) | Em M2 |
|---|---|---|
| Venda do produtor | Pode vender mais do que tem | Só vende o que tem em estoque (`fix_sell_cap`) |
| Compra no mercado | Sempre atendida | Limitada ao que há no mercado; na falta, é repartida (`fix_buy_ration`) |
| Débito da compra | Valor pago | Valor pago, igual a M1 (`fix_buy_debit`) |

## 3. O que esperávamos

Saber se a sequência do artigo (meses de consumo no mínimo, fome só depois) sobrevive quando só se come o que foi produzido.

<!-- resultados -->

## 6. O que melhorou e o que continuou errado

**Desaba, e já antes da enchente.**

- **A economia parte em crise.** Antes da enchente, o consumo médio é de 1.558 kcal e 48% dos trabalhadores estão abaixo do mínimo. No artigo, são 2.603 kcal e 4%.
- **O alimento não chega às cidades.** Antes da enchente, quem mora nas vilas consome 2.034 kcal. Nas cidades, 102 kcal: todos passam fome. Em M1, as cidades só comem porque a compra é atendida com o mercado vazio.
- **A enchente leva a fome a 100%.** O consumo cai a 413 kcal.
- **O dinheiro sobra.** Os trabalhadores não conseguem gastar o que ganham, e os painéis de poupança saem do quadro.
- **Renda e população rural ficam parecidas com o artigo.** Essas duas dependem pouco de quanto alimento chega ao mercado.

A fome de M2 antes da enchente não vem de falta de produção, que é a mesma de M1. O preço não reage aos pedidos sem atendimento, e o alimento que não vai aos mercados locais é exportado: as exportações sobem de 0,77 para 1,26 mil kg por dia. Esses números foram medidos nas rodadas.

**Com e sem enchente.** As mesmas rodadas, repetidas sem o choque:

![Consumo e fome em M1 e M2, com e sem enchente](anexo/com_sem_enchente.png)

| Em quatro anos | M1 sem enchente | M1 com enchente | M2 sem enchente | M2 com enchente |
|---|---:|---:|---:|---:|
| Consumo, kcal por dia | 2.781 | 2.051 | 1.558 | 1.041 |
| Com fome, % | 0,3 | 33,6 | 48,5 | 74,2 |

**O que aprendemos.** As duas tentativas que conservam o alimento (1 e 5) não reproduzem o artigo. As duas que o reproduzem (3 e 4) criam alimento. O mais provável é que os gráficos de 2014 tenham saído de um código com a mesma regra de compra. É hipótese: não há como provar, porque esse código não é público.

**O que M2 não mostra.** M2 não foi calibrado e mantém a regra de exportação do código de 2017. Ele prova que o abastecimento precisa ser refeito. Não mede como seria a crise num modelo coerente.

**Próxima pergunta.** Mudar a regra de exportação, para só sair da região o que sobrar depois de atendida a procura local, e calibrar de novo.

## 7. Como reproduzir

```
python tentativas/05_m2_sem_alimento_criado/rodar.py
python -m shelscape.comparar tentativas/05_m2_sem_alimento_criado
```

`rodar.py` usa o motor em Python e leva cerca de dois minutos: dez rodadas (sementes 100 a 109). As duas figuras desta página que não são as do artigo (conta do alimento; com e sem enchente) vêm do material de trabalho original e não são refeitas pelos comandos deste repositório.
