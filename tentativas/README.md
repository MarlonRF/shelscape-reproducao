# Como criar uma tentativa

Cada tentativa é uma pasta. Ela descreve a hipótese testada, guarda o resultado em um formato comum e recebe um relatório no mesmo formato das demais. Para criar uma tentativa, é preciso ter o projeto instalado, conforme a seção [Como instalar e rodar](../README.md#como-instalar-e-rodar). Os comandos abaixo são executados na raiz do repositório.

## Passo a passo

O exemplo testa a hipótese de que mais trabalhadores reavaliando, a cada dia, se vale a pena migrar aproximariam a migração da publicada.

**1. Copie a pasta [`_modelo`](_modelo)** com um nome novo, numerado.

```
cp -r tentativas/_modelo tentativas/07_migracao_mais_rapida                  # Linux, macOS e Git Bash
Copy-Item -Recurse tentativas/_modelo tentativas/07_migracao_mais_rapida     # PowerShell
```

**2. Faça a alteração em `rodar.py`.** O modelo parte do M1 em Python ([tentativa 4b](04b_m1_em_python/RELATORIO.md)). O valor escrito dentro dos parênteses substitui o valor do M1:

```python
CONFIGURACAO = ConfiguracaoSimulacao.m1_referencia(
    nome="migracao_mais_rapida",
    mig_per_tick=12,        # no M1 são 8
)
```

Recomenda-se alterar um único parâmetro ou regra por tentativa. Dessa forma, o relatório mostra o efeito dessa alteração, e não de uma combinação. Os parâmetros disponíveis estão [mais abaixo](#parâmetros-e-regras-que-podem-ser-alterados).

Se a hipótese exigir outro programa (um notebook, o NetLogo ou outra linguagem), basta trocar o conteúdo de `rodar.py`. A única exigência é gravar o arquivo `series.npz` no [formato comum](#formato-comum-dos-resultados-seriesnpz).

**3. Preencha as seções 1 a 3 de `descricao.md` antes de rodar:** o nome curto (primeira linha), a tentativa de origem, a descrição, as alterações e o resultado esperado. Registrar a expectativa antes de observar o resultado é o que dá valor ao teste. Para alterações feitas em Python, a origem é `04b_m1_em_python`, e não a tentativa 4; caso contrário, a comparação misturaria o efeito da alteração com o da troca de programa.

**4. Rode a simulação.** São dez rodadas, em cerca de dois minutos. Ao final, a pasta terá o arquivo `series.npz`.

```
python tentativas/07_migracao_mais_rapida/rodar.py
```

**5. Gere o relatório e o placar.** O comando imprime o erro médio da tentativa, cria `figuras/` e `RELATORIO.md` na pasta dela e refaz o [PLACAR.md](../PLACAR.md) com a nova tentativa ao lado das demais.

```
python -m shelscape.comparar tentativas/07_migracao_mais_rapida
```

**6. Leia o `RELATORIO.md` e preencha a seção 6 de `descricao.md`:** o que se aproximou do artigo, o que continuou diferente e por quê. Em seguida, repita o comando do passo 5, porque o relatório é montado a partir do `descricao.md`.

**7. Registre a tentativa.** Acrescente uma linha na tabela do [README](../README.md) e o erro médio na lista `registrados` de [tests/test_shelscape.py](../tests/test_shelscape.py). Por fim, rode `python -m pytest` para conferir.

## Parâmetros e regras que podem ser alterados

A tabela a seguir apresenta os principais parâmetros e regras do modelo em Python. A lista completa, com os valores do M1, está em [configuracao.py](../src/shelscape/configuracao.py).

| Nome | No M1 | Descrição |
|---|---|---|
| `shock_size` | 0,7 | Parcela da capacidade de produção das vilas perdida na enchente |
| `shock_tick` | 2160 | Dia da enchente. Os dias anteriores servem para a economia se estabilizar |
| `recovery_ticks` | 720 | Dias que a capacidade leva para voltar ao normal, após os 360 dias de enchente |
| `mig_per_tick` | 8 | Trabalhadores que reavaliam, por dia, se vale a pena migrar |
| `price_smoothing` | 0,25 | Parcela da diferença entre o preço atual e o novo corrigida a cada atualização |
| `mpc_food` | 0,9 | Parcela da renda gasta com alimento |
| `min_consumption` | 1,0 | Consumo mínimo, em kg de alimento por dia (1.730 kcal) |
| `buffer_stock` | 10 | Despensa de referência, em dias de consumo mínimo. A cada dia, consome-se um décimo da despensa |
| `total_workers` | 1000 | Número de trabalhadores |
| `passos` | 3600 | Dias simulados |
| `wage_mode` | `"physical"` | Salário pago pelo que se produz no dia. Com `"revenue"`, é calculado sobre a receita do proprietário |
| `demand_floor_mode` | `"1day"` | Compra mínima de 1 kg por dia. Com `"target_replenish"`, compra-se apenas o necessário para repor a despensa ([tentativa 6](06_despensa_primeiro/RELATORIO.md)) |
| `selfprod_mode` | `"proportional"` | A autoprodução do proprietário cai junto com a capacidade. Com `"fixed"`, não cai, como no código de 2017 |
| `fix_sell_cap`, `fix_buy_ration` | `False` | `True` proíbe vender e comprar alimento inexistente ([tentativa 5](05_m2_sem_alimento_criado/RELATORIO.md)) |

Uma regra que ainda não existe deve entrar no [motor](../src/shelscape/motor.py) como opção nova, com o comportamento atual como padrão, para não alterar o resultado das demais tentativas.

## Conteúdo de cada pasta

| Arquivo | Autoria | Descrição |
|---|---|---|
| `descricao.md` | Quem cria a tentativa | Texto do relatório, no formato fixo |
| `rodar.py` | Quem cria a tentativa | Roda a simulação e grava `series.npz` |
| Outros arquivos | Quem cria a tentativa | O que só essa tentativa usa: notebook, parâmetros, experimento do NetLogo |
| `series.npz` | `rodar.py` | Resultado no formato comum. É versionado para que o relatório possa ser refeito sem rodar a simulação |
| `figuras/`, `RELATORIO.md` | `shelscape.comparar` | Gerados automaticamente. Não devem ser editados à mão |

## Formato do relatório

Todo `descricao.md` tem as mesmas partes, nesta ordem:

```
<!-- nome: rótulo curto, usado nos gráficos e no placar -->
<!-- origem: pasta da tentativa da qual esta parte -->
# Título

## 1. Descrição
## 2. Alterações em relação à tentativa de origem     (tabela: regra ou parâmetro, antes, agora, justificativa)
## 3. Resultado esperado

<!-- resultados -->

## 6. Análise dos resultados     (para cada diferença: a causa e o grau de certeza)
## 7. Como reproduzir
```

No lugar de `<!-- resultados -->`, entram as seções geradas automaticamente: **4. Resultados**, com o erro médio e os gráficos das Figuras 11, 12 e 13 comparados com o artigo, e **5. Marcos da crise**, com o artigo, a tentativa de origem e a nova tentativa lado a lado.

Na seção 6, não basta indicar onde a tentativa difere do artigo. É preciso explicar por quê e com que grau de certeza, usando sempre um destes três termos:

- **conferido no código:** a regra que causa a diferença foi lida no programa;
- **medido:** uma rodada com e outra sem a regra mostrou o efeito;
- **hipótese:** suspeita ainda não testada.

## Formato comum dos resultados: `series.npz`

O `series.npz` é o resultado da simulação de uma tentativa, isto é, os números que formam as curvas azuis dos gráficos. O formato `.npz` é usado pelo NumPy, a biblioteca de cálculo numérico do Python, para guardar várias tabelas compactadas em um único arquivo. Por isso, ele não abre no Excel nem em um editor de texto, apenas com Python.

Rodar uma simulação leva de minutos a horas e, em alguns casos, exige o NetLogo. Com o resultado guardado, qualquer pessoa refaz os relatórios e o placar em segundos, e todas as tentativas são comparadas a partir do mesmo tipo de arquivo, independentemente do programa que as gerou.

O arquivo contém:

- `dia`: os dias, contados a partir da enchente (o dia 0 é o da enchente). Um ano tem 360 dias.
- Uma tabela para cada série da lista abaixo, com **uma linha por rodada e uma coluna por dia**. Com dez rodadas e 1.800 dias, cada tabela tem 10 × 1.800 números.

Para abrir o arquivo:

```python
import numpy as np

z = np.load("tentativas/04_m1_quatro_regras/series.npz")
print(z.files)                          # nomes das séries guardadas
fome = z["trabalhadores_com_fome_average"]
print(fome.shape)                       # (10, 1800): dez rodadas, 1.800 dias
print(z["dia"][360], fome[:, 360])      # dia 0 (o da enchente) e a fome nesse dia em cada rodada
```

Para gravar, usa-se a função `shelscape.formato.salvar(pasta, series, dia)`, que guarda o período de um ano antes a quatro anos depois da enchente. A tabela a seguir apresenta as séries.

| Série | Unidade | Gráfico do artigo |
|---|---|---|
| `renda_nominal_average` **\*** | dinheiro por dia, em qualquer unidade | 11a |
| `consumo_alimento_average` **\*** | kcal por pessoa por dia | 11b |
| `preco_alimento_average` **\*** | dinheiro por unidade de alimento, em qualquer unidade | 11c |
| `parcela_rural` **\*** | % dos trabalhadores que estão nas vilas | 11d |
| `consumo_financiado_poupanca_average` | % do gasto com alimento pago com poupança | 11e |
| `trabalhadores_com_fome_average` **\*** | % dos trabalhadores abaixo de 1.730 kcal | 11f |
| `renda_poupada_average` **\*** | % da renda | 11g |
| `poupanca_acumulada_average` **\*** | dinheiro, na mesma unidade da renda | 11h |
| `renda_quintil_q1_0_20`, `q2_20_40`, `q3_40_60_legenda_50_60`, `q4_60_80`, `q5_80_100` | como a renda | 12a |
| `consumo_quintil_` + os mesmos cinco sufixos | kcal por pessoa por dia | 12b |
| `migracao_overall` **\*** | % dos trabalhadores migrando | 13 |
| `migracao_vill_city`, `_vill_vill`, `_city_vill`, `_city_city` | idem, por direção | 13 |

**\*** Série obrigatória. As séries da Figura 11 terminadas em `_average` (exceto `parcela_rural`, que é única) também podem ser gravadas separadamente para vilas e cidades, com `_villages` e `_cities` no lugar de `_average`. Uma série que a tentativa não mede fica de fora: o painel aparece como "não medido" e não entra no erro médio.

A renda, o preço e a poupança podem estar em qualquer unidade monetária, porque a comparação os iguala ao nível do artigo antes da enchente ([como comparamos](../docs/como_comparamos.md)). O consumo e os percentuais são comparados como estão.

## Boas práticas

- Não altere as pastas das outras tentativas nem o código comum para que a nova tentativa funcione. Uma regra nova deve entrar no motor como opção, com o comportamento atual como padrão.
- Use rodadas novas para confirmar uma escolha. Quem escolhe a melhor entre muitas variantes observando as mesmas rodadas tende a acertar por acaso.
- Registre no relatório o que não foi rodado ou conferido.
