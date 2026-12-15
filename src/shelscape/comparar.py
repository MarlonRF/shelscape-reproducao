"""Compara as séries de cada tentativa com os gráficos do artigo de 2014.

    python -m shelscape.comparar                      refaz todos os relatórios e o placar
    python -m shelscape.comparar tentativas/04_m1...  refaz o relatório de uma tentativa e o placar

Lê `series.npz` e `descricao.md` de cada pasta de `tentativas/` e escreve `figuras/` e `RELATORIO.md`
nela, mais `PLACAR.md` e `placar.png` na raiz.
"""

import csv
import re
import sys
import textwrap
import warnings
from collections import defaultdict
from functools import lru_cache
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from shelscape.formato import DIRECOES, QUINTIS, carregar

RAIZ = Path(__file__).resolve().parents[2]
TENTATIVAS = RAIZ / "tentativas"
MARCADOR = "<!-- resultados -->"
PAINEIS = ("11a", "11b", "11c", "11d", "11e", "11f", "11g", "11h", "12a", "12b", "13")
NOMES_PAINEL = {
    "11a": "Renda", "11b": "Consumo de alimento", "11c": "Preço do alimento", "11d": "População rural",
    "11e": "Consumo pago com poupança", "11f": "Trabalhadores com fome", "11g": "Renda poupada",
    "11h": "Poupança acumulada", "12a": "Renda por faixa", "12b": "Consumo por faixa", "13": "Migração",
}
# Altura do eixo de cada gráfico do artigo, usada para pôr todas as distâncias na mesma escala.
ALTURA_EIXO = {"11a": 0.20, "11b": 1500.0, "11c": 0.20, "11d": 40.0, "11e": 60.0, "11f": 100.0, "11g": 8.0,
               "11h": 50.0, "12a": 0.40, "12b": 4000.0, "13": 4.0}
UNIDADE = {"11a": "dólar por dia", "11b": "kcal por dia", "11c": "dólar por kg", "11d": "pontos", "11e": "pontos",
           "11f": "pontos", "11g": "pontos", "11h": "dólares", "12a": "dólar por dia", "12b": "kcal por dia", "13": "pontos"}
FIG11 = [("11a", "renda_nominal", "a) Renda, USD/dia"), ("11b", "consumo_alimento", "b) Consumo, kcal/dia"),
         ("11c", "preco_alimento", "c) Preço, USD/kg"), ("11d", "parcela_rural", "d) População rural, %"),
         ("11e", "consumo_financiado_poupanca", "e) Pago com poupança, %"),
         ("11f", "trabalhadores_com_fome", "f) Com fome, %"), ("11g", "renda_poupada", "g) Renda poupada, %"),
         ("11h", "poupanca_acumulada", "h) Poupança, USD")]
NOMES_DIRECAO = ["Total", "Da vila para a cidade", "Entre vilas", "Da cidade para a vila", "Entre cidades"]
AZUL, LARANJA, TINTA, FRACO, GRADE = "#257de0", "#f47230", "#191919", "#666666", "#eeeeee"


# ---------------------------------------------------------------- o artigo

@lru_cache
def alvos() -> dict:
    """Pontos mensais lidos dos gráficos do artigo: {(painel, série): (anos, valores)}."""
    grupos = defaultdict(list)
    with (RAIZ / "dados" / "alvos_2014.csv").open(encoding="utf8", newline="") as arq:
        for linha in csv.DictReader(arq):
            if linha["uso_experimental"] == "identificacao_c5" and "tipo=mensal" in linha["incerteza"]:
                grupos[linha["painel"], linha["serie"]].append((float(linha["tempo"]), float(linha["valor"])))
    res = {k: tuple(np.array(sorted(v)).T) for k, v in grupos.items()}
    assert len(res) == 37 and sum(len(t) for t, _ in res.values()) == 1435, "alvos_2014.csv foi alterado"
    return res


def series_do_artigo() -> tuple[dict, np.ndarray]:
    """Os pontos mensais do artigo, interpolados por dia, para medir nele os mesmos marcos."""
    dia = np.arange(-30, 1110)
    return {n: np.interp(dia / 360, t, v)[None] for (_, n), (t, v) in alvos().items()}, dia


def regua() -> dict:
    """Curvas de quem finge que a enchente não aconteceu: cada série parada no nível de antes."""
    return {k: np.full((1, len(v)), v[t <= 0].mean()) for k, (t, v) in alvos().items()}


