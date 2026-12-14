"""Testes do código comum: a comparação, o motor em Python e o mapa de 2014."""

import numpy as np

from shelscape import comparar
from shelscape.configuracao import ConfiguracaoSimulacao
from shelscape.motor import simular
from shelscape.rede_2014 import caminhos_minimos, conferir_rede_2014, posicoes_2014


def test_o_artigo_tem_erro_zero_e_a_regua_22():
    artigo = {k: v[None] for k, (_, v) in comparar.alvos().items()}
    assert comparar.erros(artigo)["geral"] == 0
    assert abs(comparar.erros(comparar.regua())["geral"] - 22.3) < 0.05


def test_tentativas_guardadas_tem_o_erro_registrado():
    """As séries versionadas das tentativas continuam dando os erros médios do README."""
    registrados = {"01": 19.1, "02": 15.9, "03": 11.1, "04": 8.8, "04b": 9.7, "05": 57.6, "06": 8.4}
    for pasta in sorted(comparar.TENTATIVAS.iterdir()):
        numero = pasta.name.split("_")[0]
        if numero in registrados:
            e = comparar.medir(pasta)["erros"]
            assert abs(e["geral"] - registrados[numero]) < 0.05, pasta.name
            if numero == "04":  # o exemplo de docs/como_comparamos.md
                assert comparar.na_unidade(e, "11f") == "9,8 pontos" and comparar.na_unidade(e, "11a") == "0,023 dólar por dia"


def test_motor_repete_com_a_mesma_semente():
    cfg = ConfiguracaoSimulacao.m1_referencia(passos=80, shock_tick=30, recovery_ticks=20)
    r1, r2 = simular(cfg, 42), simular(cfg, 42)
    for k in r1["series_diarias"]:
        assert np.array_equal(r1["series_diarias"][k], r2["series_diarias"][k]), k


def test_m2_conserva_alimento_e_dinheiro():
    cfg = ConfiguracaoSimulacao.m2_conservacao(passos=250, shock_tick=80, recovery_ticks=100, total_workers=300)
    residuos = simular(cfg, 100)["residuos"]
    assert max(residuos[f"max_abs_{k}_residuo"] for k in ("w", "g", "sav")) < 1e-8
    assert residuos["total_w_mkt_shortfall"] == 0.0 and residuos["total_w_sell_excess"] < 1e-8


def test_mapa_de_2014():
    for escala in (100.0, 144.49):
        info = conferir_rede_2014(posicoes_2014(escala=escala), escala=escala)
        assert info["max_abs_x"] < 86.0 and info["max_abs_y"] < 56.0
        assert info["min_dist_nos"] > 8.0 and info["min_dist_estrada"] > 5.0
        assert abs(info["max_dist_normalizada"] - 1.0) < 1e-9
    dist = caminhos_minimos(escala=1.0)
    assert abs(dist[5, 7] - 1.0) < 1e-9 and abs(dist[1, 10] - 0.349) < 1e-9
