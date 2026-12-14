<!-- Gerado por `python -m shelscape.comparar` a partir de descricao.md e series.npz. Não edite este arquivo. -->
# Tentativa 1 — Python seguindo o texto do artigo

## 1. O que é

Um programa em Python escrito só a partir das 23 equações e das tabelas do artigo, sem nenhum código dos autores. Está no notebook [naqvi_rehm_2014_shelscape.ipynb](naqvi_rehm_2014_shelscape.ipynb). As escolhas e críticas registradas na época estão em [criticas_e_achados.md](criticas_e_achados.md).

## 2. O que muda em relação à tentativa de origem

É a primeira tentativa: o ponto de partida é o texto do artigo. Onde o texto é omisso ou não fecha ([inconsistências](../../docs/inconsistencias_artigo_2014.md)), o programa faz 16 escolhas declaradas. As que mais pesam:

| Ponto | O que o artigo diz | O que esta tentativa faz |
|---|---|---|
| Falta de alimento no mercado | Não diz o que acontece | Mercado fechado: só se compra o que foi produzido. Na falta, cada comprador leva uma parte do que pediu |
| Produção por proprietário | 8 kg por dia, que não alimentam a população | Mantém os 8 e reinterpreta a unidade de alimento (uma unidade vale cerca de 5,8 kg) |
| Uso da poupança | A poupança paga o consumo mínimo | Sem limite de saque |
| Pessoas que reavaliam onde morar | Não diz quantas por dia | 10% dos trabalhadores por dia |
| Período antes da enchente | Não diz | 6 anos |

## 3. O que esperávamos

Que as equações do artigo, seguidas ao pé da letra, bastassem para refazer as Figuras 11, 12 e 13.

## 4. Resultado

**Erro médio: 19,1% da altura dos gráficos.** Zero seria igual ao artigo; 22,3% é o erro de quem finge que a enchente não aconteceu.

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

| Gráfico do artigo | Esta tentativa, na unidade do gráfico | Sem enchente (régua) | Esta tentativa |
|---|---:|---:|---:|
| Fig. 11a · Renda | 0,035 dólar por dia | 38,7 | 17,4 |
| Fig. 11b · Consumo de alimento | 555 kcal por dia | 49,7 | 37,0 |
| Fig. 11c · Preço do alimento | 0,112 dólar por kg | 25,7 | 56,2 |
| Fig. 11d · População rural | 6,2 pontos | 37,5 | 15,5 |
| Fig. 11e · Consumo pago com poupança | — | 22,2 | — |
| Fig. 11f · Trabalhadores com fome | 39,6 pontos | 27,6 | 39,6 |
| Fig. 11g · Renda poupada | 2,09 pontos | 44,0 | 26,1 |
| Fig. 11h · Poupança acumulada | 9,9 dólares | 52,9 | 19,8 |
| Fig. 12a · Renda por faixa | 0,057 dólar por dia | 21,6 | 14,3 |
| Fig. 12b · Consumo por faixa | 785 kcal por dia | 21,7 | 19,6 |
| Fig. 13 · Migração | 0,40 pontos | 7,9 | 10,1 |
| Figura 11 (média dos painéis medidos) | — | 37,3 | 30,2 |
| Figura 12 (média dos painéis medidos) | — | 21,7 | 17,0 |
| Figura 13 (1 painel) | — | 7,9 | 10,1 |
| **Erro médio geral (média das três figuras)** | — | 22,3 | 19,1 |

## 5. Marcos da crise

| Indicador | Artigo de 2014 | Esta tentativa |
|---|---:|---:|
| Consumo antes, kcal por dia | 2.603 | 2.629 |
| Pessoas com fome antes, % | 4,1 | 0,0 |
| População rural antes, % | 75,1 | 75,5 |
| Poupança antes, em dias de renda | 166,5 | 106,8 |
| Renda poupada antes, % | 7,4 | 5,0 |
| Dias até o consumo médio ficar abaixo de 1.730 kcal | 139 | 5 |
| Dias até a poupança cair a um décimo | 383 | 10 |
| Consumo mínimo, kcal por dia | 919 | 602 |
| Dia do consumo mínimo | 420 | 135 |
| Pico de pessoas com fome, % | 86,1 | 100,0 |
| Dia do pico de fome | 480 | 19 |
| Fome média em 3,08 anos, % | 32,0 | 49,6 |
| Queda máxima da renda, % | 58,8 | 52,5 |
| Alta máxima do preço, % | 60,1 | 49.400,7 |
| População rural mínima, % | 43,9 | 41,8 |
| Pico de migração, % | 4,0 | 4,5 |
| Migração média em 3,08 anos, % | 0,9 | 1,3 |


## 6. O que melhorou e o que continuou errado

**Fracassa.** Tudo o que no artigo leva meses aqui acontece em dias.

- **A fome é imediata.** O consumo médio cai abaixo de 1.730 kcal no dia 5. No artigo, isso leva perto de 140 dias. A fome chega a 100% no dia 19; no artigo, o pico é de 86% no dia 480.
- **O preço explode.** Na primeira semana ele passa de 300 vezes o normal. O artigo mostra alta de 60%.
- **A poupança some em dez dias.** No artigo, ela dura um ano.
- **A saída das vilas é o que mais se aproxima.** A população rural chega a 42%, perto dos 44% do artigo, mas em um mês, e não em quatro.

**O que aprendemos.** Quando o alimento é conservado, todos disputam ao mesmo tempo o pouco que resta. A poupança passa para os proprietários em duas semanas e não compra mais comida, porque a comida não existe. Os seis meses de consumo no mínimo que o artigo mostra exigem alimento que o texto não explica. A disputa e a troca de mãos da poupança foram medidas nestas rodadas. A conclusão sobre o artigo é hipótese.

**Próxima pergunta.** Outros parâmetros iniciais resolvem? É a [tentativa 2](../02_python_novos_parametros/RELATORIO.md).

## 7. Como reproduzir

```
python tentativas/01_python_texto_do_artigo/rodar.py
python -m shelscape.comparar tentativas/01_python_texto_do_artigo
```

`rodar.py` executa o código do notebook sem alterá-lo: dez rodadas (sementes 0 a 9), cenário-base com enchente de 70%. Duas diferenças de medida em relação ao artigo: as cinco faixas da Figura 12 são grupos fixos, formados pela poupança de cada pessoa antes da enchente; e a mudança de localidade é instantânea, então a Figura 13 mostra quem se mudou no dia, em média móvel de 15 dias.