# ---------------------------------------------------------------- medidas

def ajustar(s: dict, dia: np.ndarray) -> dict:
    """Leva séries diárias (rodadas × dias) aos meses e unidades dos gráficos do artigo.

    Renda, poupança e preço são igualados ao nível do artigo antes da enchente, porque o artigo
    não informa a conversão para dólares. Consumo em kcal e percentuais ficam como saem da simulação.
    """
    anos, pre = dia / 360, (dia >= -90) & (dia < 0)
    escala = {}
    for painel, nome, destinos in (("11a", "renda_nominal_average", ("11a", "11h", "12a")),
                                   ("11c", "preco_alimento_average", ("11c",))):
        t, v = alvos()[painel, nome]
        for destino in destinos:
            escala[destino] = v[t <= 0].mean() / s[nome][:, pre].mean(axis=1, keepdims=True)
    return {(p, n): np.array([np.interp(t, anos, linha) for linha in s[n]]) * escala.get(p, 1)
            for (p, n), (t, _) in alvos().items() if n in s}


def erros(curv: dict) -> dict:
    """Erro médio (erro absoluto médio) em relação ao gráfico do artigo, em % da altura do eixo.

    Por painel (média das suas curvas), por figura (`fig11`, `fig12`, `fig13`: média dos seus painéis)
    e `geral` (média das três figuras). A conta passo a passo está em docs/como_comparamos.md.
    """
    e = {p: [] for p in PAINEIS}
    for (p, n), (_, v) in alvos().items():
        if (p, n) in curv:
            e[p].append(100 * np.nanmean(np.abs(curv[p, n] - v)) / ALTURA_EIXO[p])
    e = {p: float(np.mean(v)) if v else np.nan for p, v in e.items()}
    for f in ("11", "12", "13"):
        e["fig" + f] = float(np.nanmean([e[p] for p in PAINEIS if p.startswith(f)]))
    e["geral"] = float(np.mean([e["fig11"], e["fig12"], e["fig13"]]))
    return e


def marcos(s: dict, dia: np.ndarray) -> dict:
    """Situação antes da enchente e marcos da crise nos 3,08 anos cobertos pelo artigo, média das rodadas."""
    pre, pos = (dia >= -90) & (dia < 0), (dia >= 0) & (dia < 1110)
    d0 = dia[pos]
    kcal, fome, preco = s["consumo_alimento_average"], s["trabalhadores_com_fome_average"], s["preco_alimento_average"]
    renda, rural, poup = s["renda_nominal_average"], s["parcela_rural"], s["poupanca_acumulada_average"]
    renda0, abaixo, pouco = renda[:, pre].mean(1), kcal[:, pos] < 1730, poup[:, pos] < 0.1 * poup[:, pre][:, -1:]
    m = {"Consumo antes, kcal por dia": kcal[:, pre].mean(1), "Pessoas com fome antes, %": fome[:, pre].mean(1),
         "População rural antes, %": rural[:, pre].mean(1), "Poupança antes, em dias de renda": poup[:, pre][:, -1] / renda0,
         "Renda poupada antes, %": s["renda_poupada_average"][:, pre].mean(1),
         "Dias até o consumo médio ficar abaixo de 1.730 kcal": np.where(abaixo.any(1), d0[abaixo.argmax(1)], np.nan),
         "Dias até a poupança cair a um décimo": np.where(pouco.any(1), d0[pouco.argmax(1)], np.nan),
         "Consumo mínimo, kcal por dia": kcal[:, pos].min(1), "Dia do consumo mínimo": d0[kcal[:, pos].argmin(1)],
         "Pico de pessoas com fome, %": fome[:, pos].max(1), "Dia do pico de fome": d0[fome[:, pos].argmax(1)],
         "Fome média em 3,08 anos, %": fome[:, pos].mean(1),
         "Queda máxima da renda, %": 100 * (1 - renda[:, pos].min(1) / renda0),
         "Alta máxima do preço, %": 100 * (preco[:, pos].max(1) / preco[:, pre].mean(1) - 1),
         "População rural mínima, %": rural[:, pos].min(1),
         "Pico de migração, %": s["migracao_overall"][:, pos].max(1),
         "Migração média em 3,08 anos, %": s["migracao_overall"][:, pos].mean(1)}
    return {k: float(np.nanmean(v)) if np.isfinite(v).any() else np.nan for k, v in m.items()}


