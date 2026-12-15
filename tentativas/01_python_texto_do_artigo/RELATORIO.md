<!-- Gerado por `python -m shelscape.comparar` a partir de descricao.md e series.npz. Não edite este arquivo. -->
# Tentativa 1: Python a partir do texto do artigo

## 1. Descrição

Esta tentativa implementa o modelo em Python apenas a partir das 23 equações e das tabelas do artigo, sem nenhum código dos autores. O programa está no notebook [naqvi_rehm_2014_shelscape.ipynb](naqvi_rehm_2014_shelscape.ipynb), e as escolhas e críticas registradas durante a implementação estão em [criticas_e_achados.md](criticas_e_achados.md).

## 2. Alterações em relação à tentativa de origem

Por ser a primeira tentativa, o ponto de partida é o texto do artigo. Onde o texto é omisso ou inconsistente ([análise do artigo](../../docs/inconsistencias_artigo_2014.md)), o programa adota 16 escolhas declaradas. A tabela a seguir apresenta as de maior peso.

| Aspecto | O que o artigo informa | O que esta tentativa adota |
|---|---|---|
| Falta de alimento no mercado | Não informa o que acontece | Mercado fechado: só se compra o que foi produzido. Na falta, cada comprador recebe uma parte do que pediu |
| Produção por proprietário | 8 kg por dia, insuficientes para alimentar a população | Mantém os 8 kg e reinterpreta a unidade de alimento (uma unidade equivale a cerca de 5,8 kg) |
| Uso da poupança | A poupança paga o consumo mínimo | Sem limite de saque |
| Trabalhadores que reavaliam onde morar | Não informa quantos por dia | 10% dos trabalhadores por dia |
| Período anterior à enchente | Não informa | 6 anos |

## 3. Resultado esperado

Esperava-se que as equações do artigo, seguidas à risca, fossem suficientes para reproduzir as Figuras 11, 12 e 13.

## 4. Resultados

**Erro médio: 19,1% da altura dos gráficos.** O valor 0 corresponderia a uma cópia perfeita do artigo. A régua, uma linha reta no nível anterior à enchente, tem erro de 22,3%.

Nos gráficos a seguir, a linha laranja representa o artigo, e a azul, a média das rodadas desta tentativa. A faixa azul clara vai da menor à maior rodada.

### Figura 11 do artigo: médias de todos os trabalhadores

![Figura 11 do artigo: médias de todos os trabalhadores](figuras/fig11.png)

### Figura 11 do artigo: vilas e cidades em separado

![Figura 11 do artigo: vilas e cidades em separado](figuras/fig11_vilas_cidades.png)

### Figura 12 do artigo: renda e consumo em cinco faixas de renda

![Figura 12 do artigo: renda e consumo em cinco faixas de renda](figuras/fig12.png)

### Figura 13 do artigo: pessoas migrando, por direção

![Figura 13 do artigo: pessoas migrando, por direção](figuras/fig13.png)

### Erro médio em cada gráfico do artigo

A tabela a seguir apresenta o erro em cada painel. A primeira coluna numérica traz o erro desta tentativa na unidade do próprio gráfico; as demais, em porcentagem da altura do eixo, o que permite comparar gráficos diferentes. Quanto menor o valor, mais próxima a curva do artigo.

O erro médio geral, na última linha, é a média das três linhas de figura acima dela. O cálculo, com um exemplo, está em [como comparamos](../../docs/como_comparamos.md).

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


## 6. Análise dos resultados

A tentativa não reproduz o artigo: tudo o que no artigo leva meses ocorre, nesta simulação, em poucos dias.

- **A fome é imediata.** O consumo médio cai abaixo de 1.730 kcal no dia 5, enquanto no artigo isso leva cerca de 140 dias. A fome atinge 100% dos trabalhadores no dia 19; no artigo, o pico é de 86%, no dia 480.
- **O preço dispara.** Na primeira semana, ultrapassa 300 vezes o valor anterior à enchente, ao passo que o artigo mostra alta de 60%.
- **A poupança se esgota em dez dias.** No artigo, ela dura cerca de um ano.
- **A saída das vilas é o resultado mais próximo.** A população rural chega a 42%, perto dos 44% do artigo, mas em um mês, e não em quatro.

Observa-se que, quando o alimento é conservado, todos os trabalhadores disputam ao mesmo tempo o pouco que resta. A poupança passa para os proprietários em duas semanas e deixa de comprar alimento, porque não há alimento disponível. Sendo assim, os seis meses de consumo próximo do mínimo mostrados pelo artigo exigem uma entrada de alimento que o texto não explica. A disputa e a transferência da poupança foram medidas nestas rodadas; a conclusão sobre o artigo é hipótese.

A próxima pergunta é se outros parâmetros iniciais resolvem o problema, o que é examinado na [tentativa 2](../02_python_novos_parametros/RELATORIO.md).

## 7. Como reproduzir

```
python tentativas/01_python_texto_do_artigo/rodar.py
python -m shelscape.comparar tentativas/01_python_texto_do_artigo
```

O `rodar.py` executa o código do notebook sem alterá-lo, com dez rodadas (sementes 0 a 9) do cenário-base com enchente de 70%. Há duas diferenças de medida em relação ao artigo. As cinco faixas da Figura 12 são grupos fixos, formados pela poupança de cada trabalhador antes da enchente. Além disso, a mudança de localidade é instantânea; por isso, a Figura 13 mostra quem se mudou no dia, em média móvel de 15 dias.
