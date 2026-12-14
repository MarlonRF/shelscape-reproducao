# Dá para reproduzir o estudo da enchente de Naqvi e Rehm (2014)?

Este repositório registra as tentativas de refazer os resultados do artigo "A multi-agent model of a low income economy: simulating the distributional effects of natural disasters" (Naqvi e Rehm, 2014). O artigo simula uma economia com nove vilas e três cidades. Uma enchente corta 70% da produção de alimento das vilas, e o artigo mostra o que acontece com renda, preço, consumo, poupança, fome e migração nos três anos seguintes.

O artigo tem [inconsistências](docs/inconsistencias_artigo_2014.md) e não publica o código. Por isso a reprodução foi feita por tentativas. **Cada tentativa é uma pasta no mesmo formato**, com o seu código ou configuração e um relatório que a compara, gráfico por gráfico, com o artigo.

## Resposta curta

**Conseguimos refazer boa parte dos gráficos, mas só com um código que vende alimento que não existe.**

| Tentativa | O que é | Erro médio, % | Resultado |
|---|---|---:|---|
| [1 · Python, texto do artigo](tentativas/01_python_texto_do_artigo/RELATORIO.md) | Programa escrito a partir das equações do artigo | 19,1 | Fracassa. A fome chega em 5 dias, e não em 5 meses |
| [2 · Python, novos parâmetros](tentativas/02_python_novos_parametros/RELATORIO.md) | O mesmo tipo de programa, com outros parâmetros iniciais | 15,9 | Melhora o preço. A fome continua chegando em 5 dias |
| [3 · NetLogo de 2017 calibrado](tentativas/03_netlogo_2017_calibrado/RELATORIO.md) | O código dos autores publicado em 2017, com o mundo de 2014 | 11,1 | Primeiro acerto de forma: a poupança segura o consumo por meses e a fome vem depois |
| [4 · M1](tentativas/04_m1_quatro_regras/RELATORIO.md) | A tentativa 3 com quatro regras ajustadas | 8,8 | Acerta consumo, fome e poupança. Erra preço e migração. Com a 6, é a que mais se aproxima |
| [4b · M1 em Python](tentativas/04b_m1_em_python/RELATORIO.md) | O mesmo M1, reescrito em Python | 9,7 | Quase igual à 4. É a base para testar mudanças sem o NetLogo |
| [5 · M2](tentativas/05_m2_sem_alimento_criado/RELATORIO.md) | M1 sem permitir a venda de alimento inexistente | 57,6 | Desaba. Metade das pessoas passa fome antes mesmo da enchente |
| [6 · Despensa primeiro](tentativas/06_despensa_primeiro/RELATORIO.md) | M1 em Python com a despensa gasta antes da poupança | 8,4 | Melhor que a 4b. O ganho é na contagem da fome; o que as pessoas comem quase não muda |

**Como ler o erro médio.** Ele mede, em média, a que distância a curva da tentativa passa da curva do artigo, em % da altura de cada gráfico. Quanto menor, melhor.

- **0** seria uma cópia perfeita do artigo.
- **22,3** é a régua: o erro de quem desenha uma linha reta em cada gráfico, como se a enchente não tivesse acontecido. Acima disso, a tentativa atrapalha mais do que explica.
- O erro médio geral é a média das três figuras do artigo (11, 12 e 13), e cada figura é a média dos seus painéis. Cada relatório mostra também o erro na unidade do próprio gráfico (kcal, dólares, pontos percentuais).

A conta completa, com um exemplo passo a passo, está em [como comparamos](docs/como_comparamos.md).

![Erro médio de cada tentativa em cada gráfico do artigo](placar.png)

Três conclusões:

1. **Cada passo aproxima a simulação do artigo**, até M1. A tentativa 6 ainda melhora a contagem da fome, sem mudar o resto.
2. **Dois gráficos resistem a tudo:** o preço do alimento (Fig. 11c) e a migração (Fig. 13).
3. **O acerto de M1 tem um porém.** No código dos autores, toda compra é atendida, mesmo com o mercado vazio. No primeiro ano da crise, 46% do alimento consumido em M1 não foi produzido por ninguém. Quando isso é proibido (M2), o resultado fica pior do que a régua. O mais provável é que os gráficos de 2014 dependessem da mesma regra.

Todos os números, lado a lado, estão no [PLACAR.md](PLACAR.md).

## O que tem aqui

```
README.md              esta página
LICENSE                licença MIT (não cobre a pasta netlogo/)
PLACAR.md, placar.png  todas as tentativas lado a lado (gerados)
docs/                  as inconsistências do artigo e a regra de comparação
dados/                 os pontos lidos dos gráficos do artigo
tentativas/            uma pasta por tentativa, mais a pasta-modelo
src/shelscape/         código comum: a comparação, o modelo em Python, o gerador do NetLogo
netlogo/               o programa dos autores de 2017 (intacto) e a versão com o mundo de 2014
tests/                 testes do código comum
```

## Como instalar e rodar

### O que você precisa