# ---------------------------------------------------------------- figuras

def _estilo() -> None:
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.spines.top": False,
                         "axes.spines.right": False, "axes.edgecolor": "#cccccc", "axes.labelcolor": FRACO,
                         "xtick.color": FRACO, "ytick.color": FRACO, "axes.titlesize": 11, "axes.titleweight": "bold",
                         "axes.titlelocation": "left", "axes.titlepad": 10, "legend.frameon": False,
                         "figure.facecolor": "white", "savefig.dpi": 150})


def _salvar(fig, arquivo: Path) -> None:
    arquivo.parent.mkdir(exist_ok=True)
    fig.savefig(arquivo, bbox_inches="tight")
    plt.close(fig)


def _painel(ax, curv: dict, chave: tuple, nome: str, ylim: tuple | None = None) -> None:
    t, v = alvos()[chave]
    faixa = v.max() - v.min()
    piso, teto = ylim or (v.min() - 0.6 * faixa, v.max() + 0.9 * faixa)
    lo, hi = v.min(), v.max()
    if chave in curv:
        mat = curv[chave]
        media = np.nanmean(mat, axis=0)
        ax.fill_between(t, np.nanmin(mat, axis=0), np.nanmax(mat, axis=0), color=AZUL, alpha=0.18, lw=0)
        ax.plot(t, media, color=AZUL, lw=2, label=nome)
        lo, hi = min(lo, np.nanmin(media)), max(hi, np.nanmax(media))
        if np.nanmax(media) > teto:
            ax.text(0.97, 0.96, f"fora da escala:\nmáximo {np.nanmax(media):.3g}".replace(".", ","), transform=ax.transAxes,
                    ha="right", va="top", fontsize=8, color=FRACO)
    else:
        ax.text(0.97, 0.96, "não medido\nnesta tentativa", transform=ax.transAxes, ha="right", va="top",
                fontsize=8.5, color=FRACO, bbox=dict(facecolor="white", edgecolor="none", pad=1.5))
    ax.plot(t, v, color=LARANJA, lw=1.3, marker="o", ms=3, label="Artigo de 2014")
    margem = 0.08 * (min(hi, teto) - max(lo, piso))
    ax.set_ylim(ylim or (max(lo, piso) - margem, min(hi, teto) + margem))
    ax.set_xlim(-0.15, 3.15)
    ax.set_xticks([0, 1, 2, 3])
    ax.grid(axis="y", color=GRADE)
    ax.set_axisbelow(True)
    ax.tick_params(length=0)


def _legenda(fig, ax, y: float = 1.0) -> None:
    alcas, rotulos = ax.get_legend_handles_labels()
    ordem = sorted(range(len(rotulos)), key=lambda i: rotulos[i] != "Artigo de 2014")
    fig.legend([alcas[i] for i in ordem], [rotulos[i] for i in ordem], loc="lower left", ncol=2,
               bbox_to_anchor=(0.06, y), fontsize=10)


