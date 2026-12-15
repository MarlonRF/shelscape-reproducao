# Reprodução do SHELscape: enchente, fome e migração em Naqvi e Rehm (2014)

Este repositório reúne as tentativas de reproduzir os resultados do artigo "A multi-agent model of a low income economy: simulating the distributional effects of natural disasters" (Naqvi e Rehm, 2014). O artigo apresenta o SHELscape, um modelo baseado em agentes que simula uma economia agrária de baixa renda, com nove vilas e três cidades. No cenário principal, uma enchente reduz em 70% a capacidade de produção de alimento das vilas, e o artigo acompanha a renda, o preço, o consumo, a poupança, a fome e a migração nos três anos seguintes.

O trabalho foi desenvolvido na disciplina SCX-5015 (Modelos Econômicos Baseados em Agentes) da Universidade de São Paulo. A reprodução partiu de uma análise do artigo pelo protocolo ODD (do inglês *Overview, Design concepts and Details*), que identificou inconsistências numéricas, regras com mais de uma leitura e a ausência do código ([análise do artigo](docs/inconsistencias_artigo_2014.md)). Como cada lacuna exige uma hipótese, a reprodução foi organizada em tentativas. Cada tentativa é uma pasta no mesmo formato, com o código ou a configuração adotada e um relatório que a compara, gráfico a gráfico, com o artigo.

## Resultados

Foi possível reproduzir boa parte dos gráficos do artigo. No entanto, isso só ocorreu com a regra do código dos autores que permite vender mais alimento do que há em estoque. A tabela a seguir apresenta as tentativas e o erro médio de cada uma.

| Tentativa | Descrição | Erro médio, % | Resultado |
|---|---|---:|---|
| [1 · Python, texto do artigo](tentativas/01_python_texto_do_artigo/RELATORIO.md) | Programa escrito a partir das equações do artigo | 19,1 | A fome chega em 5 dias, e não em cerca de 5 meses |
| [2 · Python, novos parâmetros](tentativas/02_python_novos_parametros/RELATORIO.md) | O mesmo tipo de programa, com outros parâmetros iniciais | 15,9 | O preço melhora, mas a fome continua chegando em 5 dias |
| [3 · NetLogo de 2017 calibrado](tentativas/03_netlogo_2017_calibrado/RELATORIO.md) | O código publicado pelos autores em 2017, com o mundo de 2014 | 11,1 | Primeira tentativa com a sequência do artigo: a poupança sustenta o consumo por meses e a fome vem depois |
| [4 · M1](tentativas/04_m1_quatro_regras/RELATORIO.md) | A tentativa 3 com quatro regras ajustadas | 8,8 | Reproduz consumo, fome e poupança. Não reproduz preço e migração |
| [4b · M1 em Python](tentativas/04b_m1_em_python/RELATORIO.md) | O M1 reescrito em Python | 9,7 | Resultado quase igual ao da tentativa 4. Serve de base para testar alterações sem o NetLogo |
| [5 · M2](tentativas/05_m2_sem_alimento_criado/RELATORIO.md) | O M1 sem a venda de alimento inexistente | 57,6 | O modelo colapsa: metade dos trabalhadores passa fome antes mesmo da enchente |
| [6 · Despensa primeiro](tentativas/06_despensa_primeiro/RELATORIO.md) | O M1 em Python, com a despensa consumida antes da poupança | 8,4 | Menor erro médio. O ganho está na contagem da fome, e não no consumo |

O erro médio indica a distância média entre a curva da tentativa e a curva do artigo, em porcentagem da altura de cada gráfico. Varia de 0, que corresponde a uma cópia perfeita, a valores acima de 100, quando a curva sai do quadro. Como referência, adota-se uma régua: o erro de uma linha reta no nível anterior à enchente, como se ela não tivesse ocorrido, é de 22,3%. Acima desse valor, a tentativa explica menos do que a régua. O cálculo completo, com um exemplo, está em [como comparamos](docs/como_comparamos.md).

![Erro médio de cada tentativa em cada gráfico do artigo](placar.png)

Observa-se, na figura, que o erro diminui a cada tentativa até o M1. Desses resultados, destacam-se três conclusões:

1. **As regras importam mais do que os parâmetros.** Trocar os parâmetros das tentativas 1 e 2 não alterou o calendário da crise. O calendário só se aproximou do publicado com as regras do código dos autores (tentativa 3).
2. **Dois gráficos não foram reproduzidos em nenhuma tentativa:** o preço do alimento (Figura 11c) e a migração (Figura 13).
3. **O acerto do M1 depende de alimento sem origem.** No código dos autores, toda compra é atendida, mesmo com o mercado vazio. No primeiro ano da crise, 46% do alimento consumido no M1 não foi produzido nem saiu de estoques. Quando essa regra é removida (M2), o erro fica acima da régua. Sendo assim, é provável que os gráficos de 2014 dependessem da mesma regra, o que não pode ser confirmado, pois o código de 2014 não foi publicado.

