"""Motor de simulação em Python para SHELscape 2014 (M1 e contrafactual M2) — Card C7."""

from __future__ import annotations

from dataclasses import dataclass, field
import heapq
import math
import random
from typing import Any

import numpy as np

from shelscape.configuracao import ConfiguracaoSimulacao
from shelscape.rede_2014 import MAX_PX, MAX_PY, arestas_2014, posicoes_2014

KCAL_POR_KG = 1730.0


@dataclass
class NoMercado:
    """Representa um dos 12 nós de mercado (vilas 1..9, cidades 10..12)."""

    who: int
    x: float
    y: float
    loctype: str
    wheat_price: float = 10.0
    goods_price: float = 10.0
    wheat_stock: float = 0.0
    goods_stock: float = 0.0
    wheat_supply: float = 1000.0
    goods_supply: float = 1000.0
    wheat_demand: float = 0.0
    goods_demand: float = 0.0
    avg_real_income: float = 0.0
    exp_real_income: float = 0.0
    localjobs: int = 0
    labor: int = 0


@dataclass
class Proprietario:
    """Representa um proprietário (5 por mercado, 60 ao todo)."""

    who: int
    x: float
    y: float
    localmkt: int
    current_location: str
    producegood: str
    max_output: float
    cur_output: float
    productivity: float
    selfproduction: float
    savings: float = 50.0
    money: float = 50.0
    income: float = 0.0
    incpcost: float = 0.0
    incfood: float = 1.0
    incgoods: float = 0.0
    incsave: float = 0.0
    savetransfer: float = 0.0
    wagebill: float = 0.0
    wagerate: float = 0.0
    workforce: int = 0
    workproduction: float = 0.0
    hiring: bool = True
    status: str = "working"
    sellprice: float = 1.0
    propexport: float = 0.0
    wheat_stock: float = 0.0
    wheat_sell_stock: float = 0.0
    wheat_own_stock: float = 0.0
    goods_stock: float = 0.0
    goods_sell_stock: float = 0.0
    goods_own_stock: float = 0.0
    d_stock_wheat: float = 0.0
    d_stock_goods: float = 0.0
    r_stock_wheat_trans: float = 0.0
    r_stock_wheat_sub: float = 0.0
    r_stock_wheat_inc: float = 0.0
    r_stock_wheat_sav: float = 0.0
    r_stock_goods_trans: float = 0.0
    r_stock_goods_inc: float = 0.0
    r_stock_goods_sav: float = 0.0
    wheat_demand: float = 0.0
    goods_demand: float = 0.0
    wheat_consumption: float = 0.0
    goods_consumption: float = 0.0
    starving: bool = False
    sellmkts: list[int] = field(default_factory=list)
    sellmktprice: list[float] = field(default_factory=list)
    sellmktquant: list[float] = field(default_factory=list)


@dataclass
class Trabalhador:
    """Representa um trabalhador móvel (1.000 no protocolo 2014)."""

    who: int
    x: float
    y: float
    localmkt: int
    current_location: str
    owner_idx: int
    max_productivity: float
    cur_productivity: float = 0.0
    savings: float = 0.0
    money: float = 0.0
    income: float = 0.001
    incpcost: float = 0.0
    incfood: float = 0.0
    incgoods: float = 0.0
    incsave: float = 0.0
    savetransfer: float = 0.0
    wheat_own_stock: float = 100.0
    goods_own_stock: float = 100.0
    d_stock_wheat: float = 0.0
    d_stock_goods: float = 0.0
    r_stock_wheat_trans: float = 0.0
    r_stock_wheat_sub: float = 0.0
    r_stock_wheat_inc: float = 0.0
    r_stock_wheat_sav: float = 0.0
    r_stock_goods_trans: float = 0.0
    r_stock_goods_inc: float = 0.0
    r_stock_goods_sav: float = 0.0
    wheat_demand: float = 0.0
    goods_demand: float = 0.0
    wheat_consumption: float = 0.001
    goods_consumption: float = 0.0
    starving: bool = False
    status: str = "working"
    vespera_quintil: int = 0
    direction: str = ""
    mig_origin_node: int = 0
    mig_dest_node: int | None = None
    migloc: int | None = None
    pointlist: list[int] = field(default_factory=list)
    prev_waypoint: int | None = None
    next_waypoint: int | None = None
    last_waypoint: int | None = None
    distance_market: float = 0.0
    distance_gone: float = 0.0
    distance_to_go: float = 0.0


def _construir_rede(net_scale: float) -> tuple[
    dict[int, tuple[float, float]],
    dict[tuple[int, int], float],
    dict[tuple[int, int], list[int]],
    float,
]:
    """Constrói posições, distâncias NetLogo (`round(..., 4)` por aresta) e caminhos mínimos."""
    pos_bruta = posicoes_2014(escala=net_scale)
    pos = {k: ((x / MAX_PX) * MAX_PX, (y / MAX_PY) * MAX_PY) for k, (x, y) in pos_bruta.items()}
    adj: dict[int, list[tuple[int, float, float]]] = {k: [] for k in range(1, 13)}
    for a, b, _ in arestas_2014():
        d_raw = math.hypot(pos[a][0] - pos[b][0], pos[a][1] - pos[b][1])
        d_edge = round(d_raw, 4)
        adj[a].append((b, d_raw, d_edge))
        adj[b].append((a, d_raw, d_edge))

    edge_len: dict[tuple[int, int], float] = {}
    for a, lst in adj.items():
        for b, _, d_edge in lst:
            edge_len[(a, b)] = d_edge

    caminhos: dict[tuple[int, int], list[int]] = {}
    distancias: dict[tuple[int, int], float] = {}
    for s in range(1, 13):
        melhor = {k: float("inf") for k in range(1, 13)}
        pred: dict[int, int | None] = {k: None for k in range(1, 13)}
        melhor[s] = 0.0
        fila: list[tuple[float, int]] = [(0.0, s)]
        while fila:
            d, u = heapq.heappop(fila)
            if d > melhor[u]:
                continue
            for v, d_raw, _ in adj[u]:
                cand = d + d_raw
                if cand < melhor[v]:
                    melhor[v] = cand
                    pred[v] = u
                    heapq.heappush(fila, (cand, v))
        for t in range(1, 13):
            if s == t:
                caminhos[(s, t)] = [s]
                distancias[(s, t)] = 0.0
            else:
                seq: list[int] = []
                cur: int | None = t
                while cur is not None:
                    seq.append(cur)
                    cur = pred[cur]
                seq.reverse()
                caminhos[(s, t)] = seq
                distancias[(s, t)] = sum(edge_len[(seq[i], seq[i + 1])] for i in range(len(seq) - 1))

    max_dist = max(distancias.values())
    return pos, distancias, caminhos, max_dist


def _parches_do_no(nx: float, ny: float, raio: float = 3.0) -> list[tuple[int, int]]:
    """Lista patches inteiros com distância euclidiana < raio ao centro (nx, ny)."""
    out: list[tuple[int, int]] = []
    x0 = math.floor(nx - raio)
    x1 = math.ceil(nx + raio)
    y0 = math.floor(ny - raio)
    y1 = math.ceil(ny + raio)
    for px in range(max(-MAX_PX, x0), min(MAX_PX, x1) + 1):
        for py in range(max(-MAX_PY, y0), min(MAX_PY, y1) + 1):
            if math.hypot(px - nx, py - ny) < raio:
                out.append((px, py))
    return out