def figuras(curv: dict, nome: str, destino: Path) -> list[tuple[str, str]]:
    """Um conjunto de figuras por tentativa. Devolve [(título, arquivo)] na ordem do relatório."""
    chave = lambda p, prefixo, g: (p, prefixo if p == "11d" else f"{prefixo}_{g}")
    feitas = [("Figura 11 do artigo: médias de todos os trabalhadores", "fig11.png")]

    fig, eixos = plt.subplots(2, 4, figsize=(14, 6.2), gridspec_kw={"hspace": 0.42, "wspace": 0.3})
    for ax, (p, prefixo, titulo) in zip(eixos.flat, FIG11):
        _painel(ax, curv, chave(p, prefixo, "average"), nome)
        if p == "11b":
            ax.axhline(1730, color=FRACO, lw=1, ls=(0, (2, 3)))
        ax.set_title(titulo, fontsize=10)
    for ax in eixos[1]:
        ax.set_xlabel("Anos desde a enchente")
    _legenda(fig, next(ax for ax in eixos.flat if len(ax.lines) > 1), 0.93)
    _salvar(fig, destino / "fig11.png")

    if ("11b", "consumo_alimento_villages") in curv:
        feitas.append(("Figura 11 do artigo: vilas e cidades em separado", "fig11_vilas_cidades.png"))
        fig, eixos = plt.subplots(4, 4, figsize=(14, 12.4), gridspec_kw={"hspace": 0.5, "wspace": 0.3})
        for bloco, (g, rotulo) in enumerate((("villages", "Vilas"), ("cities", "Cidades"))):
            for ax, (p, prefixo, titulo) in zip(eixos[2 * bloco:2 * bloco + 2].flat, [f for f in FIG11 if f[0] != "11d"]):
                _painel(ax, curv, chave(p, prefixo, g), nome)
                if p == "11b":
                    ax.axhline(1730, color=FRACO, lw=1, ls=(0, (2, 3)))
                ax.set_title(f"{rotulo} · {titulo}", fontsize=10)
            eixos[2 * bloco + 1, 3].set_axis_off()
        for ax in eixos[3, :3]:
            ax.set_xlabel("Anos desde a enchente")
        _legenda(fig, eixos[0, 0], 0.9)
        _salvar(fig, destino / "fig11_vilas_cidades.png")

    feitas.append(("Figura 12 do artigo: renda e consumo em cinco faixas de renda", "fig12.png"))
    fig, eixos = plt.subplots(2, 5, figsize=(14, 5.6), sharex=True, gridspec_kw={"hspace": 0.35, "wspace": 0.32})
    for i, (p, prefixo, unidade) in enumerate((("12a", "renda", "Renda, USD por dia"), ("12b", "consumo", "Consumo, kcal por dia"))):
        for k, q in enumerate(QUINTIS):
            ax = eixos[i, k]
            _painel(ax, curv, (p, f"{prefixo}_quintil_{q}"), nome)
            if i == 1:
                ax.axhline(1730, color=FRACO, lw=1, ls=(0, (2, 3)))
                ax.set_xlabel("Anos desde a enchente")
            ax.set_title(("a) " if i == 0 else "b) ") + ("0–20", "20–40", "40–60", "60–80", "80–100")[k], fontsize=10)
        eixos[i, 0].set_ylabel(unidade)
    _legenda(fig, next((ax for ax in eixos.flat if len(ax.lines) > 1), eixos[0, 0]), 0.93)
    _salvar(fig, destino / "fig12.png")

    feitas.append(("Figura 13 do artigo: pessoas migrando, por direção", "fig13.png"))
    fig, eixos = plt.subplots(1, 5, figsize=(14, 3.1), sharey=True, gridspec_kw={"wspace": 0.1})
    for ax, d, titulo in zip(eixos, DIRECOES, NOMES_DIRECAO):
        _painel(ax, curv, ("13", "migracao_" + d), nome, ylim=(-0.15, 4.6))
        ax.set_title(titulo, fontsize=10)
        ax.set_xlabel("Anos desde a enchente")
    eixos[0].set_ylabel("Pessoas migrando, %")
    _legenda(fig, eixos[0], 1.02)
    _salvar(fig, destino / "fig13.png")
    return feitas


def figura_placar(colunas: dict, arquivo: Path) -> None:
    """Linhas: gráficos do artigo. Colunas: tentativas. Célula: erro médio em % da altura do eixo."""
    from matplotlib.colors import LinearSegmentedColormap
    mapa = LinearSegmentedColormap.from_list("azul", ["#f3f7fd", "#9cc3f2", AZUL, "#0d3f80"])
    mapa.set_bad("#eeeeee")
    v = np.array([[e[p] for e in colunas.values()] for p in (*PAINEIS, "geral")])
    fig, ax = plt.subplots(figsize=(3.2 + 1.5 * len(colunas), 6.4))
    ax.imshow(np.ma.masked_invalid(v), cmap=mapa, vmin=0, vmax=45, aspect="auto")
    for (i, j), valor in np.ndenumerate(v):
        texto = "não medido" if np.isnan(valor) else "mais de 100" if valor > 100 else num(valor, 0 if valor >= 10 else 1)
        ax.text(j, i, texto, ha="center", va="center", fontsize=9.5 if np.isfinite(valor) else 8,
                color=FRACO if np.isnan(valor) else "white" if valor > 24 else TINTA)
    ax.set_xticks(range(len(colunas)), [textwrap.fill(c, 14) for c in colunas], color=TINTA)
    ax.set_yticks(range(len(v)), [*(f"Fig. {p} · {NOMES_PAINEL[p]}" for p in PAINEIS), "Erro médio geral"], color=TINTA)
    ax.xaxis.tick_top()
    ax.tick_params(length=0)
    ax.set_xticks(np.arange(len(colunas)) - 0.5, minor=True)
    ax.set_yticks(np.arange(len(v)) - 0.5, minor=True)
    ax.grid(which="minor", color="white", lw=2)
    ax.tick_params(which="minor", length=0)
    ax.axhline(len(v) - 1.5, color=TINTA, lw=1)
    for lado in ax.spines.values():
        lado.set_visible(False)
    _salvar(fig, arquivo)


