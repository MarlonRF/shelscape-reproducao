"""Ponto de partida de uma tentativa nova: o M1 em Python (tentativa 4b), com o lugar de mudar parâmetros.

Uso, na raiz do repositório (cerca de 2 minutos):
    python tentativas/NN_minha_tentativa/rodar.py
"""

from pathlib import Path

from shelscape.configuracao import ConfiguracaoSimulacao
from shelscape.formato import rodar_motor

# Mude aqui. Todos os parâmetros e regras disponíveis estão em src/shelscape/configuracao.py.
# Exemplos: mig_per_tick=12, recovery_ticks=360, price_smoothing=0.1, wage_mode="revenue".
CONFIGURACAO = ConfiguracaoSimulacao.m1_referencia(
    nome="minha_tentativa",
)

if __name__ == "__main__":
    rodar_motor(Path(__file__).parent, CONFIGURACAO)
