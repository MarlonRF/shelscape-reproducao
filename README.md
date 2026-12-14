# Dá para reproduzir o estudo da enchente de Naqvi e Rehm (2014)?

Este repositório registra as tentativas de refazer os resultados do artigo "A multi-agent model of a low income economy: simulating the distributional effects of natural disasters" (Naqvi e Rehm, 2014). O artigo simula uma economia com nove vilas e três cidades. Uma enchente corta 70% da produção de alimento das vilas, e o artigo mostra o que acontece com renda, preço, consumo, poupança, fome e migração nos três anos seguintes.

O artigo tem [inconsistências](docs/inconsistencias_artigo_2014.md) e não publica o código. Por isso a reprodução foi feita por tentativas. **Cada tentativa é uma pasta no mesmo formato**, com o seu código ou configuração e um relatório que a compara, gráfico por gráfico, com o artigo.

## Resposta curta

**Conseguimos refazer boa parte dos gráficos, mas só com um código que vende alimento que não existe.**

| Tentativa | O que é | Nota | Resultado |
|---|---|---:|---|
| [1 · Python, texto do artigo](tentativas/01_python_texto_do_artigo/RELATORIO.md) | Programa escrito a partir das equações do artigo | 19,1 | Fracassa. A fome chega em 5 dias, e não em 5 meses |
| [2 · Python, novos parâmetros](tentativas/02_python_novos_parametros/RELATORIO.md) | O mesmo tipo de programa, com outros parâmetros iniciais | 15,9 | Melhora o preço. A fome continua chegando em 5 dias |
| [3 · NetLogo de 2017 calibrado](tentativas/03_netlogo_2017_calibrado/RELATORIO.md) | O código dos autores publicado em 2017, com o mundo de 2014 | 11,1 | Primeiro acerto de forma: a poupança segura o consumo por meses e a fome vem depois |
| [4 · M1](tentativas/04_m1_quatro_regras/RELATORIO.md) | A tentativa 3 com quatro regras ajustadas | **8,8** | A que mais se aproxima. Acerta consumo, fome e poupança. Erra preço e migração |
| [4b · M1 em Python](tentativas/04b_m1_em_python/RELATORIO.md) | O mesmo M1, reescrito em Python | 9,7 | Quase igual à 4. É a base para testar mudanças sem o NetLogo |
| [5 · M2](tentativas/05_m2_sem_alimento_criado/RELATORIO.md) | M1 sem permitir a venda de alimento inexistente | 57,6 | Desaba. Metade das pessoas passa fome antes mesmo da enchente |

**A nota** é a distância média aos gráficos do artigo. Zero seria igual ao artigo; 22,3 é a nota de quem finge que a enchente não aconteceu ([como comparamos](docs/como_comparamos.md)).

![Distância de cada tentativa a cada gráfico do artigo](placar.png)

Três conclusões:

1. **Cada passo aproxima a simulação do artigo**, até M1.
2. **Dois gráficos resistem a tudo:** o preço do alimento (Fig. 11c) e a migração (Fig. 13).
3. **O acerto de M1 tem um porém.** No código dos autores, toda compra é atendida, mesmo com o mercado vazio. No primeiro ano da crise, 46% do alimento consumido em M1 não foi produzido por ninguém. Quando isso é proibido (M2), o resultado fica pior do que a régua. O mais provável é que os gráficos de 2014 dependessem da mesma regra.

Todos os números, lado a lado, estão no [PLACAR.md](PLACAR.md).

## O que tem aqui

```
README.md              esta página
PLACAR.md, placar.png  todas as tentativas lado a lado (gerados)
docs/                  as inconsistências do artigo e a regra de comparação
dados/                 os pontos lidos dos gráficos do artigo
tentativas/            uma pasta por tentativa, mais a pasta-modelo
src/shelscape/         código comum: a comparação, o modelo em Python, o gerador do NetLogo
netlogo/               o programa dos autores de 2017 (intacto) e a versão com o mundo de 2014
tests/                 testes do código comum
```

## Como rodar

Precisa de Python 3.11 ou mais novo.

```
pip install -e .
python -m shelscape.comparar        # refaz todos os relatórios e o placar, em segundos
python -m pytest                    # testes
```

Os relatórios são refeitos a partir do `series.npz` guardado em cada tentativa, sem rodar nenhuma simulação. Para rodar a simulação de uma tentativa, use o `rodar.py` dela (a seção "Como reproduzir" de cada relatório diz quanto tempo leva). As tentativas 3 e 4 precisam do NetLogo 6.4.0.

## Como criar a sua tentativa

Copie a pasta [`tentativas/_modelo`](tentativas/_modelo), que parte do M1 em Python, mude um parâmetro ou uma regra, rode dois comandos e a sua tentativa aparece no placar, com um relatório igual ao das outras. O passo a passo e o formato estão em [tentativas/README.md](tentativas/README.md).

## Créditos

- Artigo reproduzido: Naqvi, A. A.; Rehm, M. (2014). "A multi-agent model of a low income economy: simulating the distributional effects of natural disasters". *Journal of Economic Interaction and Coordination*, 9(2), 275–309.
- Código usado como base nas tentativas 3 e 4, em [netlogo/original_2017](netlogo/original_2017), sem alteração: Naqvi, A. (2017). "Deep Impact: Geo-simulations as a policy toolkit for natural disasters". *World Development*. doi:10.1016/j.worlddev.2017.05.015.