# ---------------------------------------------------------------- relatórios em Markdown

def num(v: float, casas: int = 1) -> str:
    if np.isnan(v):
        return "—"
    return f"{v:,.{casas}f}".replace(",", "§").replace(".", ",").replace("§", ".").replace("-", "−")


def _tabela(cabecalho: list[str], linhas: list[list[str]]) -> str:
    return "\n".join(["| " + " | ".join(cabecalho) + " |", "|---|" + "---:|" * (len(cabecalho) - 1),
                      *("| " + " | ".join(linha) + " |" for linha in linhas)]) + "\n"


def na_unidade(e: dict, p: str) -> str:
    """O erro de um painel de volta à unidade do gráfico: 9,8% de um eixo de 100 pontos são 9,8 pontos."""
    if p not in ALTURA_EIXO or np.isnan(e[p]):
        return "—"
    altura = ALTURA_EIXO[p]
    return f"{num(e[p] * altura / 100, 3 if altura < 1 else 2 if altura < 10 else 0 if altura >= 1000 else 1)} {UNIDADE[p]}"


def _tabela_erros(colunas: dict, desta: dict | None = None) -> str:
    """Erros em % da altura do eixo. Com `desta`, a primeira coluna traz os dessa tentativa na unidade do gráfico."""
    linhas = [*((p, f"Fig. {p} · {NOMES_PAINEL[p]}") for p in PAINEIS), ("fig11", "Figura 11 (média dos painéis medidos)"),
              ("fig12", "Figura 12 (média dos painéis medidos)"), ("fig13", "Figura 13 (1 painel)"),
              ("geral", "**Erro médio geral (média das três figuras)**")]
    return _tabela(["Gráfico do artigo", *(["Esta tentativa, na unidade do gráfico"] if desta else []), *colunas],
                   [[rotulo, *([na_unidade(desta, p)] if desta else []), *(num(e[p]) for e in colunas.values())]
                    for p, rotulo in linhas])


def _tabela_marcos(colunas: dict) -> str:
    primeira = next(iter(colunas.values()))
    return _tabela(["Indicador", *colunas], [[k, *(num(m[k], 0 if "Dia" in k or "kcal" in k else 1) for m in colunas.values())]
                                             for k in primeira])


def descricao(pasta: Path) -> tuple[dict, str]:
    """`descricao.md` → ({nome, origem}, texto). O nome é o rótulo curto usado em gráficos e tabelas."""
    texto = (pasta / "descricao.md").read_text(encoding="utf8")
    meta = dict(re.findall(r"<!--\s*(nome|origem):\s*(.+?)\s*-->\n?", texto))
    assert "nome" in meta and MARCADOR in texto, f"{pasta.name}/descricao.md precisa de '<!-- nome: ... -->' e de '{MARCADOR}'"
    return meta, re.sub(r"<!--\s*(nome|origem):.+?-->\n?", "", texto)


def medir(pasta: Path) -> dict:
    meta, texto = descricao(pasta)
    s, dia = carregar(pasta)
    curv = ajustar(s, dia)
    return dict(pasta=pasta, texto=texto, curv=curv, erros=erros(curv), marcos=marcos(s, dia), **meta)