def _report_pctile(pctile: float, vals: list[float]) -> float:
    """Replica `report-pctile` do NetLogo (método nearest-rank)."""
    s = sorted(vals)
    rank = int(math.floor((pctile / 100.0) * len(s) + 0.5))
    idx = max(0, min(len(s) - 1, rank - 1))
    return float(s[idx])


def _quintil_means(trab: list[Trabalhador], attr: str, use_vespera: bool) -> list[float]:
    if use_vespera:
        out: list[float] = []
        for q in range(1, 6):
            sub = [getattr(w, attr) for w in trab if w.vespera_quintil == q]
            out.append(float(sum(sub) / len(sub)) if sub else 0.0)
        return out
    ord_w = sorted(trab, key=lambda w: (w.income, w.who))
    n = len(ord_w)
    out = []
    for q in range(5):
        i0 = (q * n) // 5
        i1 = ((q + 1) * n) // 5
        sub = [getattr(ord_w[i], attr) for i in range(i0, i1)]
        out.append(float(sum(sub) / len(sub)) if sub else 0.0)
    return out


def _desired_wheat_demand(cfg: ConfiguracaoSimulacao, disp_inc: float, p_w: float, own_stock: float) -> float:
    piso = cfg.min_consumption * cfg.unit_scale
    if cfg.demand_floor_mode == "10days_literal":
        piso = cfg.buffer_stock * cfg.min_consumption * cfg.unit_scale
    elif cfg.demand_floor_mode == "target_replenish":
        piso = max(0.0, cfg.buffer_stock * cfg.min_consumption * cfg.unit_scale - own_stock)
    return max(piso, cfg.mpc_food * disp_inc / p_w)


def _exp_lim(val: float) -> float:
    return math.exp(max(-500.0, min(500.0, val)))