Todos os números, lado a lado, estão no [placar](PLACAR.md).

## Organização do repositório

```
README.md              esta página
PLACAR.md, placar.png  comparação de todas as tentativas (gerados)
docs/                  análise do artigo e regra de comparação
dados/                 pontos lidos nos gráficos do artigo
tentativas/            uma pasta por tentativa e a pasta-modelo
src/shelscape/         código comum: comparação, modelo em Python e gerador do NetLogo
netlogo/               código dos autores de 2017 (intacto) e a versão com o mundo de 2014
tests/                 testes do código comum
```

## Como instalar e rodar

É necessário o [Python](https://www.python.org/downloads/) 3.11 ou mais recente. As bibliotecas usadas são `numpy`, `pandas` e `matplotlib`, instaladas automaticamente. O [NetLogo 6.4.0](netlogo/README.md) só é necessário para rodar de novo as tentativas 3 e 4, cujos resultados já estão guardados.

No terminal (no Windows, o PowerShell), execute:

```
git clone https://github.com/MarlonRF/shelscape-reproducao.git
cd shelscape-reproducao
pip install -e . pytest
python -m pytest
python -m shelscape.comparar
```

O `pip install -e .` instala o pacote `shelscape`, que está em `src/`. O `pytest` deve terminar com `5 passed`. O último comando refaz, em poucos segundos, os relatórios, as figuras e o placar, e imprime o erro médio de cada tentativa (de `19,1%` na tentativa 1 a `8,4%` na 6).

Esse comando não roda simulações. Ele lê o resultado guardado em cada tentativa, o arquivo `series.npz`, que contém as séries de cada rodada, dia a dia ([formato](tentativas/README.md#formato-comum-dos-resultados-seriesnpz)). Para rodar de novo a simulação de uma tentativa, execute o `rodar.py` da pasta e depois refaça o relatório:

```
python tentativas/06_despensa_primeiro/rodar.py
python -m shelscape.comparar tentativas/06_despensa_primeiro
```

| Tentativas | Programa | Tempo do `rodar.py` |
|---|---|---|
| 1 e 2 | Python (executa o notebook da pasta) | Cerca de 1 minuto cada |
| 3 e 4 | NetLogo 6.4.0 | Cerca de 9 minutos cada |
| 4b, 5 e 6 | Python (`src/shelscape/motor.py`) | Cerca de 2 minutos cada |

Cada `rodar.py` faz dez rodadas. Os tempos foram medidos em um computador com 12 núcleos.

Recomenda-se instalar em um ambiente virtual (`python -m venv .venv`, seguido de `.venv\Scripts\activate` no Windows ou `source .venv/bin/activate` no Linux e no macOS). Caso apareça `No module named 'shelscape'`, o ambiente não está ativo ou a instalação não foi feita. Caso apareça `NetLogo 6.4.0 não encontrado`, consulte [netlogo/README.md](netlogo/README.md).

## Como criar uma tentativa

Basta copiar a pasta [`tentativas/_modelo`](tentativas/_modelo), que parte do M1 em Python, alterar um parâmetro ou uma regra e rodar dois comandos. A nova tentativa aparece no placar, com um relatório no mesmo formato das demais. O passo a passo está em [tentativas/README.md](tentativas/README.md).

## Como citar

Faria, M. R. (2026). *SHELscape-reproducao* [Código, dados e relatórios de simulação]. Recuperado de https://github.com/MarlonRF/shelscape-reproducao

## Referências

- Naqvi, A. A., & Rehm, M. (2014). A multi-agent model of a low income economy: Simulating the distributional effects of natural disasters. *Journal of Economic Interaction and Coordination, 9*(2), 275–309. doi: 10.1007/s11403-014-0137-1
- Naqvi, A. (2017). Deep impact: Geo-simulations as a policy toolkit for natural disasters. *World Development, 99*, 395–418. doi: 10.1016/j.worlddev.2017.05.015. Código usado como base nas tentativas 3 e 4, mantido sem alteração em [netlogo/original_2017](netlogo/original_2017).
- Grimm, V., Railsback, S. F., Vincenot, C. E., Berger, U., Gallagher, C., DeAngelis, D. L., … Ayllón, D. (2020). The ODD protocol for describing agent-based and other simulation models: A second update to improve clarity, replication, and structural realism. *Journal of Artificial Societies and Social Simulation, 23*(2), 7. doi: 10.18564/jasss.4259

## Licença

O código e os textos deste repositório estão sob a licença MIT ([LICENSE](LICENSE)), que permite usar, copiar e modificar, desde que mantido o aviso de autoria.

A exceção é a pasta [netlogo/](netlogo/). O programa em `netlogo/original_2017` pertence aos autores do modelo, que não informam uma licença e pedem a citação do artigo de 2017. O programa em `netlogo/config_2014` é gerado a partir dele. A licença MIT não cobre esses arquivos.