def relatorio(t: dict, todas: dict) -> None:
    """Escreve `figuras/` e `RELATORIO.md` de uma tentativa, ao lado do artigo e da tentativa de origem."""
    pasta, origem = t["pasta"], todas.get(t.get("origem"))
    feitas = figuras(t["curv"], t["nome"], pasta / "figuras")
    regua_ = erros(regua())
    b = ["## 4. Resultados\n", f"**Erro médio: {num(t['erros']['geral'])}% da altura dos gráficos.** O valor 0 corresponderia a "
         f"uma cópia perfeita do artigo. A régua, uma linha reta no nível anterior à enchente, tem erro de {num(regua_['geral'])}%."
         + (f" A tentativa de origem ({origem['nome']}) teve {num(origem['erros']['geral'])}%." if origem else "") + "\n",
         "Nos gráficos a seguir, a linha laranja representa o artigo, e a azul, a média das rodadas desta tentativa. "
         "A faixa azul clara vai da menor à maior rodada.\n"]
    for titulo, arquivo in feitas:
        b += [f"### {titulo}\n", f"![{titulo}](figuras/{arquivo})\n"]
    vizinhas = {f"Origem: {origem['nome']}": origem} if origem else {}
    b += ["### Erro médio em cada gráfico do artigo\n",
          "A tabela a seguir apresenta o erro em cada painel. A primeira coluna numérica traz o erro desta tentativa na unidade "
          "do próprio gráfico; as demais, em porcentagem da altura do eixo, o que permite comparar gráficos diferentes. Quanto "
          "menor o valor, mais próxima a curva do artigo.\n",
          "O erro médio geral, na última linha, é a média das três linhas de figura acima dela. O cálculo, com um exemplo, "
          "está em [como comparamos](../../docs/como_comparamos.md).\n",
          _tabela_erros({"Sem enchente (régua)": regua_, **{k: v["erros"] for k, v in vizinhas.items()}, "Esta tentativa": t["erros"]},
                        t["erros"]),
          "## 5. Marcos da crise\n",
          _tabela_marcos({"Artigo de 2014": marcos(*series_do_artigo()), **{k: v["marcos"] for k, v in vizinhas.items()},
                          "Esta tentativa": t["marcos"]})]
    aviso = "<!-- Gerado por `python -m shelscape.comparar` a partir de descricao.md e series.npz. Não edite este arquivo. -->\n"
    (pasta / "RELATORIO.md").write_text(aviso + t["texto"].replace(MARCADOR, "\n".join(b)), encoding="utf8")


def placar(todas: dict) -> None:
    """Escreve `PLACAR.md` e `placar.png` na raiz, com todas as tentativas lado a lado."""
    colunas = {"Sem enchente (régua)": erros(regua()), **{t["nome"]: t["erros"] for t in todas.values()}}
    figura_placar(colunas, RAIZ / "placar.png")
    texto = ["<!-- Gerado por `python -m shelscape.comparar`. Não edite este arquivo. -->", "# Placar das tentativas\n",
             "Cada número é o erro médio de uma tentativa em um gráfico do artigo, isto é, a distância média entre as duas "
             "curvas, em porcentagem da altura do eixo. O valor 0 corresponderia a uma cópia perfeita do artigo. A primeira "
             "coluna é a régua: o erro de uma linha reta no nível anterior à enchente, como se ela não tivesse ocorrido. "
             "O cálculo completo está em [como comparamos](docs/como_comparamos.md).\n",
             "![Erro médio de cada tentativa em cada gráfico do artigo](placar.png)\n",
             _tabela(["Tentativa", "Erro médio, %", "Relatório"], [[t["nome"], num(t["erros"]["geral"]), f"[{k}](tentativas/{k}/RELATORIO.md)"]
                                                           for k, t in todas.items()]),
             "## Erro médio em cada gráfico do artigo\n",
             "Valores em porcentagem da altura do eixo. O erro médio geral, na última linha, é a média das três linhas de "
             "figura acima dela.\n",
             _tabela_erros(colunas),
             "## Antes da enchente e marcos da crise\n",
             _tabela_marcos({"Artigo de 2014": marcos(*series_do_artigo()), **{t["nome"]: t["marcos"] for t in todas.values()}})]
    (RAIZ / "PLACAR.md").write_text("\n".join(texto), encoding="utf8")


def main(argumentos: list[str]) -> None:
    _estilo()
    warnings.filterwarnings("ignore", category=RuntimeWarning)  # médias de painéis sem medida
    todas = {p.name: medir(p) for p in sorted(TENTATIVAS.iterdir())
             if p.is_dir() and not p.name.startswith("_") and (p / "series.npz").exists()}
    pedidas = [Path(a).resolve().name for a in argumentos] or list(todas)
    for nome in pedidas:
        relatorio(todas[nome], todas)
        print(f"{nome}: erro médio {num(todas[nome]['erros']['geral'])}%")
    placar(todas)


if __name__ == "__main__":
    main(sys.argv[1:])
