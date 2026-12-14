<!-- nome: 1 · Python, texto do artigo -->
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

<!-- resultados -->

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
