"""Formato comum das séries de uma tentativa (`series.npz`) e conversão do motor em Python.

Uma tentativa entrega `dia` (dias contados a partir da enchente) e, para cada série, uma matriz
rodadas × dias. Os nomes são os de `dados/alvos_2014.csv` (ver `tentativas/README.md`).
"""

from pathlib import Path

import numpy as np

GRUPOS = ("average", "villages", "cities")
QUINTIS = ("q1_0_20", "q2_20_40", "q3_40_60_legenda_50_60", "q4_60_80", "q5_80_100")
DIRECOES = ("overall", "vill_city", "vill_vill", "city_vill", "city_city")
KCAL = 1730 / 7  # kcal por unidade interna de trigo; 7 unidades = 1 kg = 1.730 kcal
JANELA = (-360, 1440)  # dias guardados: um ano antes da enchente até quatro anos depois
OBRIGATORIAS = ("renda_nominal_average", "consumo_alimento_average", "preco_alimento_average", "parcela_rural",
                "trabalhadores_com_fome_average", "renda_poupada_average", "poupanca_acumulada_average",
                "migracao_overall")


def pct(num: np.ndarray, den: np.ndarray) -> np.ndarray:
    return np.divide(100 * num, den, out=np.zeros_like(num, dtype=float), where=den > 0)


def empilhar(rodadas: list) -> dict:
    """Lista de rodadas (dicionários de séries diárias) → dicionário de matrizes rodadas × dias."""
    return {k: np.array([r[k] for r in rodadas], float) for k in rodadas[0]}


def salvar(pasta, series: dict, dia) -> None:
    """Grava `series.npz` na pasta da tentativa, só com os dias da janela."""
    faltam = [k for k in OBRIGATORIAS if k not in series]
    assert not faltam, f"séries obrigatórias ausentes: {faltam}"
    dia = np.asarray(dia)
    m = (dia >= JANELA[0]) & (dia < JANELA[1])
    np.savez_compressed(Path(pasta) / "series.npz", dia=dia[m].astype(np.int32),
                        **{k: np.asarray(v, np.float32)[:, m] for k, v in series.items()})


def carregar(pasta) -> tuple[dict, np.ndarray]:
    with np.load(Path(pasta) / "series.npz") as z:
        return {k: z[k].astype(float) for k in z.files if k != "dia"}, z["dia"].astype(int)


def do_motor(r: dict) -> dict:
    """Resultado de `shelscape.motor.simular` → séries diárias com os nomes do formato comum."""
    p = {**r["series_diarias"], **r["distribuicoes"]}
    s = {"parcela_rural": (750 + np.cumsum(p["mig_out_cv"] - p["mig_out_vc"]) + p["n_mig_vc"] - p["n_mig_cv"]) / 10}
    for g, suf, n in zip(GRUPOS, ("", "_vil", "_cid"), ("n_workers", "n_village", "n_city")):
        retirada, gasto = p["sum_savetransfer" + suf], p["sum_incfood" + suf]
        s.update({"renda_nominal_" + g: p["mean_income" + suf], "consumo_alimento_" + g: p["mean_cons_wheat" + suf] * KCAL,
                  "preco_alimento_" + g: p["mean_wheat_price" + suf],
                  "consumo_financiado_poupanca_" + g: pct(retirada, retirada + gasto),
                  "trabalhadores_com_fome_" + g: pct(p["n_starving" + suf], p[n]),
                  "renda_poupada_" + g: pct(p["sum_incsave" + suf], p["sum_income" + suf]),
                  "poupanca_acumulada_" + g: p["mean_savings" + suf]})
    for d, k in zip(DIRECOES, ("n_migrating", "n_mig_vc", "n_mig_vv", "n_mig_cv", "n_mig_cc")):
        s["migracao_" + d] = pct(p[k], p["n_workers"])
    for i, q in enumerate(QUINTIS):
        s["renda_quintil_" + q], s["consumo_quintil_" + q] = p["pctile_inc"][:, i], p["pctile_cons"][:, i] * KCAL
    return s


def rodar_motor(pasta, cfg, sementes=range(100, 110)) -> None:
    """Roda o motor em Python com `cfg`, uma vez por semente, e grava `series.npz` na pasta."""
    from concurrent.futures import ProcessPoolExecutor

    from shelscape.motor import simular

    with ProcessPoolExecutor() as pool:
        rodadas = list(pool.map(simular, [cfg] * len(sementes), sementes))
    salvar(pasta, empilhar([do_motor(r) for r in rodadas]), np.arange(cfg.passos) - cfg.shock_tick)
