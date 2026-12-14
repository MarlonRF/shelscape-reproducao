<!-- Gerado por `python -m shelscape.comparar` a partir de descricao.md e series.npz. Não edite este arquivo. -->
# Tentativa 6 — Gastar a despensa antes da poupança

## 1. O que é

No código dos autores, o trabalhador **não para de comprar** quando a enchente chega. Todo dia ele:

1. **compra** o maior valor entre 1 kg (o mínimo de um dia) e o que 90% da renda do dia paga;
2. **paga** com a renda do dia e, se ela não bastar, com a poupança;
3. **come** um décimo do que tem na despensa.

Ou seja: mesmo com a despensa cheia e a renda zerada, ele saca da poupança para comprar 1 kg por dia. A despensa quase não é usada como reserva.

O esperado seria o contrário: primeiro gastar a comida guardada em casa, e só depois mexer na poupança. Esta tentativa testa essa ordem. A compra mínima do dia deixa de ser "1 kg, sempre" e passa a ser "o que falta para a despensa voltar a dez dias de consumo mínimo". Com a despensa acima disso, a compra mínima é zero.

As três regras foram conferidas no programa dos autores ([shelscape_2014.nlogo](../../netlogo/config_2014/shelscape_2014.nlogo): `desired-wheat-demand`, `agents-buy` e `agents-consume`) e são as mesmas no [motor em Python](../../src/shelscape/motor.py).

## 2. O que muda em relação à tentativa de origem

| Regra ou parâmetro | Na tentativa de origem | Nesta tentativa | Por quê |
|---|---|---|---|
| Compra mínima de alimento por dia (`demand_floor_mode`) | 1 kg, sempre (`"1day"`) | O que falta para a despensa ter 10 kg; zero se já tem (`"target_replenish"`) | Gastar a despensa antes de sacar da poupança |

Nada mais muda. O que a renda do dia paga continua sendo comprado, como antes.

## 3. O que esperávamos

Escrito antes de rodar.

**Pouca mudança.** A despensa tem cerca de 16 kg antes da enchente, e a poupança equivale a 160 dias de renda. Só os 6 kg acima da meta de dez dias viram reserva de verdade: adiam o primeiro saque por poucos dias.

**Um efeito contrário é possível.** Com renda zero, a regra de origem estabiliza a despensa em 10 kg: entra 1 kg, sai um décimo, 1 kg. A regra nova estabiliza em 9,1 kg: come-se 0,91 kg por dia, um pouco abaixo do mínimo. Se isso acontecer com muita gente, a contagem de pessoas com fome sobe em vez de cair.

A mesma regra já tinha sido testada com três rodadas sobre o código de 2017 puro, na busca da [tentativa 4](../04_m1_quatro_regras/busca_das_regras.md) (linha "Piso de demanda por reposição do estoque"), e ficou dentro da variação entre rodadas.

Se a ideia estivesse certa, veríamos a poupança (Fig. 11h) e o consumo pago com poupança (Fig. 11e) reagirem mais tarde, e o consumo (Fig. 11b) cair mais devagar.

## 4. Resultado

**Erro médio: 8,4% da altura dos gráficos.** Zero seria igual ao artigo; 22,3% é o erro de quem finge que a enchente não aconteceu. A tentativa de origem (4b · M1 em Python) teve 9,7%.

Nos gráficos, a linha laranja é o artigo e a azul é a média das rodadas desta tentativa. A faixa azul clara vai da menor à maior rodada.

### Figura 11 do artigo: médias de todos os trabalhadores

![Figura 11 do artigo: médias de todos os trabalhadores](figuras/fig11.png)

### Figura 11 do artigo: vilas e cidades em separado

![Figura 11 do artigo: vilas e cidades em separado](figuras/fig11_vilas_cidades.png)

### Figura 12 do artigo: renda e consumo em cinco faixas de renda

![Figura 12 do artigo: renda e consumo em cinco faixas de renda](figuras/fig12.png)

### Figura 13 do artigo: pessoas migrando, por direção

![Figura 13 do artigo: pessoas migrando, por direção](figuras/fig13.png)

### Erro médio em cada gráfico do artigo

A primeira coluna de números é o erro desta tentativa na unidade do próprio gráfico. As outras estão em % da altura do eixo, para que gráficos diferentes possam ser comparados. Quanto menor, mais perto do artigo.

O erro médio geral é a última linha: a média das três linhas de figura acima dela. A regra, com um exemplo de conta, está em [como comparamos](../../docs/como_comparamos.md).

| Gráfico do artigo | Esta tentativa, na unidade do gráfico | Sem enchente (régua) | Origem: 4b · M1 em Python | Esta tentativa |
|---|---:|---:|---:|---:|
| Fig. 11a · Renda | 0,023 dólar por dia | 38,7 | 12,1 | 11,7 |
| Fig. 11b · Consumo de alimento | 196 kcal por dia | 49,7 | 13,5 | 13,1 |
| Fig. 11c · Preço do alimento | 0,042 dólar por kg | 25,7 | 21,2 | 21,1 |
| Fig. 11d · População rural | 6,1 pontos | 37,5 | 15,7 | 15,4 |
| Fig. 11e · Consumo pago com poupança | 3,4 pontos | 22,2 | 5,6 | 5,7 |
| Fig. 11f · Trabalhadores com fome | 8,1 pontos | 27,6 | 13,3 | 8,1 |
| Fig. 11g · Renda poupada | 0,89 pontos | 44,0 | 12,3 | 11,1 |
| Fig. 11h · Poupança acumulada | 1,9 dólares | 52,9 | 4,2 | 3,9 |
| Fig. 12a · Renda por faixa | 0,029 dólar por dia | 21,6 | 9,9 | 7,1 |
| Fig. 12b · Consumo por faixa | 275 kcal por dia | 21,7 | 9,4 | 6,9 |
| Fig. 13 · Migração | 0,28 pontos | 7,9 | 7,1 | 7,1 |
| Figura 11 (média dos painéis medidos) | — | 37,3 | 12,2 | 11,2 |
| Figura 12 (média dos painéis medidos) | — | 21,7 | 9,6 | 7,0 |
| Figura 13 (1 painel) | — | 7,9 | 7,1 | 7,1 |
| **Erro médio geral (média das três figuras)** | — | 22,3 | 9,7 | 8,4 |