def simular(configuracao: ConfiguracaoSimulacao, semente: int) -> dict[str, Any]:
    """Executa simulação completa em Python seguindo a ordem exata de `shelscape_2014.nlogo`."""
    cfg = configuracao
    rng = random.Random(int(semente))

    pos, dist, caminhos, maxnetworkdist = _construir_rede(cfg.net_scale)
    sup_init = 1000.0 * cfg.unit_scale / 7.0
    nos: dict[int, NoMercado] = {
        k: NoMercado(
            who=k,
            x=pos[k][0],
            y=pos[k][1],
            loctype="village" if k <= 9 else "city",
            wheat_supply=sup_init,
            goods_supply=sup_init,
        )
        for k in range(1, 13)
    }

    # setup-owners: 5 por local
    owners: list[Proprietario] = []
    usados: set[tuple[int, int]] = set()
    who_id = 0
    for k in range(1, 13):
        cand_patches = [p for p in _parches_do_no(nos[k].x, nos[k].y, 3.0) if p not in usados]
        escolhidos = rng.sample(cand_patches, 5)
        usados.update(escolhidos)
        loc_type = nos[k].loctype
        prod_good = "wheat" if k <= 9 else "goods"
        max_out = cfg.average_output * cfg.unit_scale
        prod_cap = cfg.production_capacity * cfg.unit_scale
        self_prod = min(prod_cap, max_out)
        sellmkts = list(range(1, 13))
        for px, py in escolhidos:
            p0 = 10.0 - (dist[(k, 1)] / maxnetworkdist)  # apenas placeholder antes de preencher vetor
            _ = p0
            prices_vec = [
                (nos[m].wheat_price if prod_good == "wheat" else nos[m].goods_price) - (dist[(k, m)] / maxnetworkdist)
                for m in sellmkts
            ]
            owners.append(
                Proprietario(
                    who=who_id,
                    x=float(px),
                    y=float(py),
                    localmkt=k,
                    current_location=loc_type,
                    producegood=prod_good,
                    max_output=max_out,
                    cur_output=max_out,
                    productivity=prod_cap,
                    selfproduction=self_prod,
                    sellmkts=sellmkts,
                    sellmktprice=prices_vec,
                    sellmktquant=[0.0] * 12,
                )
            )
            who_id += 1

    owners_por_no: dict[int, list[Proprietario]] = {k: [] for k in range(1, 13)}
    for o in owners:
        owners_por_no[o.localmkt].append(o)
    village_owners = [o for o in owners if o.current_location == "village"]

    # setup-workers
    trabalhadores: list[Trabalhador] = []
    w_stock_init = 100.0 * cfg.unit_scale / 7.0
    max_w_prod = cfg.production_capacity * cfg.unit_scale
    for _ in range(cfg.total_workers):
        o = rng.choice(village_owners)
        trabalhadores.append(
            Trabalhador(
                who=who_id,
                x=o.x,
                y=o.y,
                localmkt=o.localmkt,
                current_location="village",
                owner_idx=o.who,
                max_productivity=max_w_prod,
                savings=cfg.init_worker_savings,
                money=cfg.init_worker_savings,
                wheat_own_stock=w_stock_init,
                goods_own_stock=w_stock_init,
            )
        )
        who_id += 1

    prop_urban = int(round(cfg.init_urban_share * cfg.total_workers))
    if prop_urban > 0:
        for w in rng.sample(trabalhadores, prop_urban):
            c_near = min((10, 11, 12), key=lambda c: dist[(w.localmkt, c)])
            o_dest = rng.choice(owners_por_no[c_near])
            w.x = o_dest.x
            w.y = o_dest.y
            w.owner_idx = o_dest.who
            w.localmkt = c_near
            w.current_location = "city"

    # Helper para update-agents inicial (fim de setup)
    def _update_agents(acumular_diag: bool) -> float:
        sav_added_tick = 0.0
        for o in owners:
            if cfg.selfprod_mode == "proportional" and o.max_output > 0:
                o.selfproduction = (o.productivity / o.max_output) * o.cur_output
            else:
                o.selfproduction = min(o.productivity, o.cur_output)
            if o.propexport > 1.0:
                o.propexport = 1.0
            if o.status in ("working", "fixed"):
                mk = nos[o.localmkt]
                if o.producegood == "wheat":
                    o.d_stock_wheat = cfg.min_consumption * cfg.unit_scale * cfg.buffer_stock
                else:
                    o.d_stock_wheat = _desired_wheat_demand(cfg, o.income - o.incpcost, mk.wheat_price, o.wheat_own_stock)
                if o.producegood == "goods":
                    o.d_stock_goods = cfg.min_consumption * cfg.buffer_stock * cfg.unit_scale
                else:
                    o.d_stock_goods = cfg.mpc_good * 5.0 * (o.income - o.incpcost - o.incfood) / mk.goods_price
            if cfg.demand_incl_selfcons:
                o.wheat_demand = o.r_stock_wheat_trans + o.r_stock_wheat_inc + o.r_stock_wheat_sav
                o.goods_demand = o.r_stock_goods_trans + o.r_stock_goods_inc + o.r_stock_goods_sav
            else:
                o.wheat_demand = o.r_stock_wheat_inc + o.r_stock_wheat_sav
                o.goods_demand = o.r_stock_goods_inc + o.r_stock_goods_sav

        for w in trabalhadores:
            if w.status in ("working", "fixed"):
                mk = nos[w.localmkt]
                w.d_stock_wheat = _desired_wheat_demand(cfg, w.income - w.incpcost, mk.wheat_price, w.wheat_own_stock)
                w.d_stock_goods = cfg.mpc_good * 5.0 * (w.income - w.incpcost - w.incfood) / mk.goods_price
            w.wheat_demand = w.r_stock_wheat_trans + w.r_stock_wheat_inc + w.r_stock_wheat_sav
            w.goods_demand = w.r_stock_goods_trans + w.r_stock_goods_inc + w.r_stock_goods_sav

        min_req = cfg.min_consumption * cfg.unit_scale
        for ag in (*owners, *trabalhadores):
            add_s = max(0.0, ag.incsave)
            if acumular_diag:
                sav_added_tick += add_s
            ag.savings += ag.incsave
            ag.money = ag.savings
            ag.starving = ag.wheat_consumption < min_req
            if ag.wheat_demand < 0.0:
                ag.wheat_demand = 0.0
            if ag.goods_demand < 0.0:
                ag.goods_demand = 0.0
            if ag.wheat_own_stock < 0.0:
                ag.wheat_own_stock = 0.0
            if ag.goods_own_stock < 0.0:
                ag.goods_own_stock = 0.0
            if ag.incfood < 0.0:
                ag.incfood = 0.0
            if ag.incfood > ag.income:
                ag.incfood = ag.income
            if ag.incgoods < 0.0:
                ag.incgoods = 0.0
            if ag.incsave < 0.0:
                ag.incsave = 0.0
            if ag.savings < 0.0:
                ag.savings = 0.0
            if ag.money < 0.0:
                ag.money = 0.0
            if ag.income < 0.0:
                ag.income = 0.0
        return sav_added_tick

    _update_agents(acumular_diag=False)

    # Vetores de saída pré-alocados
    n_steps = int(cfg.passos)
    series: dict[str, np.ndarray] = {
        "step": np.arange(n_steps, dtype=int),
        "n_workers": np.zeros(n_steps),
        "n_village": np.zeros(n_steps),
        "n_city": np.zeros(n_steps),
        "n_working": np.zeros(n_steps),
        "n_migrating": np.zeros(n_steps),
        "n_mig_vc": np.zeros(n_steps),
        "n_mig_vv": np.zeros(n_steps),
        "n_mig_cv": np.zeros(n_steps),
        "n_mig_cc": np.zeros(n_steps),
        "n_starving": np.zeros(n_steps),
        "n_starving_vil": np.zeros(n_steps),
        "n_starving_cid": np.zeros(n_steps),
        "n_starving_nonmig": np.zeros(n_steps),
        "mean_income": np.zeros(n_steps),
        "mean_income_vil": np.zeros(n_steps),
        "mean_income_cid": np.zeros(n_steps),
        "mean_cons_wheat": np.zeros(n_steps),
        "mean_cons_wheat_vil": np.zeros(n_steps),
        "mean_cons_wheat_cid": np.zeros(n_steps),
        "mean_wheat_price": np.zeros(n_steps),
        "mean_wheat_price_vil": np.zeros(n_steps),
        "mean_wheat_price_cid": np.zeros(n_steps),
        "mean_goods_price": np.zeros(n_steps),
        "mean_savings": np.zeros(n_steps),
        "mean_savings_vil": np.zeros(n_steps),
        "mean_savings_cid": np.zeros(n_steps),
        "sum_savetransfer": np.zeros(n_steps),
        "sum_incfood": np.zeros(n_steps),
        "sum_incsave": np.zeros(n_steps),
        "sum_income": np.zeros(n_steps),
        "sum_savetransfer_vil": np.zeros(n_steps),
        "sum_incfood_vil": np.zeros(n_steps),
        "sum_incsave_vil": np.zeros(n_steps),
        "sum_income_vil": np.zeros(n_steps),
        "sum_savetransfer_cid": np.zeros(n_steps),
        "sum_incfood_cid": np.zeros(n_steps),
        "sum_incsave_cid": np.zeros(n_steps),
        "sum_income_cid": np.zeros(n_steps),
        "sum_workproduction_wheat": np.zeros(n_steps),
        "sum_totalprod_wheat": np.zeros(n_steps),
        "w_init": np.zeros(n_steps),
        "w_end": np.zeros(n_steps),
        "w_prod": np.zeros(n_steps),
        "w_cons": np.zeros(n_steps),
        "w_exp": np.zeros(n_steps),
        "w_buy_inc": np.zeros(n_steps),
        "w_buy_sav": np.zeros(n_steps),
        "w_mkt_shortfall": np.zeros(n_steps),
        "w_sell_excess": np.zeros(n_steps),
        "w_residuo": np.zeros(n_steps),
        "g_init": np.zeros(n_steps),
        "g_end": np.zeros(n_steps),
        "g_prod": np.zeros(n_steps),
        "g_cons": np.zeros(n_steps),
        "g_exp": np.zeros(n_steps),
        "g_mkt_shortfall": np.zeros(n_steps),
        "g_sell_excess": np.zeros(n_steps),
        "g_residuo": np.zeros(n_steps),
        "wages_paid": np.zeros(n_steps),
        "sales_rev": np.zeros(n_steps),
        "export_rev": np.zeros(n_steps),
        "sav_drawn": np.zeros(n_steps),
        "sav_added": np.zeros(n_steps),
        "sav_residuo": np.zeros(n_steps),
        "mig_out_vc": np.zeros(n_steps),
        "mig_out_vv": np.zeros(n_steps),
        "mig_out_cv": np.zeros(n_steps),
        "mig_out_cc": np.zeros(n_steps),
        "mig_arr": np.zeros(n_steps),
    }

    distribs = {
        "pctile_inc": np.zeros((n_steps, 5)),
        "pctile_cons": np.zeros((n_steps, 5)),
        "qcur_inc": np.zeros((n_steps, 5)),
        "qcur_cons": np.zeros((n_steps, 5)),
        "qvesp_inc": np.zeros((n_steps, 5)),
        "qvesp_cons": np.zeros((n_steps, 5)),
    }

    fluxos = {
        "mig_snap_pre": np.zeros((12, 12)),
        "mig_snap_pos": np.zeros((12, 12)),
        "ali_snap_pre": np.zeros((12, 12)),
        "ali_snap_pos": np.zeros((12, 12)),
        "mig_jan_pre": np.zeros((12, 12)),
        "mig_jan_pos": np.zeros((12, 12)),
        "ali_jan_pre": np.zeros((12, 12)),
        "ali_jan_pos": np.zeros((12, 12)),
    }

    miglist = list(range(1, 13))
    up_step = 2.0 * cfg.unit_scale / 7.0
    dn_step = 1.0 * cfg.unit_scale / 7.0
    cons_estrita = cfg.fix_sell_cap and cfg.fix_buy_ration
    div_cons = (cfg.buffer_stock + 1.0) if cfg.consume_divisor_mode == "delta_plus_1" else cfg.buffer_stock

    for tick in range(n_steps):
        # diag-begin-tick
        w_init = (
            sum(o.wheat_stock + o.wheat_sell_stock + o.wheat_own_stock for o in owners)
            + sum(w.wheat_own_stock for w in trabalhadores)
            + sum(nos[k].wheat_stock + nos[k].wheat_supply for k in range(1, 13))
        )
        g_init = (
            sum(o.goods_stock + o.goods_sell_stock + o.goods_own_stock for o in owners)
            + sum(w.goods_own_stock for w in trabalhadores)
            + sum(nos[k].goods_stock + nos[k].goods_supply for k in range(1, 13))
        )
        sav_total_init = sum(ag.savings for ag in (*owners, *trabalhadores))

        diag_w_prod = 0.0
        diag_g_prod = 0.0
        diag_w_exp = 0.0
        diag_g_exp = 0.0
        diag_w_cons = 0.0
        diag_g_cons = 0.0
        diag_w_buy_inc = 0.0
        diag_w_buy_sav = 0.0
        diag_w_mkt_shortfall = 0.0
        diag_g_mkt_shortfall = 0.0
        diag_w_sell_excess = 0.0
        diag_g_sell_excess = 0.0
        diag_wages_paid = 0.0
        diag_sales_rev = 0.0
        diag_export_rev = 0.0
        diag_sav_drawn = 0.0
        diag_mig_vc = 0
        diag_mig_vv = 0
        diag_mig_cv = 0
        diag_mig_cc = 0
        diag_mig_arr = 0
        mat_mig_tick = np.zeros((12, 12))
        mat_ali_tick = np.zeros((12, 12))

        # flood-update
        if cfg.shock_tick >= 0 and tick >= cfg.shock_tick:
            dt = tick - cfg.shock_tick
            f = 1.0 - cfg.shock_size
            if dt >= 360:
                f = (1.0 - cfg.shock_size) + cfg.shock_size * min(1.0, (dt - 360) / cfg.recovery_ticks)
            for o in owners:
                if o.producegood == "wheat":
                    o.cur_output = o.max_output * f
                    if cfg.selfprod_mode == "proportional" and o.max_output > 0:
                        o.selfproduction = (o.productivity / o.max_output) * o.cur_output
                    else:
                        o.selfproduction = min(o.productivity, o.cur_output)

        # markets release stock
        for where, x in (("city", "wheat"), ("village", "wheat"), ("city", "goods"), ("village", "goods")):
            for mk in nos.values():
                if mk.loctype == where:
                    if x == "wheat" and mk.wheat_stock > 0.0:
                        rel = mk.wheat_stock * cfg.release_frac
                        mk.wheat_supply += rel
                        mk.wheat_stock -= rel
                    elif x == "goods" and mk.goods_stock > 0.0:
                        rel = mk.goods_stock * cfg.release_frac
                        mk.goods_supply += rel
                        mk.goods_stock -= rel

        # Agrupamento por mercado local no inicio do tick (imutavel ate agents_migrate)
        w_por_no: dict[int, list[Trabalhador]] = {k: [] for k in range(1, 13)}
        for w in trabalhadores:
            w_por_no[w.localmkt].append(w)

        # markets update price
        def _upd_price(where: str | None, x: str, filtered: bool) -> None:
            for k in range(1, 13):
                mk = nos[k]
                if filtered and mk.loctype != where:
                    continue
                if x == "wheat":
                    dem = sum(o.wheat_demand for o in owners_por_no[k]) + sum(
                        w.wheat_demand for w in w_por_no[k]
                    )
                    mk.wheat_demand = dem
                    if mk.wheat_supply > 0.0:
                        mk.wheat_price += cfg.price_smoothing * ((dem / mk.wheat_supply) - mk.wheat_price)
                    else:
                        mk.wheat_price += 0.01
                else:
                    dem = sum(o.goods_demand for o in owners_por_no[k]) + sum(
                        w.goods_demand for w in w_por_no[k]
                    )
                    mk.goods_demand = dem
                    if mk.goods_supply > 0.0:
                        mk.goods_price += cfg.price_smoothing * ((dem / mk.goods_supply) - mk.goods_price)
                    else:
                        mk.goods_price += 0.01
                mk.wheat_price = max(0.0001, min(200.0, mk.wheat_price))
                mk.goods_price = max(0.0001, min(200.0, mk.goods_price))

        if cfg.price_updates_per_tick == 1:
            _upd_price("village", "wheat", True)
            _upd_price("city", "goods", True)
            _upd_price("village", "goods", True)
            _upd_price("city", "wheat", True)
        else:
            _upd_price("village", "wheat", False)
            _upd_price("city", "goods", False)
            _upd_price("village", "goods", False)
            _upd_price("city", "wheat", False)

        # agents-produce "wheat" e "goods"
        def _upd_sell_price(o: Proprietario) -> None:
            tot = o.selfproduction + o.workproduction
            tr = min(0.9999, (o.r_stock_wheat_trans / tot) if tot > 0.0 else 0.0)
            o.sellprice = (cfg.wage_per_unit * 4.0) / ((1.0 - tr) * 0.8)

        for x_prod in ("wheat", "goods"):
            for o in owners:
                if o.producegood == x_prod:
                    add_p = o.selfproduction + o.workproduction
                    if x_prod == "wheat":
                        o.wheat_stock += add_p
                        diag_w_prod += add_p
                    else:
                        o.goods_stock += add_p
                        diag_g_prod += add_p
            for o in owners:
                _upd_sell_price(o)
                if o.sellprice > 50.0:
                    _upd_sell_price(o)

        # agents-transfer
        for x_tr in ("wheat", "goods"):
            for o in owners:
                if x_tr == "wheat":
                    alvo_w = max(0.0, o.d_stock_wheat) if cons_estrita else o.d_stock_wheat
                    t = min(o.wheat_stock, alvo_w)
                    o.r_stock_wheat_trans = t
                    o.wheat_stock -= t
                    o.wheat_own_stock += t
                    sellamt = o.wheat_stock * 0.8
                    o.wheat_sell_stock += sellamt
                    o.wheat_stock -= sellamt
                else:
                    alvo_g = max(0.0, o.d_stock_goods) if cons_estrita else o.d_stock_goods
                    t = min(o.goods_stock, alvo_g)
                    o.r_stock_goods_trans = t
                    o.goods_stock -= t
                    o.goods_own_stock += t
                    sellamt = o.goods_stock * 0.8
                    o.goods_sell_stock += sellamt
                    o.goods_stock -= sellamt

        # agents-sell owners "city" "goods", depois owners "village" "wheat"
        for place, x_sell in (("city", "goods"), ("village", "wheat")):
            for o in owners:
                if o.current_location != place:
                    continue
                if x_sell == "wheat":
                    o.sellmktprice = [nos[m].wheat_price - (dist[(o.localmkt, m)] / maxnetworkdist) for m in o.sellmkts]
                    stock_disp = o.wheat_sell_stock
                else:
                    o.sellmktprice = [nos[m].goods_price - (dist[(o.localmkt, m)] / maxnetworkdist) for m in o.sellmkts]
                    stock_disp = o.goods_sell_stock

                if cfg.sell_mode == "margin_priority":
                    rem = stock_disp
                    out_q = [0.0] * 12
                    idxs = sorted(range(12), key=lambda idx: o.sellmktprice[idx], reverse=True)
                    for idx in idxs:
                        if o.sellmktprice[idx] > o.sellprice and rem > 0.0:
                            mk = nos[o.sellmkts[idx]]
                            dem = mk.wheat_demand if x_sell == "wheat" else mk.goods_demand
                            alloc = min(rem, max(0.0, dem))
                            if alloc > 0.0:
                                out_q[idx] = alloc
                                rem -= alloc
                    o.sellmktquant = out_q
                else:
                    o.sellmktquant = [
                        min(q_prev + up_step, stock_disp) if p_net > o.sellprice else max(q_prev - dn_step, 0.0)
                        for p_net, q_prev in zip(o.sellmktprice, o.sellmktquant)
                    ]
                    if cfg.fix_sell_cap:
                        tot_q = sum(o.sellmktquant)
                        if tot_q > stock_disp and tot_q > 0.0:
                            fator = stock_disp / tot_q
                            o.sellmktquant = [q * fator for q in o.sellmktquant]

                localamount = sum(o.sellmktquant)
                orig_idx = o.localmkt - 1
                totalrev = 0.0
                for mk_id, q_s, p_s in zip(o.sellmkts, o.sellmktquant, o.sellmktprice):
                    if x_sell == "wheat":
                        nos[mk_id].wheat_stock += q_s
                        if q_s > 0.0:
                            mat_ali_tick[orig_idx, mk_id - 1] += q_s
                    else:
                        nos[mk_id].goods_stock += q_s
                    totalrev += q_s * p_s

                o.propexport = (1.0 - (localamount / stock_disp)) if (localamount < stock_disp and stock_disp > 0.0) else 0.0
                exportamount = o.propexport * stock_disp
                exp_unit_p = (cfg.wage_per_unit * 4.0) if cfg.export_price_mode == "unit_cost" else o.sellprice
                exportrev = exportamount * exp_unit_p
                diag_sales_rev += totalrev
                diag_export_rev += exportrev

                if x_sell == "wheat":
                    if localamount > stock_disp:
                        diag_w_sell_excess += localamount - stock_disp
                    diag_w_exp += exportamount
                    o.wheat_sell_stock = max(0.0, stock_disp - localamount - exportamount)
                else:
                    if localamount > stock_disp:
                        diag_g_sell_excess += localamount - stock_disp
                    diag_g_exp += exportamount
                    piso_g = 0.0 if cfg.fix_sell_cap else 0.0001
                    o.goods_sell_stock = max(piso_g, stock_disp - localamount - exportamount)

                o.income = totalrev + exportrev

        # agents-pay (em shelscape_2014.nlogo e chamado 2x sobre todos os owners)
        workers_by_owner: dict[int, list[Trabalhador]] = {o.who: [] for o in owners}
        for w in trabalhadores:
            if w.status in ("working", "fixed"):
                workers_by_owner[w.owner_idx].append(w)

        for _pass_pay in range(2):
            diag_wages_pass = 0.0
            for o in owners:
                emp = workers_by_owner[o.who]
                o.workforce = len(emp)
                if o.workforce > 0:
                    totalprod = sum(w.max_productivity for w in emp)
                    o.workproduction = max(0.0, min(o.cur_output - o.selfproduction, totalprod))
                    if o.income > 0.0:
                        if cfg.wage_mode == "revenue" and o.max_output > 0.0:
                            o.wagebill = o.income * (1.0 - (o.productivity / o.max_output))
                        else:
                            o.wagebill = o.workproduction * cfg.wage_per_unit * 4.0
                    else:
                        o.wagebill = 0.0
                    o.incpcost = o.wagebill
                    diag_wages_pass += o.wagebill
                    o.wagerate = (o.wagebill / o.workproduction) if o.workproduction > 0.0 else 0.001
                    avg_wp = o.workproduction / o.workforce
                    for w in emp:
                        w.cur_productivity = min(avg_wp, w.max_productivity)
                        w.income = o.wagerate * w.cur_productivity
                else:
                    o.wagebill = 0.0
                    o.incpcost = 0.0
                    o.wagerate = cfg.wage_per_unit * 4.0
            diag_wages_paid += diag_wages_pass

        # agents-buy
        if cfg.fix_buy_ration:
            for k in range(1, 13):
                mk = nos[k]
                comp_loc = [ag for ag in (*owners_por_no[k], *(w for w in w_por_no[k] if w.status in ("working", "fixed"))) if ag.status in ("working", "fixed")]
                # Ordem deterministica por who para espelhar `sort turtles`
                comp_loc.sort(key=lambda a: a.who)
                reqs_w: list[float] = []
                for ag in comp_loc:
                    dispinc = max(0.0, ag.income - ag.incpcost)
                    sav_cap = (ag.savings / 360.0) if cfg.savings_draw_mode == "cap_360" else ag.savings
                    w_need = max(0.0, ag.d_stock_wheat - ag.r_stock_wheat_trans - ag.r_stock_wheat_sub)
                    reqs_w.append(min(w_need, (dispinc + sav_cap) / mk.wheat_price))
                tot_req_w = sum(reqs_w)
                fator_w = (mk.wheat_supply / tot_req_w) if (tot_req_w > mk.wheat_supply and tot_req_w > 0.0) else 1.0
                for ag, rq in zip(comp_loc, reqs_w):
                    ent = rq * fator_w
                    dispinc = max(0.0, ag.income - ag.incpcost)
                    gasto = ent * mk.wheat_price
                    if dispinc >= gasto:
                        ag.incfood = gasto
                        ag.savetransfer = 0.0
                        ag.r_stock_wheat_inc = ent
                        ag.r_stock_wheat_sav = 0.0
                        ag.incsave = dispinc - gasto
                    else:
                        ag.incfood = dispinc
                        rem_g = gasto - dispinc
                        ag.savetransfer = min(ag.savings, rem_g)
                        ag.savings -= ag.savetransfer
                        diag_sav_drawn += ag.savetransfer
                        ag.r_stock_wheat_inc = dispinc / mk.wheat_price
                        ag.r_stock_wheat_sav = ag.savetransfer / mk.wheat_price
                        ag.incsave = 0.0
                    ag.wheat_own_stock += ent
                    diag_w_buy_inc += ag.r_stock_wheat_inc
                    diag_w_buy_sav += ag.r_stock_wheat_sav
                mk.wheat_supply = max(0.0, mk.wheat_supply - min(mk.wheat_supply, tot_req_w))

                reqs_g: list[float] = []
                for ag in comp_loc:
                    dispincg = max(0.0, ag.income - ag.incpcost - ag.incfood)
                    g_need = max(0.0, ag.d_stock_goods - ag.r_stock_goods_trans)
                    reqs_g.append(min(g_need, dispincg / mk.goods_price))
                tot_req_g = sum(reqs_g)
                fator_g = (mk.goods_supply / tot_req_g) if (tot_req_g > mk.goods_supply and tot_req_g > 0.0) else 1.0
                for ag, rqg in zip(comp_loc, reqs_g):
                    entg = rqg * fator_g
                    dispincg = max(0.0, ag.income - ag.incpcost - ag.incfood)
                    gasto_g = min(dispincg, entg * mk.goods_price)
                    ag.incgoods = gasto_g
                    ag.r_stock_goods_inc = entg
                    ag.incsave = max(0.0, dispincg - gasto_g)
                    ag.goods_own_stock += entg
                mk.goods_supply = max(0.0, mk.goods_supply - min(mk.goods_supply, tot_req_g))
        else:
            compradores = [ag for ag in (*owners, *trabalhadores) if ag.status in ("working", "fixed")]
            rng.shuffle(compradores)
            for ag in compradores:
                mk = nos[ag.localmkt]
                p_w = mk.wheat_price
                p_g = mk.goods_price

                w_dem_inc = max(0.0, ag.d_stock_wheat - ag.r_stock_wheat_trans - ag.r_stock_wheat_sub)
                foodcost_inc = w_dem_inc * p_w
                dispinc = max(0.0, ag.income - ag.incpcost)
                if dispinc > foodcost_inc:
                    ag.incfood = foodcost_inc
                    ag.incsave = dispinc - foodcost_inc
                    ag.r_stock_wheat_inc = w_dem_inc
                else:
                    ag.incfood = dispinc
                    ag.incsave = 0.0
                    ag.r_stock_wheat_inc = ag.incfood / p_w
                ag.wheat_own_stock += ag.r_stock_wheat_inc
                diag_w_buy_inc += ag.r_stock_wheat_inc
                temp = ag.r_stock_wheat_inc
                if temp > mk.wheat_supply:
                    diag_w_mkt_shortfall += temp - mk.wheat_supply
                mk.wheat_supply = max(0.0, mk.wheat_supply - temp)

                w_dem_sav = max(0.0, ag.d_stock_wheat - ag.r_stock_wheat_trans - ag.r_stock_wheat_sub - ag.r_stock_wheat_inc)
                foodcost_sav = w_dem_sav * p_w
                sav_cap = (ag.savings / 360.0) if cfg.savings_draw_mode == "cap_360" else ag.savings
                if sav_cap > foodcost_sav:
                    ag.savetransfer = foodcost_sav
                    ag.r_stock_wheat_sav = w_dem_sav
                else:
                    ag.savetransfer = sav_cap
                    ag.r_stock_wheat_sav = sav_cap / p_w
                ag.savings -= ag.savetransfer
                diag_sav_drawn += ag.savetransfer
                ag.wheat_own_stock += ag.r_stock_wheat_sav
                diag_w_buy_sav += ag.r_stock_wheat_sav
                debit_sav = ag.r_stock_wheat_sav if cfg.fix_buy_debit else ag.r_stock_wheat_inc
                if debit_sav > mk.wheat_supply:
                    diag_w_mkt_shortfall += debit_sav - mk.wheat_supply
                mk.wheat_supply = max(0.0, mk.wheat_supply - debit_sav)

                g_dem_inc = max(0.0, ag.d_stock_goods - ag.r_stock_goods_trans)
                goodscost_inc = g_dem_inc * p_g
                dispincg = max(0.0, ag.income - ag.incpcost - ag.incfood)
                if dispincg > goodscost_inc:
                    ag.incgoods = goodscost_inc
                    ag.incsave -= ag.incgoods
                    ag.r_stock_goods_inc = g_dem_inc
                else:
                    ag.incgoods = dispincg
                    ag.incsave = 0.0
                    ag.r_stock_goods_inc = ag.incgoods / p_g
                ag.goods_own_stock += ag.r_stock_goods_inc
                debit_g = ag.r_stock_goods_inc if cfg.fix_buy_debit else temp
                if debit_g > mk.goods_supply:
                    diag_g_mkt_shortfall += debit_g - mk.goods_supply
                mk.goods_supply = max(0.0, mk.goods_supply - debit_g)

        # agents-consume
        min_req = cfg.min_consumption * cfg.unit_scale
        for ag in (*owners, *trabalhadores):
            if ag.wheat_own_stock > 0.0:
                w_c = (ag.wheat_own_stock / div_cons) if ag.status in ("working", "fixed") else min_req
                if cons_estrita:
                    w_c = min(w_c, ag.wheat_own_stock)
                ag.wheat_consumption = max(0.0, w_c)
                ag.wheat_own_stock -= ag.wheat_consumption
                diag_w_cons += ag.wheat_consumption
            else:
                ag.wheat_consumption = 0.0

            if ag.goods_own_stock > 0.0:
                g_c = (ag.goods_own_stock / div_cons) if ag.status in ("working", "fixed") else min_req
                if cons_estrita:
                    g_c = min(g_c, ag.goods_own_stock)
                ag.goods_consumption = max(0.0, g_c)
                ag.goods_own_stock -= ag.goods_consumption
                diag_g_cons += ag.goods_consumption
            else:
                ag.goods_consumption = 0.0

        # agents-migrate (tick > 50)
        def _find_work(w: Trabalhador, location: int) -> None:
            hiring = [o for o in owners_por_no[location] if o.hiring]
            if hiring:
                max_wr = max(o.wagerate for o in hiring)
                emp_cands = [o for o in hiring if o.wagerate == max_wr]
                tgt = rng.choice(emp_cands)
                w.x = tgt.x
                w.y = tgt.y
                w.owner_idx = tgt.who
                w.localmkt = location
                w.current_location = nos[location].loctype
                w.status = "working"
                w.migloc = None
            else:
                w.status = "unemployed"
                w.income = 0.0
                w.cur_productivity = 0.0
                w.localmkt = location
                w.current_location = nos[location].loctype

        if tick > 50:
            eligiveis = [w for w in trabalhadores if w.status in ("working", "unemployed")]
            if eligiveis:
                n_mig = min(cfg.mig_per_tick, len(eligiveis))
                for w in rng.sample(eligiveis, n_mig):
                    y_exp = max(1e-9, nos[w.localmkt].exp_real_income)
                    p_joint: list[float] = []
                    for k_dest in miglist:
                        x_exp = nos[k_dest].exp_real_income if nos[k_dest].localjobs > 0 else 0.0
                        p_inc = 1.0 / (1.0 + 1500.0 * _exp_lim(-3.6 * (x_exp / y_exp)))
                        d_norm = dist[(w.localmkt, k_dest)] / maxnetworkdist
                        p_dist = 1.0 - (1.0 / (1.05 + 30.0 * _exp_lim(-8.5 * d_norm)))
                        p_joint.append(p_inc * p_dist)
                    if cfg.mig_norm_mode == "prob_norm":
                        soma_p = sum(p_joint)
                        if soma_p > 1.0:
                            p_joint = [p / soma_p for p in p_joint]
                        cum = []
                        acc = 0.0
                        for p in p_joint:
                            acc += p
                            cum.append(acc)
                    else:
                        cum = []
                        acc = 0.0
                        for p in p_joint:
                            acc += p
                            cum.append(acc)
                        if cum and max(cum) > 1.0:
                            tot_c = sum(cum)
                            cum_norm = []
                            acc2 = 0.0
                            for c_val in cum:
                                acc2 += c_val / tot_c
                                cum_norm.append(acc2)
                            cum = cum_norm

                    max_c = max(cum) if cum else 0.0
                    triallist: list[int | None] = []
                    for _ in range(cfg.trials):
                        r = rng.random()
                        if r <= max_c:
                            idx_m = 0
                            while r >= cum[idx_m]:
                                idx_m += 1
                            triallist.append(idx_m)
                        else:
                            triallist.append(None)

                    contagens: dict[int | None, int] = {}
                    for item in triallist:
                        contagens[item] = contagens.get(item, 0) + 1
                    best_cnt = max(contagens.values())
                    escolha = next(item for item in triallist if contagens[item] == best_cnt)
                    if escolha is None:
                        continue
                    dest_node = miglist[escolha]
                    w.migloc = dest_node
                    if dest_node == w.localmkt:
                        w.status = "finding work"
                        _find_work(w, w.localmkt)
                    else:
                        orig_type = "v" if w.localmkt <= 9 else "c"
                        dest_type = "v" if dest_node <= 9 else "c"
                        d_code = orig_type + dest_type
                        w.direction = d_code
                        mat_mig_tick[w.localmkt - 1, dest_node - 1] += 1.0
                        if d_code == "vc":
                            diag_mig_vc += 1
                        elif d_code == "vv":
                            diag_mig_vv += 1
                        elif d_code == "cv":
                            diag_mig_cv += 1
                        else:
                            diag_mig_cc += 1
                        w.status = "migrating"
                        w.income = 0.0
                        w.pointlist = list(caminhos[(w.localmkt, dest_node)])
                        w.distance_market = dist[(w.localmkt, dest_node)]
                        w.next_waypoint = w.pointlist[0]
                        w.last_waypoint = w.pointlist[-1]
                        w.distance_gone = 0.0
                        w.distance_to_go = 0.0

        # agents-travel
        for w in trabalhadores:
            if w.status != "migrating":
                continue
            if w.distance_market < cfg.migration_speed:
                assert w.last_waypoint is not None
                diag_mig_arr += 1
                _find_work(w, w.last_waypoint)
                continue
            if w.next_waypoint is None:
                w.prev_waypoint = w.pointlist[0]
                w.pointlist = w.pointlist[1:]
                w.next_waypoint = w.pointlist[0]
                w.last_waypoint = w.pointlist[-1]
                nx_t, ny_t = pos[w.next_waypoint]
                w.distance_to_go = math.hypot(nx_t - w.x, ny_t - w.y)
            if w.next_waypoint is not None:
                nx_t, ny_t = pos[w.next_waypoint]
                d_next = math.hypot(nx_t - w.x, ny_t - w.y)
                if d_next < cfg.migration_speed:
                    w.x, w.y = nx_t, ny_t
                elif d_next > 0.0:
                    w.x += cfg.migration_speed * (nx_t - w.x) / d_next
                    w.y += cfg.migration_speed * (ny_t - w.y) / d_next
                w.distance_gone += cfg.migration_speed
                lx, ly = pos[w.pointlist[-1]]
                w.distance_market = math.hypot(lx - w.x, ly - w.y)
                if w.distance_gone >= w.distance_to_go:
                    w.distance_gone = 0.0
                    w.distance_to_go = 0.0
                    w.next_waypoint = None

        # update-agents, update-markets, update-nodes
        sav_added_tick = _update_agents(acumular_diag=True)

        w_emp_por_no: dict[int, list[Trabalhador]] = {k: [] for k in range(1, 13)}
        for w in trabalhadores:
            if w.status in ("working", "fixed"):
                w_emp_por_no[w.localmkt].append(w)

        for k in range(1, 13):
            mk = nos[k]
            w_loc_emp = w_emp_por_no[k]
            denom_p = 0.5 * mk.wheat_price + 0.5 * mk.goods_price
            if w_loc_emp:
                mean_w_inc = sum(w.income for w in w_loc_emp) / len(w_loc_emp)
                mk.avg_real_income = max(0.0001, mean_w_inc / denom_p)
                mk.exp_real_income = mk.avg_real_income
            else:
                mk.avg_real_income = 0.0001
                o_loc = owners_por_no[k]
                mk.exp_real_income = (sum(o.cur_output - o.selfproduction for o in o_loc) / len(o_loc)) / denom_p
            mk.localjobs = sum(1 for o in owners_por_no[k] if o.hiring)
            mk.wheat_stock = max(0.0, mk.wheat_stock)
            mk.goods_stock = max(0.0, mk.goods_stock)
            mk.wheat_supply = max(0.0, mk.wheat_supply)
            mk.goods_supply = max(0.0, mk.goods_supply)
            mk.avg_real_income = min(200.0, mk.avg_real_income)
            mk.exp_real_income = min(200.0, mk.exp_real_income)
            mk.labor = len(w_loc_emp)

        # diag-end-tick
        w_end = (
            sum(o.wheat_stock + o.wheat_sell_stock + o.wheat_own_stock for o in owners)
            + sum(w.wheat_own_stock for w in trabalhadores)
            + sum(nos[k].wheat_stock + nos[k].wheat_supply for k in range(1, 13))
        )
        g_end = (
            sum(o.goods_stock + o.goods_sell_stock + o.goods_own_stock for o in owners)
            + sum(w.goods_own_stock for w in trabalhadores)
            + sum(nos[k].goods_stock + nos[k].goods_supply for k in range(1, 13))
        )
        sav_total_end = sum(ag.savings for ag in (*owners, *trabalhadores))

        if cfg.shock_tick >= 1 and tick == (cfg.shock_tick - 1):
            ord_v = sorted(trabalhadores, key=lambda w: (w.income, w.who))
            n_tot = len(ord_v)
            for idx, w in enumerate(ord_v):
                q = min(5, (idx * 5) // n_tot + 1)
                w.vespera_quintil = q

        w_vil = [w for w in trabalhadores if w.current_location == "village"]
        w_cid = [w for w in trabalhadores if w.current_location == "city"]
        w_emp = [w for w in trabalhadores if w.status in ("working", "fixed")]

        series["n_workers"][tick] = len(trabalhadores)
        series["n_village"][tick] = len(w_vil)
        series["n_city"][tick] = len(w_cid)
        series["n_working"][tick] = sum(1 for w in trabalhadores if w.status == "working")
        mig_agora = [w for w in trabalhadores if w.status == "migrating"]
        series["n_migrating"][tick] = len(mig_agora)
        series["n_mig_vc"][tick] = sum(1 for w in mig_agora if w.direction == "vc")
        series["n_mig_vv"][tick] = sum(1 for w in mig_agora if w.direction == "vv")
        series["n_mig_cv"][tick] = sum(1 for w in mig_agora if w.direction == "cv")
        series["n_mig_cc"][tick] = sum(1 for w in mig_agora if w.direction == "cc")
        series["n_starving"][tick] = sum(1 for w in trabalhadores if w.starving)
        series["n_starving_vil"][tick] = sum(1 for w in w_vil if w.starving)
        series["n_starving_cid"][tick] = sum(1 for w in w_cid if w.starving)
        series["n_starving_nonmig"][tick] = sum(1 for w in trabalhadores if w.starving and w.status != "migrating")

        series["mean_income"][tick] = (sum(w.income for w in trabalhadores) / len(trabalhadores)) if trabalhadores else 0.0
        series["mean_income_vil"][tick] = (sum(w.income for w in w_vil) / len(w_vil)) if w_vil else 0.0
        series["mean_income_cid"][tick] = (sum(w.income for w in w_cid) / len(w_cid)) if w_cid else 0.0
        series["mean_cons_wheat"][tick] = (sum(w.wheat_consumption for w in trabalhadores) / len(trabalhadores)) if trabalhadores else 0.0
        series["mean_cons_wheat_vil"][tick] = (sum(w.wheat_consumption for w in w_vil) / len(w_vil)) if w_vil else 0.0
        series["mean_cons_wheat_cid"][tick] = (sum(w.wheat_consumption for w in w_cid) / len(w_cid)) if w_cid else 0.0

        series["mean_wheat_price"][tick] = sum(nos[k].wheat_price for k in range(1, 13)) / 12.0
        series["mean_wheat_price_vil"][tick] = sum(nos[k].wheat_price for k in range(1, 10)) / 9.0
        series["mean_wheat_price_cid"][tick] = sum(nos[k].wheat_price for k in range(10, 13)) / 3.0
        series["mean_goods_price"][tick] = sum(nos[k].goods_price for k in range(1, 13)) / 12.0

        series["mean_savings"][tick] = (sum(w.savings for w in trabalhadores) / len(trabalhadores)) if trabalhadores else 0.0
        series["mean_savings_vil"][tick] = (sum(w.savings for w in w_vil) / len(w_vil)) if w_vil else 0.0
        series["mean_savings_cid"][tick] = (sum(w.savings for w in w_cid) / len(w_cid)) if w_cid else 0.0

        series["sum_savetransfer"][tick] = sum(w.savetransfer for w in trabalhadores)
        series["sum_incfood"][tick] = sum(w.incfood for w in trabalhadores)
        series["sum_incsave"][tick] = sum(w.incsave for w in trabalhadores)
        series["sum_income"][tick] = sum(w.income for w in trabalhadores)
        series["sum_savetransfer_vil"][tick] = sum(w.savetransfer for w in w_vil)
        series["sum_incfood_vil"][tick] = sum(w.incfood for w in w_vil)
        series["sum_incsave_vil"][tick] = sum(w.incsave for w in w_vil)
        series["sum_income_vil"][tick] = sum(w.income for w in w_vil)
        series["sum_savetransfer_cid"][tick] = sum(w.savetransfer for w in w_cid)
        series["sum_incfood_cid"][tick] = sum(w.incfood for w in w_cid)
        series["sum_incsave_cid"][tick] = sum(w.incsave for w in w_cid)
        series["sum_income_cid"][tick] = sum(w.income for w in w_cid)

        o_wheat = [o for o in owners if o.producegood == "wheat"]
        series["sum_workproduction_wheat"][tick] = sum(o.workproduction for o in o_wheat)
        series["sum_totalprod_wheat"][tick] = sum(o.selfproduction + o.workproduction for o in o_wheat)

        series["w_init"][tick] = w_init
        series["w_end"][tick] = w_end
        series["w_prod"][tick] = diag_w_prod
        series["w_cons"][tick] = diag_w_cons
        series["w_exp"][tick] = diag_w_exp
        series["w_buy_inc"][tick] = diag_w_buy_inc
        series["w_buy_sav"][tick] = diag_w_buy_sav
        series["w_mkt_shortfall"][tick] = diag_w_mkt_shortfall
        series["w_sell_excess"][tick] = diag_w_sell_excess
        series["w_residuo"][tick] = w_end - w_init - diag_w_prod + diag_w_cons + diag_w_exp

        series["g_init"][tick] = g_init
        series["g_end"][tick] = g_end
        series["g_prod"][tick] = diag_g_prod
        series["g_cons"][tick] = diag_g_cons
        series["g_exp"][tick] = diag_g_exp
        series["g_mkt_shortfall"][tick] = diag_g_mkt_shortfall
        series["g_sell_excess"][tick] = diag_g_sell_excess
        series["g_residuo"][tick] = g_end - g_init - diag_g_prod + diag_g_cons + diag_g_exp

        series["wages_paid"][tick] = diag_wages_paid
        series["sales_rev"][tick] = diag_sales_rev
        series["export_rev"][tick] = diag_export_rev
        series["sav_drawn"][tick] = diag_sav_drawn
        series["sav_added"][tick] = sav_added_tick
        series["sav_residuo"][tick] = (sav_total_end - sav_total_init) - (sav_added_tick - diag_sav_drawn)

        series["mig_out_vc"][tick] = diag_mig_vc
        series["mig_out_vv"][tick] = diag_mig_vv
        series["mig_out_cv"][tick] = diag_mig_cv
        series["mig_out_cc"][tick] = diag_mig_cc
        series["mig_arr"][tick] = diag_mig_arr

        if w_emp:
            emp_inc = [w.income for w in w_emp]
            emp_cons = [w.wheat_consumption for w in w_emp]
            distribs["pctile_inc"][tick] = [_report_pctile(p, emp_inc) for p in (20, 40, 60, 80, 100)]
            distribs["pctile_cons"][tick] = [_report_pctile(p, emp_cons) for p in (20, 40, 60, 80, 100)]
        distribs["qcur_inc"][tick] = _quintil_means(trabalhadores, "income", False)
        distribs["qcur_cons"][tick] = _quintil_means(trabalhadores, "wheat_consumption", False)
        if cfg.shock_tick >= 1 and tick >= (cfg.shock_tick - 1):
            distribs["qvesp_inc"][tick] = _quintil_means(trabalhadores, "income", True)
            distribs["qvesp_cons"][tick] = _quintil_means(trabalhadores, "wheat_consumption", True)

        if cfg.shock_tick >= 0:
            drel = tick - cfg.shock_tick
            if drel == -1:
                fluxos["mig_snap_pre"][:] = mat_mig_tick
                fluxos["ali_snap_pre"][:] = mat_ali_tick
            elif drel == 359:
                fluxos["mig_snap_pos"][:] = mat_mig_tick
                fluxos["ali_snap_pos"][:] = mat_ali_tick
            if -30 <= drel <= -1:
                fluxos["mig_jan_pre"] += mat_mig_tick
                fluxos["ali_jan_pre"] += mat_ali_tick
            elif 330 <= drel <= 359:
                fluxos["mig_jan_pos"] += mat_mig_tick
                fluxos["ali_jan_pos"] += mat_ali_tick

    residuos = {
        "max_abs_w_residuo": float(np.max(np.abs(series["w_residuo"]))),
        "max_abs_g_residuo": float(np.max(np.abs(series["g_residuo"]))),
        "max_abs_sav_residuo": float(np.max(np.abs(series["sav_residuo"]))),
        "total_w_mkt_shortfall": float(np.sum(series["w_mkt_shortfall"])),
        "total_g_mkt_shortfall": float(np.sum(series["g_mkt_shortfall"])),
        "total_w_sell_excess": float(np.sum(series["w_sell_excess"])),
        "total_g_sell_excess": float(np.sum(series["g_sell_excess"])),
        "total_w_prod": float(np.sum(series["w_prod"])),
        "total_w_cons": float(np.sum(series["w_cons"])),
        "total_w_exp": float(np.sum(series["w_exp"])),
        "total_w_sem_lastro": float(np.sum(series["w_mkt_shortfall"]) + np.sum(series["w_sell_excess"])),
        "valor_alimento_sem_lastro": float(np.sum(series["w_mkt_shortfall"] * series["mean_wheat_price"])),
    }

    return {
        "parametros_efetivos": cfg.para_dict(),
        "semente": int(semente),
        "series_diarias": series,
        "distribuicoes": distribs,
        "fluxos_12x12": fluxos,
        "residuos": residuos,
    }
