"""Geometria da rede de 2014 (9 vilas, 3 cidades, 12 arestas) nas escalas 100 e 144,49."""

from __future__ import annotations

import math
from typing import Iterable

MAX_PX, MAX_PY = 90, 60
ROTACAO_GRAUS = 142.0

# Arestas da Tabela 7 (distâncias normalizadas): cada vila à sua cidade, cidades em triângulo.
ARESTA_VILA: dict[int, float] = {
    1: 0.349, 2: 0.250, 3: 0.266,
    4: 0.266, 5: 0.289, 6: 0.250,
    7: 0.294, 8: 0.289, 9: 0.208,
}
CIDADE_DA_VILA: dict[int, int] = {
    1: 10, 2: 10, 3: 10,
    4: 11, 5: 11, 6: 11,
    7: 12, 8: 12, 9: 12,
}
ARESTA_CIDADE: dict[tuple[int, int], float] = {
    (10, 11): 0.346,
    (10, 12): 0.285,
    (11, 12): 0.417,
}

# Matriz publicada (Tabela 7), triângulo inferior, ordem v1..v9, c1..c3.
TABELA_7: list[list[float]] = [
    [0],
    [0.598, 0],
    [0.614, 0.515, 0],
    [0.960, 0.861, 0.878, 0],
    [0.984, 0.885, 0.901, 0.555, 0],
    [0.944, 0.845, 0.861, 0.515, 0.593, 0],
    [0.927, 0.828, 0.845, 0.997, 1.000, 0.961, 0],
    [0.923, 0.824, 0.840, 0.972, 0.995, 0.956, 0.583, 0],
    [0.841, 0.742, 0.759, 0.891, 0.914, 0.875, 0.501, 0.497, 0],
    [0.349, 0.250, 0.266, 0.612, 0.635, 0.596, 0.579, 0.574, 0.493, 0],
    [0.695, 0.596, 0.612, 0.266, 0.289, 0.250, 0.711, 0.706, 0.625, 0.346, 0],
    [0.634, 0.535, 0.551, 0.683, 0.706, 0.667, 0.294, 0.289, 0.208, 0.285, 0.417, 0],
]
# Duas células publicadas que não fecham com a soma das arestas (erro tipográfico de 2014).
CELULAS_COM_ERRO: set[tuple[int, int]] = {(6, 3), (5, 4)}  # (v7, v4) e (v6, v5) base 0


def arestas_2014() -> list[tuple[int, int, float]]:
    """Retorna as 12 arestas (no_a, no_b, distancia_normalizada)."""
    return [(v, c, ARESTA_VILA[v]) for v, c in CIDADE_DA_VILA.items()] + [
        (a, b, d) for (a, b), d in ARESTA_CIDADE.items()
    ]


def posicoes_2014(escala: float = 100.0, rotacao_graus: float = ROTACAO_GRAUS) -> dict[int, tuple[float, float]]:
    """Gera coordenadas (x, y) rotacionadas por 142 graus e centralizadas pelos extremos."""
    d12 = ARESTA_CIDADE[(10, 11)] * escala
    d13 = ARESTA_CIDADE[(10, 12)] * escala
    d23 = ARESTA_CIDADE[(11, 12)] * escala

    c1 = (0.0, 0.0)
    c2 = (d12, 0.0)
    x3 = (d13**2 - d23**2 + d12**2) / (2.0 * d12)
    c3 = (x3, -math.sqrt(d13**2 - x3**2))
    pos_bruta: dict[int, tuple[float, float]] = {10: c1, 11: c2, 12: c3}

    centro_tri = ((c1[0] + c2[0] + c3[0]) / 3.0, (c1[1] + c2[1] + c3[1]) / 3.0)
    for cidade in (10, 11, 12):
        cx, cy = pos_bruta[cidade]
        base = math.atan2(cy - centro_tri[1], cx - centro_tri[0])
        vilas = [v for v, c in CIDADE_DA_VILA.items() if c == cidade]
        for v, desvio in zip(vilas, (-0.75, 0.0, 0.75)):
            ang = base + desvio
            r = ARESTA_VILA[v] * escala
            pos_bruta[v] = (cx + r * math.cos(ang), cy + r * math.sin(ang))

    theta = math.radians(rotacao_graus)
    cos_t, sin_t = math.cos(theta), math.sin(theta)
    rot: dict[int, tuple[float, float]] = {
        k: (x * cos_t - y * sin_t, x * sin_t + y * cos_t)
        for k, (x, y) in pos_bruta.items()
    }
    xs = [p[0] for p in rot.values()]
    ys = [p[1] for p in rot.values()]
    mid_x = 0.5 * (min(xs) + max(xs))
    mid_y = 0.5 * (min(ys) + max(ys))
    return {k: (x - mid_x, y - mid_y) for k, (x, y) in rot.items()}


