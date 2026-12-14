"""Roda uma tentativa em NetLogo (modelo de 2017 com o mundo de 2014) e converte a saída para o formato comum.

Precisa do NetLogo 6.4.0 no Windows. A pasta que contém NetLogo_Console.exe é procurada na variável de
ambiente NETLOGO_DIR, depois em C:/Program Files/NetLogo 6.4.0 e em %LOCALAPPDATA%/NetLogo-6.4.0/PFiles/NetLogo 6.4.0.
"""

import os
import subprocess
from pathlib import Path
from xml.etree import ElementTree as ET

import numpy as np
import pandas as pd

from shelscape.formato import DIRECOES, GRUPOS, KCAL, QUINTIS, empilhar, pct, salvar
from shelscape.gerador_netlogo import ARQUIVO_MODELO_2014, gerar_config_2014

DIA_DA_ENCHENTE = 2160


def ler_tabela(arquivo) -> list[np.ndarray]:
    """Tabela do BehaviorSpace → uma matriz métricas × dias por rodada, sem a linha de preparação."""
    b = pd.read_csv(arquivo, skiprows=6)
    i = list(b.columns).index("[step]")
    return [g.sort_values("[step]").iloc[1:, i:].to_numpy(float).T for _, g in b.groupby("[run number]")]


def series(x: np.ndarray, rastro: pd.DataFrame) -> dict:
    """Métricas de uma rodada (na ordem de `experimento.xml`) e o rastro diário → séries do formato comum.

    A população rural vem do saldo de partidas e chegadas, porque o registro de localização do
    modelo perde parte dos trabalhadores em viagem.
    """
    s = {"parcela_rural": (750 + np.cumsum(x[48] - x[46]) + x[6] - x[8]) / 10}
    for i, g in enumerate(GRUPOS):
        retirada, gasto, deposito, renda = x[21 + 4 * i:25 + 4 * i]
        s.update({"renda_nominal_" + g: x[10 + i], "consumo_alimento_" + g: x[14 + i] * KCAL,
                  "preco_alimento_" + g: x[17 + i], "consumo_financiado_poupanca_" + g: pct(retirada, retirada + gasto),
                  "trabalhadores_com_fome_" + g: pct(x[33 + i], x[1 + i]), "renda_poupada_" + g: pct(deposito, renda),
                  "poupanca_acumulada_" + g: x[37 + i]})
    for i, d in enumerate(DIRECOES):
        s["migracao_" + d] = pct(x[5 + i], x[1])
    for i, q in enumerate(QUINTIS, 1):
        s["renda_quintil_" + q] = rastro[f"pctile_inc_{20 * i}"].to_numpy(float)
        s["consumo_quintil_" + q] = rastro[f"pctile_cons_{20 * i}"].to_numpy(float) * KCAL
    return s


def converter(pasta, pares: list) -> None:
    """Pares (tabela de uma rodada, rastro da mesma rodada) → `series.npz` na pasta da tentativa."""
    rodadas = [series(ler_tabela(tabela)[0], pd.read_csv(rastro)) for tabela, rastro in pares]
    salvar(pasta, empilhar(rodadas), np.arange(rodadas[0]["parcela_rural"].size) - DIA_DA_ENCHENTE)


def pasta_do_netlogo() -> Path:
    candidatas = [os.environ.get("NETLOGO_DIR"), Path(os.environ.get("ProgramFiles", "C:/Program Files")) / "NetLogo 6.4.0",
                  Path(os.environ.get("LOCALAPPDATA", "")) / "NetLogo-6.4.0/PFiles/NetLogo 6.4.0"]
    for c in candidatas:
        if c and (Path(c) / "NetLogo_Console.exe").exists():
            return Path(c)
    raise SystemExit("NetLogo 6.4.0 não encontrado. Instale-o ou aponte a variável NETLOGO_DIR para a pasta que contém "
                     "NetLogo_Console.exe. Veja netlogo/README.md.")


def rodar(pasta) -> None:
    """Gera o modelo, roda o experimento de `pasta/experimento.xml` e grava `series.npz`."""
    pasta = Path(pasta).resolve()
    netlogo = pasta_do_netlogo()
    trabalho = pasta / "_trabalho"
    gerar_config_2014(destino=trabalho)
    nome = ET.parse(pasta / "experimento.xml").find("experiment").get("name")
    # O modelo lê os arquivos do mapa pelo caminho relativo: roda de dentro da pasta dele.
    subprocess.run([str(netlogo / "NetLogo_Console.exe"), "--headless", "--model", ARQUIVO_MODELO_2014,
                    "--setup-file", str(pasta / "experimento.xml"), "--experiment", nome,
                    "--table", "tabela.csv", "--threads", "8"], cwd=trabalho, check=True)
    tabelas = ler_tabela(trabalho / "tabela.csv")
    rodadas = [series(x, pd.read_csv(next(trabalho.glob(f"trace_series_*_s{i}.csv")))) for i, x in enumerate(tabelas)]
    salvar(pasta, empilhar(rodadas), np.arange(rodadas[0]["parcela_rural"].size) - DIA_DA_ENCHENTE)
