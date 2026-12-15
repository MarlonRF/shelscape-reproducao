# Arquivos do NetLogo

O [NetLogo](https://www.netlogo.org/) é o programa em que os autores escreveram o modelo. Neste repositório, ele só é necessário para **rodar de novo as simulações das tentativas 3 e 4**. Como os resultados dessas tentativas já estão guardados (`series.npz`), os relatórios, o placar e os testes funcionam sem ele.

## O que tem nesta pasta

- `original_2017/` — o programa publicado pelos autores, **sem nenhuma alteração**. É a versão pública do modelo SHELscape que acompanha o artigo: Naqvi, A. (2017). "Deep Impact: Geo-simulations as a policy toolkit for natural disasters". *World Development*. doi:10.1016/j.worlddev.2017.05.015. O `README.txt` daquela pasta é o dos autores e pede a citação desse artigo a quem usar o modelo.
- `config_2014/` — o mesmo programa com o mundo do artigo de 2014 (nove vilas, três cidades, enchente) e interruptores para as regras testadas. **É gerado**, não se edita à mão: `python -m shelscape.gerador_netlogo` aplica as alterações de `src/shelscape/gerador_netlogo.py` sobre o original. No arquivo gerado, as linhas alteradas levam a marca `[2014]`.

## Como instalar o NetLogo 6.4.0

Recomenda-se a versão **6.4.0**, a única testada.

1. Baixe o instalador para Windows de 64 bits: https://downloads.netlogo.org/6.4.0/NetLogo-6.4.0-64.msi
2. Instale com as opções padrão. O programa vai para `C:\Program Files\NetLogo 6.4.0`.
3. Rode uma tentativa, na raiz do repositório:

```
python tentativas/04_m1_quatro_regras/rodar.py
```

A execução leva cerca de nove minutos, refaz o `series.npz` da tentativa e não abre janelas.

**Sem permissão de administrador**, é possível apenas extrair o instalador (PowerShell, na pasta do arquivo baixado):

```
msiexec /a NetLogo-6.4.0-64.msi /qn TARGETDIR="$env:LOCALAPPDATA\NetLogo-6.4.0"
```

## Onde o programa é procurado

O código ([src/shelscape/netlogo.py](../src/shelscape/netlogo.py)) procura o arquivo `NetLogo_Console.exe` nesta ordem:

1. na pasta indicada pela variável de ambiente `NETLOGO_DIR`;
2. em `C:\Program Files\NetLogo 6.4.0` (instalação padrão);
3. em `%LOCALAPPDATA%\NetLogo-6.4.0\PFiles\NetLogo 6.4.0` (extração sem administrador).

Se o NetLogo estiver em outra pasta, aponte a variável antes de rodar:

```
$env:NETLOGO_DIR = "D:\programas\NetLogo 6.4.0"       # PowerShell
set NETLOGO_DIR=D:\programas\NetLogo 6.4.0            # Prompt de Comando
```

## Limites

- **Só Windows.** Em Linux e macOS o NetLogo não traz o `NetLogo_Console.exe`, e o `rodar.py` das tentativas 3 e 4 não foi adaptado. As tentativas em Python (1, 2, 4b, 5 e 6) não dependem do sistema.
- **A instalação padrão não foi conferida.** As simulações deste repositório foram rodadas com o NetLogo extraído sem administrador (item 3 da lista acima). O caminho `C:\Program Files\NetLogo 6.4.0` vem da estrutura do instalador.

## Para abrir o modelo e ver a simulação na tela

Abra o NetLogo e, no menu File → Open, escolha `netlogo/config_2014/shelscape_2014.nlogo`. O botão `setup` monta o mundo e o `go` roda a simulação.