def _distancia_ponto_segmento(p: tuple[float, float], a: tuple[float, float], b: tuple[float, float]) -> float:
    ax, ay = a
    bx, by = b
    px, py = p
    t = max(0.0, min(1.0, ((px - ax) * (bx - ax) + (py - ay) * (by - ay)) / ((bx - ax) ** 2 + (by - ay) ** 2)))
    return math.hypot(px - (ax + t * (bx - ax)), py - (ay + t * (by - ay)))


def caminhos_minimos(escala: float = 1.0) -> dict[tuple[int, int], float]:
    """Calcula matriz 12x12 de caminhos mínimos (Floyd-Warshall) na escala informada."""
    ids = list(range(1, 13))
    inf = float("inf")
    dist = {(i, j): (0.0 if i == j else inf) for i in ids for j in ids}
    for a, b, d in arestas_2014():
        dist[a, b] = dist[b, a] = d * escala
    for k in ids:
        for i in ids:
            for j in ids:
                if dist[i, k] + dist[k, j] < dist[i, j]:
                    dist[i, j] = dist[i, k] + dist[k, j]
    return dist


def conferir_rede_2014(pos: dict[int, tuple[float, float]], escala: float) -> dict[str, float]:
    """Valida limites do mundo NetLogo, separação, ausência de colisões e aderência à Tabela 7."""
    max_abs_x = max(abs(x) for x, _ in pos.values())
    max_abs_y = max(abs(y) for _, y in pos.values())
    for k, (x, y) in pos.items():
        assert abs(x) < MAX_PX - 4 and abs(y) < MAX_PY - 4, f"local {k} fora do mundo: {x:.2f}, {y:.2f}"
        assert (round(x), round(y)) != (0, 0), f"local {k} muito proximo de (0, 0): {x:.2f}, {y:.2f}"

    ids = sorted(pos)
    min_dist_nos = min(
        math.dist(pos[i], pos[j])
        for i in ids
        for j in ids
        if i < j
    )
    assert min_dist_nos > 8.0, f"locais proximos demais: {min_dist_nos:.2f}"

    min_dist_estrada = float("inf")
    for a, b, d in arestas_2014():
        erro_aresta = abs(math.dist(pos[a], pos[b]) - d * escala)
        assert erro_aresta < 1e-6, f"comprimento errado da aresta {a}-{b}: {erro_aresta}"
        for k in ids:
            if k not in (a, b):
                dist_seg = _distancia_ponto_segmento(pos[k], pos[a], pos[b])
                min_dist_estrada = min(min_dist_estrada, dist_seg)
                assert dist_seg > 5.0, f"estrada {a}-{b} passa perto de {k}: {dist_seg:.2f}"

    dist = caminhos_minimos(escala=1.0)
    maximo = max(dist.values())
    assert abs(maximo - 1.0) < 1e-9, f"maior distancia deve ser 1.0, obtido {maximo}"

    for i, linha in enumerate(TABELA_7):
        for j, publicado in enumerate(linha):
            calculado = dist[ids[i], ids[j]]
            if (i, j) in CELULAS_COM_ERRO:
                assert abs(calculado - publicado) > 0.01
            else:
                assert abs(calculado - publicado) < 0.0015, (i, j, calculado, publicado)

    return {
        "escala": escala,
        "max_abs_x": max_abs_x,
        "max_abs_y": max_abs_y,
        "min_dist_nos": min_dist_nos,
        "min_dist_estrada": min_dist_estrada,
        "max_dist_normalizada": maximo,
    }


def escrever_arquivos_rede(destino: Iterable[tuple[str, float]] | None = None, pasta_saida=None) -> None:
    """Escreve arquivos location_* para uma ou mais escalas (útil para testes e NetLogo)."""
    from pathlib import Path

    if pasta_saida is None:
        return
    pasta = Path(pasta_saida)
    pasta.mkdir(parents=True, exist_ok=True)
    for sufixo, escala in destino or (("2014", 100.0),):
        pos = posicoes_2014(escala=escala)
        conferir_rede_2014(pos, escala=escala)
        vilas = [k for k in sorted(pos) if k <= 9]
        cidades = [k for k in sorted(pos) if k >= 10]
        linha = lambda k: f"{k}\t{pos[k][0] / MAX_PX:.7f}\t{pos[k][1] / MAX_PY:.7f}\n"
        (pasta / f"location_villages_{sufixo}.txt").write_text("".join(linha(k) for k in vilas), encoding="utf-8")
        (pasta / f"location_cities_{sufixo}.txt").write_text("".join(linha(k) for k in cidades), encoding="utf-8")
        (pasta / f"location_waypoints_{sufixo}.txt").write_text("", encoding="utf-8")
        (pasta / f"location_roads_{sufixo}.txt").write_text(
            "".join(f"{a}\t{b}\t0\n" for a, b, _ in arestas_2014()),
            encoding="utf-8",
        )


if __name__ == "__main__":
    import json

    for esc in (100.0, 144.49):
        p = posicoes_2014(escala=esc)
        res = conferir_rede_2014(p, escala=esc)
        print(json.dumps(res, ensure_ascii=False))
