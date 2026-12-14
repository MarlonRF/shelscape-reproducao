"""Tentativa 6: o M1 em Python com uma regra mudada, a despensa é gasta antes da poupança.

Uso, na raiz do repositório (cerca de 2 minutos):
    python tentativas/06_despensa_primeiro/rodar.py
"""

from pathlib import Path

from shelscape.configuracao import ConfiguracaoSimulacao
from shelscape.formato import rodar_motor

# A única mudança: a compra mínima do dia passa de "1 kg, sempre" para "o que falta para a despensa de dez dias".
CONFIGURACAO = ConfiguracaoSimulacao.m1_referencia(
    nome="despensa_primeiro",
    demand_floor_mode="target_replenish",
)

if __name__ == "__main__":
    rodar_motor(Path(__file__).parent, CONFIGURACAO)
