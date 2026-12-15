<!-- nome: 1 · Python, texto do artigo -->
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

<!-- resultados -->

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
