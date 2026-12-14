"""M1 reescrito em Python, sem nenhuma mudança de regra ou parâmetro. Grava series.npz.

Uso, na raiz do repositório (cerca de 2 minutos):
    python tentativas/04b_m1_em_python/rodar.py
"""

from pathlib import Path

from shelscape.configuracao import ConfiguracaoSimulacao
from shelscape.formato import rodar_motor

CONFIGURACAO = ConfiguracaoSimulacao.m1_referencia()

if __name__ == "__main__":
    rodar_motor(Path(__file__).parent, CONFIGURACAO)
