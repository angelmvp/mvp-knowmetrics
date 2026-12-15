"""Dirección de cada métrica: ¿más alto es mejor?"""

from __future__ import annotations

HIGHER_IS_BETTER: dict[str, bool] = {
    "AVG": True,
    "OBP": True,
    "SLG": True,
    "OPS": True,
    "ISO": True,
    "HR": True,
    "K9": True,
    "ERA": False,
    "WHIP": False,
    "BB9": False,
    "FIP": False,
}


def is_higher_better(stat: str) -> bool:
    try:
        return HIGHER_IS_BETTER[stat.upper()]
    except KeyError as exc:
        raise KeyError(f"Métrica sin dirección configurada: {stat!r}") from exc