## 5. Marcos da crise

| Indicador | Artigo de 2014 | Origem: 4b · M1 em Python | Esta tentativa |
|---|---:|---:|---:|
| Consumo antes, kcal por dia | 2.603 | 2.781 | 2.781 |
| Pessoas com fome antes, % | 4,1 | 0,3 | 0,3 |
| População rural antes, % | 75,1 | 74,9 | 75,0 |
| Poupança antes, em dias de renda | 166,5 | 160,9 | 161,5 |
| Renda poupada antes, % | 7,4 | 7,5 | 7,5 |
| Dias até o consumo médio ficar abaixo de 1.730 kcal | 139 | 95 | 98 |
| Dias até a poupança cair a um décimo | 383 | 377 | 389 |
| Consumo mínimo, kcal por dia | 919 | 1.063 | 1.056 |
| Dia do consumo mínimo | 420 | 385 | 382 |
| Pico de pessoas com fome, % | 86,1 | 85,3 | 81,0 |
| Dia do pico de fome | 480 | 499 | 498 |
| Fome média em 3,08 anos, % | 32,0 | 42,4 | 32,8 |
| Queda máxima da renda, % | 58,8 | 52,8 | 52,8 |
| Alta máxima do preço, % | 60,1 | 102,5 | 104,4 |
| População rural mínima, % | 43,9 | 53,4 | 54,1 |
| Pico de migração, % | 4,0 | 3,1 | 2,9 |
| Migração média em 3,08 anos, % | 0,9 | 0,3 | 0,3 |


## 6. O que melhorou e o que continuou errado

**Melhorou, ao contrário do que esperávamos. Mas o ganho está quase todo na contagem de quem passa fome, e não no que as pessoas comem.**

- **O erro médio cai de 9,7% para 8,4%.** As dez rodadas usam as mesmas sementes da tentativa de origem, e o erro cai nas dez, entre 0,2 e 2,1 pontos.
- **A fome fica mais perto do artigo.** O erro do painel 11f cai de 13,3 para 8,1 pontos. No primeiro ano, 13% dos trabalhadores estão com fome (artigo: 13%; origem: 27%). Nas cidades, 12% (artigo: 12%; origem: 38%).
- **A faixa de renda mais alta também melhora** (Fig. 12). O consumo do quinto mais rico fica em 3.635 kcal (artigo: 3.092; origem: 4.167).
- **O que as pessoas comem quase não muda.** O consumo médio difere em cerca de 1% ou menos da origem nas sete datas conferidas, do dia 30 ao dia 1.000. A poupança cai a um décimo 12 dias mais tarde. Nessa parte, a previsão de "pouca mudança" se confirmou.
- **Renda, preço e migração continuam como na origem.** A renda cai no primeiro dia, o preço dobra e sai pouca gente das vilas.
- **Nas cidades, a fome ainda dura demais.** Depois de dois anos, 48% contra 24% no artigo (origem: 64%).

**Por quê.**

| Gráfico | O que muda | Por quê | Certeza |
|---|---|---|---|
| Fome (11f) | Menos gente contada com fome, com o mesmo consumo médio | No meio do primeiro ano, o consumo médio fica em torno de 1.720 kcal, colado no corte de 1.730 kcal. Com tanta gente em cima da linha, ficar um fio acima ou um fio abaixo muda a contagem. A regra nova muda de que lado da linha cada trabalhador fica | O resultado foi medido: dez rodadas, mesmas sementes. A explicação é hipótese |
| Renda e consumo da faixa mais rica (12) | Ficam mais baixos, mais perto do artigo | Não sabemos | — |

**Como ler o 8,4%.** A mesma fragilidade da contagem faz o M1 dar 8,8% no NetLogo ([tentativa 4](../04_m1_quatro_regras/RELATORIO.md)) e 9,7% em Python ([tentativa 4b](../04b_m1_em_python/RELATORIO.md)), com as mesmas regras. Por isso 8,4% não prova que esta tentativa é melhor que a 4. Prova que, em Python e com as mesmas sementes, esta regra aproxima a contagem da fome da do artigo.

**O que aprendemos.** A ordem "despensa primeiro, poupança depois" muda pouco o que se come, porque a despensa é pequena perto da poupança. E o painel da fome é frágil: o modelo estaciona muita gente exatamente no consumo mínimo, e a contagem depende de detalhes da regra de compra.

**Próximas perguntas, sem teste.** O ganho se mantém no NetLogo? O interruptor existe lá (`demand-floor-mode`). E a fome contada com uma folga (por exemplo, abaixo de 1.700 kcal) contaria a mesma história nas tentativas 4, 4b e 6?

## 7. Como reproduzir

```
python tentativas/06_despensa_primeiro/rodar.py
python -m shelscape.comparar tentativas/06_despensa_primeiro
```

Dez rodadas (sementes 100 a 109), cerca de dois minutos. Não foi rodada no NetLogo, só no motor em Python.
