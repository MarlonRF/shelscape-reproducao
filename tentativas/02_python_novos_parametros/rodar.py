"""Tentativa 2: executa as funções do notebook, sem alterá-lo, e grava series.npz.

Uso, na raiz do repositório (cerca de 1 minuto):
    python tentativas/02_python_novos_parametros/rodar.py
"""

import ast
import contextlib
import io
import json
from pathlib import Path

import numpy as np
import pandas as pd

from shelscape.formato import DIRECOES, QUINTIS, pct, salvar

PASTA = Path(__file__).parent
SEMENTES = range(10)
CELULAS = (4, 9, 11, 14, 17, 20, 23, 26, 29)  # parâmetros P e funções do modelo
INTEIRAS = {4, 9, 29}  # das demais células só entram as funções, sem os testes e gráficos

celulas = json.loads((PASTA / "modelo_naqvi_rehm_2014.ipynb").read_text(encoding="utf8"))["cells"]
ns: dict = {"np": np}
for i in CELULAS:
    arvore = ast.parse("".join(celulas[i]["source"]))
    if i not in INTEIRAS:
        arvore.body = [n for n in arvore.body if isinstance(n, ast.FunctionDef)]
    with contextlib.redirect_stdout(io.StringIO()):
        exec(compile(arvore, f"celula_{i}", "exec"), ns)
P, simular = ns["P"], ns["simular"]

rodadas = [simular(P, semente=s) for s in SEMENTES]
z = {k: np.array([r[k] for r in rodadas], float) for k in rodadas[0]}

# Para o formato comum. Esta tentativa não mede renda por faixa nem preço por local.
movel = lambda a: pd.DataFrame(a.T).rolling(15, center=True, min_periods=1).mean().to_numpy().T
fluxo = 100 * z["migracao"] / P["n_trabalhadores"]  # colunas: vila-cidade, cidade-vila, vila-vila, cidade-cidade
gasto = z["renda"] * (1 - z["taxa_poupanca"] - 0.05)  # gasto com alimento, pela definição de taxa_poupanca
s = {"renda_nominal_average": z["renda"], "renda_nominal_villages": z["renda_vilas"],
     "renda_nominal_cities": z["renda_cidades"], "consumo_alimento_average": z["consumo"] * 1730,
     "preco_alimento_average": z["preco"], "parcela_rural": 100 * z["rural"],
     "consumo_financiado_poupanca_average": pct(z["consumo_poupanca"], gasto),
     "trabalhadores_com_fome_average": 100 * z["fome"], "renda_poupada_average": 100 * z["taxa_poupanca"].clip(min=0),
     "poupanca_acumulada_average": z["dinheiro"], "migracao_overall": movel(fluxo.sum(axis=2))}
for d, i in zip(DIRECOES[1:], (0, 2, 1, 3)):
    s["migracao_" + d] = movel(fluxo[..., i])
for i, q in enumerate(QUINTIS):  # faixas: grupos fixos pela renda na véspera da enchente
    s["consumo_quintil_" + q] = z["consumo_quintil"][..., i] * 1730
salvar(PASTA, s, np.arange(z["consumo"].shape[1]) - P["dias_aquecimento"])
