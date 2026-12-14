"""Tentativa 1: executa o código do notebook, sem alterá-lo, e grava series.npz.

Uso, na raiz do repositório (cerca de 1 minuto):
    python tentativas/01_python_texto_do_artigo/rodar.py
"""

import copy
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import numpy as np
import pandas as pd

from shelscape.formato import DIRECOES, GRUPOS, QUINTIS, salvar

PASTA = Path(__file__).parent
SEMENTES = range(10)

# Células de código do notebook até o aquecimento de seis anos (célula 58).
ns: dict = {}
for i, cel in enumerate(json.loads((PASTA / "naqvi_rehm_2014_shelscape.ipynb").read_text(encoding="utf8"))["cells"][:59]):
    if cel["cell_type"] == "code":
        exec(compile("".join(cel["source"]), f"celula_{i}", "exec"), ns)
rural = ns["burn"].groupby("seed")["rural"].mean().mean()
assert abs(ns["C_min"] - 0.1713) < 5e-4 and abs(rural - 75.54) < 0.2, "o notebook não reproduz o aquecimento registrado"

# Cenário-base da célula 69: enchente de 70% logo após o aquecimento.
pre, dias = ns["PRE"], ns["PRE"] + ns["POST"]
rodadas = [ns["run"](copy.deepcopy(ns["snaps"][s]), 1000 + s, dias, shock=0.7, t0=pre)[0] for s in SEMENTES]
z = {c: np.array([r[c].to_numpy(float) for r in rodadas]) for c in rodadas[0].columns}

# Para o formato comum. Os fluxos de migração são diários e recebem a média móvel de 15 dias do notebook.
movel = lambda a: pd.DataFrame(a.T).rolling(15, center=True, min_periods=1).mean().to_numpy().T
s = {"parcela_rural": z["rural"]}
for g, a in zip(GRUPOS, ("avg", "vill", "city")):
    s.update({"renda_nominal_" + g: z["inc_" + a], "consumo_alimento_" + g: z["kcal_" + a],
              "preco_alimento_" + g: z["price_" + a], "trabalhadores_com_fome_" + g: z["starv_" + a],
              "renda_poupada_" + g: z["saved_" + a], "poupanca_acumulada_" + g: z["money_" + a]})
for d, k in zip(DIRECOES, ("mig", "VC", "VV", "CV", "CC")):
    s["migracao_" + d] = movel(z[k])
for i, q in enumerate(QUINTIS, 1):  # faixas: grupos fixos pela poupança ao fim do aquecimento
    s["renda_quintil_" + q], s["consumo_quintil_" + q] = z[f"q{i}_inc"], z[f"q{i}_kcal"]
salvar(PASTA, s, np.arange(dias) - pre)
