"""Gera o modelo NetLogo, roda o experimento de experimento.xml e grava series.npz.

Precisa do NetLogo 6.4.0 (ver src/shelscape/netlogo.py). Uso, na raiz do repositório:
    python tentativas/04_m1_quatro_regras/rodar.py
"""

from pathlib import Path

from shelscape.netlogo import rodar

rodar(Path(__file__).parent)
