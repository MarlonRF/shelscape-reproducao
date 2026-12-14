"""Configurações explícitas do simulador Python SHELscape 2014 (Card C7)."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any


@dataclass(frozen=True)
class ConfiguracaoSimulacao:
    """Parâmetros completos da simulação, com padrão congelado no modelo M1 de C5."""

    nome: str = "M1_comb_prop_r720_norm_debit"
    net_scale: float = 100.0
    unit_scale: float = 7.0
    total_workers: int = 1000
    average_output: float = 58.0
    production_capacity: float = 11.6
    wage_per_unit: float = 0.25
    mpc_food: float = 0.9
    mpc_good: float = 0.05
    min_consumption: float = 1.0
    buffer_stock: float = 10.0
    migration_speed: float = 5.0
    trials: int = 5
    price_smoothing: float = 0.25
    init_urban_share: float = 0.25
    init_worker_savings: float = 0.0
    shock_tick: int = 2160
    shock_size: float = 0.7
    recovery_ticks: int = 720
    mig_per_tick: int = 8
    release_frac: float = 0.8
    price_updates_per_tick: int = 2
    demand_incl_selfcons: bool = True
    fix_buy_debit: bool = True
    fix_sell_cap: bool = False
    fix_buy_ration: bool = False
    selfprod_mode: str = "proportional"
    wage_mode: str = "physical"
    demand_floor_mode: str = "1day"
    consume_divisor_mode: str = "delta"
    savings_draw_mode: str = "unlimited"
    sell_mode: str = "step_2_1"
    export_price_mode: str = "reserve"
    mig_norm_mode: str = "prob_norm"
    passos: int = 3600

    def para_dict(self) -> dict[str, Any]:
        """Retorna dicionário serializável dos parâmetros efetivos."""
        return asdict(self)

    @classmethod
    def m1_referencia(cls, **sobrescrever: Any) -> "ConfiguracaoSimulacao":
        """Retorna o modelo M1 congelado em C5 (`comb_prop_r720_norm_debit`)."""
        return cls(**sobrescrever)

    @classmethod
    def g1_parcimonia(cls, **sobrescrever: Any) -> "ConfiguracaoSimulacao":
        """Retorna o modelo parcimonioso #2 de C5 (`g1_selfprod_prop`, 1 hipótese sobre a base herdada)."""
        dados = dict(
            nome="g1_selfprod_prop",
            mig_norm_mode="inherited",
            fix_buy_debit=False,
        )
        dados.update(sobrescrever)
        return cls(**dados)

    @classmethod
    def controle_herdado(cls, **sobrescrever: Any) -> "ConfiguracaoSimulacao":
        """Retorna o controle literal herdado de 2017 (`ref_herdado_r720`)."""
        dados = dict(
            nome="ref_herdado_r720",
            selfprod_mode="fixed",
            mig_norm_mode="inherited",
            fix_buy_debit=False,
        )
        dados.update(sobrescrever)
        return cls(**dados)

    @classmethod
    def m2_conservacao(cls, **sobrescrever: Any) -> "ConfiguracaoSimulacao":
        """Retorna o contrafactual M2 com fechamento físico completo sobre M1."""
        dados = dict(
            nome="M2_completo",
            fix_buy_debit=True,
            fix_sell_cap=True,
            fix_buy_ration=True,
        )
        dados.update(sobrescrever)
        return cls(**dados)
