"""M2: o M1 em Python com as três travas de conservação do alimento. Grava series.npz.

Uso, na raiz do repositório (cerca de 2 minutos):
    python tentativas/05_m2_sem_alimento_criado/rodar.py
"""

from pathlib import Path

from shelscape.configuracao import ConfiguracaoSimulacao
from shelscape.formato import rodar_motor

# Em relação ao M1: fix_sell_cap (ninguém vende o que não tem) e fix_buy_ration (compra limitada
# ao que há no mercado). O débito correto (fix_buy_debit) já vem do M1.
CONFIGURACAO = ConfiguracaoSimulacao.m2_conservacao()

if __name__ == "__main__":
    rodar_motor(Path(__file__).parent, CONFIGURACAO)
