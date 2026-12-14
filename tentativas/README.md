# Como criar uma tentativa

Uma tentativa é uma pasta. Ela diz o que foi feito, guarda o resultado num formato comum e recebe um relatório igual ao das outras.

## Passo a passo

1. **Copie a pasta [`_modelo`](_modelo)** com um nome novo, numerado: `06_migracao_mais_rapida`, por exemplo.
2. **Faça a sua mudança em `rodar.py`.** O modelo parte do M1 em Python ([tentativa 4b](04b_m1_em_python/RELATORIO.md)); os parâmetros e regras disponíveis estão em [configuracao.py](../src/shelscape/configuracao.py). Se a sua ideia pede outro programa (um notebook, o NetLogo, outra linguagem), troque o conteúdo de `rodar.py`: a única obrigação é gravar `series.npz` no formato abaixo.
3. **Rode:** `python tentativas/06_migracao_mais_rapida/rodar.py`
4. **Preencha `descricao.md`**: o nome curto, a tentativa de origem e as seções do molde. Para mudanças feitas em Python, a origem é `04b_m1_em_python`, e não a tentativa 4: assim a comparação não mistura a sua mudança com a troca de programa.
5. **Gere o relatório e o placar:** `python -m shelscape.comparar tentativas/06_migracao_mais_rapida`

O passo 5 escreve `figuras/` e `RELATORIO.md` na sua pasta e refaz o [PLACAR.md](../PLACAR.md) com a sua tentativa ao lado das demais.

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

## 6. O que melhorou e o que continuou errado
## 7. Como reproduzir
```

No lugar de `<!-- resultados -->` entram as seções geradas: **4. Resultado** (a nota e os gráficos das Figuras 11, 12 e 13 contra o artigo) e **5. Marcos da crise** (artigo, tentativa de origem e a sua, lado a lado).

## O formato comum: `series.npz`

- `dia`: os dias, contados a partir da enchente (o dia 0 é o da enchente). Um ano tem 360 dias.
- Uma matriz **rodadas × dias** para cada série da tabela abaixo.

A função `shelscape.formato.salvar(pasta, series, dia)` grava o arquivo e guarda só de um ano antes a quatro anos depois da enchente.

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

**\*** obrigatória. As oito séries da Figura 11 que terminam em `_average` (menos `parcela_rural`, que é uma só) também podem vir separadas, com `_villages` e `_cities` no lugar de `_average`. Série que a tentativa não mede fica de fora: o painel sai marcado "não medido" e não entra na nota.

Renda, preço e poupança podem estar em qualquer unidade de dinheiro, porque a comparação os iguala ao nível do artigo antes da enchente ([como comparamos](../docs/como_comparamos.md)). Consumo e percentuais são comparados como estão.

## Regras de convivência

- Não altere as pastas das outras tentativas nem o código comum para fazer a sua funcionar. Se precisar de uma regra nova no motor, acrescente-a como opção, com o comportamento atual como padrão.
- Use rodadas novas para conferir uma escolha: quem escolhe a melhor entre muitas variantes olhando as mesmas rodadas acaba acertando por sorte.
- Diga no relatório o que não foi rodado ou conferido.