| Programa | Para quê | É obrigatório? |
|---|---|---|
| [Python](https://www.python.org/downloads/) 3.11 ou mais novo | Tudo: relatórios, testes e as simulações em Python | Sim |
| [Git](https://git-scm.com/downloads) | Baixar o repositório | Não. Dá para baixar o ZIP pelo botão "Code" do GitHub |
| [NetLogo 6.4.0](netlogo/README.md) | Rodar de novo as simulações das tentativas 3 e 4 | Não. Os resultados delas já estão guardados |
| Jupyter | Abrir os notebooks das tentativas 1 e 2 para ler | Não. Os `rodar.py` executam os notebooks sem ele |

### As bibliotecas de Python

| Biblioteca | Para quê |
|---|---|
| `numpy` | As contas e o arquivo de resultados `series.npz` |
| `pandas` | Tabelas, nas tentativas 1 e 2 e na leitura da saída do NetLogo |
| `matplotlib` | Os gráficos dos relatórios e do placar |
| `pytest` | Os testes |

As três primeiras estão declaradas em [pyproject.toml](pyproject.toml) e são instaladas pelo passo 3 abaixo. Nada mais é preciso.

Testado com Python 3.11 em duas combinações de versões: `numpy` 1.26, `pandas` 2.3 e `matplotlib` 3.7; e `numpy` 2.4, `pandas` 3.1 e `matplotlib` 3.11, as mais novas em dezembro de 2026.

### Passo a passo

Os comandos são digitados no terminal (no Windows, o PowerShell ou o Prompt de Comando).

**1. Baixe o repositório e entre na pasta.**

```
git clone https://github.com/MarlonRF/shelscape-reproducao.git
cd shelscape-reproducao
```

**2. Crie um ambiente virtual** (recomendado). Ele guarda as bibliotecas deste projeto separadas das do resto do computador.

```
python -m venv .venv
.venv\Scripts\activate          # Windows
source .venv/bin/activate       # Linux e macOS
```

**3. Instale as bibliotecas e o código comum.**

```
pip install -e . pytest
```

O `-e .` instala o pacote `shelscape`, que está em `src/`, junto com `numpy`, `pandas` e `matplotlib`. Depois disso, os comandos `python -m shelscape...` funcionam de qualquer pasta, e o que você mudar em `src/` vale na hora, sem reinstalar.

**4. Confira a instalação.**

```
python -m pytest
```

Deve terminar com `5 passed`, em poucos segundos.

**5. Refaça os relatórios e o placar.**

```
python -m shelscape.comparar
```

Leva alguns segundos e imprime o erro médio de cada tentativa:

```
01_python_texto_do_artigo: erro médio 19,1%
02_python_novos_parametros: erro médio 15,9%
03_netlogo_2017_calibrado: erro médio 11,1%
04_m1_quatro_regras: erro médio 8,8%
04b_m1_em_python: erro médio 9,7%
05_m2_sem_alimento_criado: erro médio 57,6%
06_despensa_primeiro: erro médio 8,4%
```

Esse comando não roda nenhuma simulação. Ele lê o `series.npz` guardado em cada tentativa, que é o resultado da simulação dela: os números de cada curva, dia a dia e rodada a rodada ([o que é e como abrir](tentativas/README.md#o-formato-comum-seriesnpz)). Com isso ele reescreve o `RELATORIO.md` e as `figuras/` de cada tentativa, o [PLACAR.md](PLACAR.md) e o `placar.png`.

**6. Rode a simulação de uma tentativa** (opcional).

```
python tentativas/06_despensa_primeiro/rodar.py
python -m shelscape.comparar tentativas/06_despensa_primeiro
```

O primeiro comando refaz o `series.npz` da tentativa. O segundo refaz o relatório dela e o placar.

| Tentativa | Programa | Tempo do `rodar.py` |
|---|---|---|
| 1 e 2 | Python (executa o notebook da pasta) | Cerca de 1 minuto cada |
| 3 e 4 | NetLogo 6.4.0 | Cerca de 9 minutos cada |
| 4b, 5 e 6 | Python (`src/shelscape/motor.py`) | Cerca de 2 minutos cada |

Cada `rodar.py` faz dez rodadas da simulação. Os tempos foram medidos num computador com 12 núcleos; as tentativas 3 a 6 rodam as dez rodadas em paralelo.

### Se der erro

| Mensagem | Causa | O que fazer |
|---|---|---|
| `No module named 'shelscape'` | O passo 3 não foi feito, ou o ambiente virtual não está ativo | Ative o ambiente (passo 2) e repita o passo 3 |
| `No module named pytest` | O `pytest` não foi instalado | `pip install pytest` |
| `NetLogo 6.4.0 não encontrado`, nas tentativas 3 e 4 | O NetLogo 6.4.0 não está instalado, ou está em outra pasta | Veja [netlogo/README.md](netlogo/README.md) |

## Como criar a sua tentativa

Copie a pasta [`tentativas/_modelo`](tentativas/_modelo), que parte do M1 em Python, mude um parâmetro ou uma regra, rode dois comandos e a sua tentativa aparece no placar, com um relatório igual ao das outras. O passo a passo, com um exemplo e a lista do que dá para mudar, está em [tentativas/README.md](tentativas/README.md).

## Créditos

- Artigo reproduzido: Naqvi, A. A.; Rehm, M. (2014). "A multi-agent model of a low income economy: simulating the distributional effects of natural disasters". *Journal of Economic Interaction and Coordination*, 9(2), 275–309.
- Código usado como base nas tentativas 3 e 4, em [netlogo/original_2017](netlogo/original_2017), sem alteração: Naqvi, A. (2017). "Deep Impact: Geo-simulations as a policy toolkit for natural disasters". *World Development*. doi:10.1016/j.worlddev.2017.05.015.

## Licença

O código e os textos deste repositório estão sob a licença MIT ([LICENSE](LICENSE)): pode usar, copiar e modificar, mantendo o aviso de autoria.

**A exceção é a pasta [netlogo/](netlogo/).** O programa em `netlogo/original_2017` é dos autores do modelo, que não informam uma licença e pedem a citação do artigo de 2017 a quem o usar. O de `netlogo/config_2014` é gerado a partir dele. A licença MIT não cobre esses arquivos.
