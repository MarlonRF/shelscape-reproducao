# Como criar uma tentativa

Uma tentativa é uma pasta. Ela diz o que foi feito, guarda o resultado num formato comum e recebe um relatório igual ao das outras.

## Antes de começar

Instale o projeto pelos passos 1 a 4 de [Como instalar e rodar](../README.md#como-instalar-e-rodar). Os comandos abaixo são dados na raiz do repositório.

## Passo a passo

O exemplo testa uma ideia: "mais trabalhadores reavaliando por dia se vale a pena migrar".

**1. Copie a pasta [`_modelo`](_modelo)** com um nome novo, numerado.

```
cp -r tentativas/_modelo tentativas/07_migracao_mais_rapida                  # Linux, macOS e Git Bash
Copy-Item -Recurse tentativas/_modelo tentativas/07_migracao_mais_rapida     # PowerShell
```

**2. Faça a sua mudança em `rodar.py`.** O modelo parte do M1 em Python ([tentativa 4b](04b_m1_em_python/RELATORIO.md)). Tudo o que você escrever dentro dos parênteses substitui o valor do M1:

```python
CONFIGURACAO = ConfiguracaoSimulacao.m1_referencia(
    nome="migracao_mais_rapida",
    mig_per_tick=12,        # no M1 são 8
)
```

Mude uma coisa só por tentativa: assim o relatório mostra o efeito dela, e não uma mistura. A lista do que dá para mudar está [mais abaixo](#o-que-dá-para-mudar).

Se a sua ideia pede outro programa (um notebook, o NetLogo, outra linguagem), troque o conteúdo de `rodar.py`: a única obrigação é gravar `series.npz` no [formato comum](#o-formato-comum-seriesnpz).

**3. Preencha as seções 1 a 3 de `descricao.md` antes de rodar**: o nome curto (primeira linha), a tentativa de origem, o que é, o que muda e **o que você espera ver**. Escrever a expectativa antes de olhar o resultado é o que dá valor ao teste. Para mudanças feitas em Python, a origem é `04b_m1_em_python`, e não a tentativa 4: assim a comparação não mistura a sua mudança com a troca de programa.

**4. Rode a simulação.** São dez rodadas e cerca de dois minutos.

```
python tentativas/07_migracao_mais_rapida/rodar.py
```

Ao terminar, a pasta tem um arquivo novo, `series.npz`.

**5. Gere o relatório e o placar.**

```
python -m shelscape.comparar tentativas/07_migracao_mais_rapida
```

O comando imprime o erro médio da tentativa, cria `figuras/` e `RELATORIO.md` na pasta dela e refaz o [PLACAR.md](../PLACAR.md) com a sua tentativa ao lado das demais.

**6. Leia o `RELATORIO.md` e preencha a seção 6 de `descricao.md`**: o que melhorou, o que continuou errado e por quê. Depois repita o comando do passo 5, porque o relatório é montado a partir do `descricao.md`.

**7. Registre a tentativa.** Acrescente uma linha na tabela do [README](../README.md) e o erro médio na lista `registrados` de [tests/test_shelscape.py](../tests/test_shelscape.py). Rode `python -m pytest` para conferir.

## O que dá para mudar

Os principais parâmetros e regras do motor em Python. A lista completa, com os valores do M1, está em [configuracao.py](../src/shelscape/configuracao.py).

| Nome | No M1 | O que é |
|---|---|---|
| `shock_size` | 0,7 | Parte da capacidade de produção das vilas cortada pela enchente |
| `shock_tick` | 2160 | Dia da enchente. Os dias anteriores servem para a economia se estabilizar |
| `recovery_ticks` | 720 | Dias que a capacidade leva para voltar ao normal, depois dos 360 dias de enchente |
| `mig_per_tick` | 8 | Trabalhadores que reavaliam, por dia, se vale a pena migrar |
| `price_smoothing` | 0,25 | Parte da diferença entre o preço atual e o novo que é corrigida a cada atualização |
| `mpc_food` | 0,9 | Parte da renda gasta com alimento |
| `min_consumption` | 1,0 | Consumo mínimo, em kg de alimento por dia (1.730 kcal) |
| `buffer_stock` | 10 | Despensa de referência, em dias de consumo mínimo. Come-se um décimo da despensa por dia |
| `total_workers` | 1000 | Número de trabalhadores |
| `passos` | 3600 | Dias simulados |
| `wage_mode` | `"physical"` | Salário pago pelo que se produz no dia. `"revenue"`: calculado sobre a receita do proprietário |
| `demand_floor_mode` | `"1day"` | Compra mínima de 1 kg por dia. `"target_replenish"`: só o que falta para repor a despensa ([tentativa 6](06_despensa_primeiro/RELATORIO.md)) |
| `selfprod_mode` | `"proportional"` | A produção própria do proprietário cai junto com a capacidade. `"fixed"`: não cai, como no código de 2017 |
| `fix_sell_cap`, `fix_buy_ration` | `False` | `True` proíbe vender e comprar alimento que não existe ([tentativa 5](05_m2_sem_alimento_criado/RELATORIO.md)) |

Uma regra que ainda não existe entra no [motor](../src/shelscape/motor.py) como opção nova, com o comportamento atual como padrão, para não mudar o resultado das outras tentativas.

## O que cada pasta tem

| Arquivo | Quem escreve | O que é |
|---|---|---|
| `descricao.md` | você | O texto do relatório, no molde fixo |
| `rodar.py` | você | Roda a simulação e grava `series.npz` |
| outros arquivos | você | O que só esta tentativa usa: notebook, parâmetros, experimento do NetLogo |
| `series.npz` | `rodar.py` | O resultado, no formato comum. Vai para o repositório, para o relatório poder ser refeito sem rodar a simulação |
| `figuras/`, `RELATORIO.md` | `shelscape.comparar` | Gerados. Não se edita à mão |

## O molde do relatório

Todo `descricao.md` tem as mesmas partes, nesta ordem:

```
<!-- nome: rótulo curto, usado nos gráficos e no placar -->
<!-- origem: pasta da tentativa da qual esta parte -->
# Título

## 1. O que é
## 2. O que muda em relação à tentativa de origem     (tabela: regra ou parâmetro, antes, agora, por quê)
## 3. O que esperávamos

<!-- resultados -->

## 6. O que melhorou e o que continuou errado     (para cada diferença: a causa e o grau de certeza)
## 7. Como reproduzir
```

No lugar de `<!-- resultados -->` entram as seções geradas: **4. Resultado** (o erro médio e os gráficos das Figuras 11, 12 e 13 contra o artigo) e **5. Marcos da crise** (artigo, tentativa de origem e a sua, lado a lado).

Na seção 6, não basta dizer onde a tentativa difere do artigo: diga **por quê**, e com que grau de certeza. Use sempre uma destas três palavras:

- **conferido no código**: a regra que causa a diferença foi lida no programa;
- **medido**: uma rodada com e sem a regra mostrou o efeito;
- **hipótese**: é uma suspeita, ainda sem teste.

## O formato comum: `series.npz`

**O que é.** O `series.npz` é o resultado da simulação de uma tentativa: os números que viram as curvas azuis dos gráficos. `.npz` é o formato do NumPy (a biblioteca de números do Python) para guardar várias tabelas num arquivo só, compactado. Não abre no Excel nem num editor de texto; abre com Python.

**Por que existe.** Rodar uma simulação leva de minutos a horas e, em alguns casos, pede o NetLogo. Com o resultado guardado, qualquer pessoa refaz os relatórios e o placar em segundos, e todas as tentativas são comparadas a partir do mesmo tipo de arquivo, venham de Python, de NetLogo ou de outro programa.

**O que tem dentro.**

- `dia`: os dias, contados a partir da enchente (o dia 0 é o da enchente). Um ano tem 360 dias.
- Uma tabela para cada série da lista abaixo, com **uma linha por rodada e uma coluna por dia**. Com dez rodadas e 1.800 dias, cada tabela tem 10 × 1.800 números.

**Como abrir.**

```python
import numpy as np

z = np.load("tentativas/04_m1_quatro_regras/series.npz")
print(z.files)                          # nomes das séries guardadas
fome = z["trabalhadores_com_fome_average"]
print(fome.shape)                       # (10, 1800): dez rodadas, 1.800 dias
print(z["dia"][360], fome[:, 360])      # dia 0 (o da enchente) e a fome nesse dia em cada rodada
```

**Como gravar.** A função `shelscape.formato.salvar(pasta, series, dia)` grava o arquivo e guarda só de um ano antes a quatro anos depois da enchente.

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

**\*** obrigatória. As oito séries da Figura 11 que terminam em `_average` (menos `parcela_rural`, que é uma só) também podem vir separadas, com `_villages` e `_cities` no lugar de `_average`. Série que a tentativa não mede fica de fora: o painel sai marcado "não medido" e não entra no erro médio.

Renda, preço e poupança podem estar em qualquer unidade de dinheiro, porque a comparação os iguala ao nível do artigo antes da enchente ([como comparamos](../docs/como_comparamos.md)). Consumo e percentuais são comparados como estão.

## Regras de convivência

- Não altere as pastas das outras tentativas nem o código comum para fazer a sua funcionar. Se precisar de uma regra nova no motor, acrescente-a como opção, com o comportamento atual como padrão.
- Use rodadas novas para conferir uma escolha: quem escolhe a melhor entre muitas variantes olhando as mesmas rodadas acaba acertando por sorte.
- Diga no relatório o que não foi rodado ou conferido.
