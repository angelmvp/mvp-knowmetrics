"""Tasas y métricas básicas. Devuelven None si el denominador es cero."""

from __future__ import annotations


def _div(num: float, den: float) -> float | None:
    return None if den == 0 else num / den


def total_bases(h: int, b2: int, b3: int, hr: int) -> int:
    """Bases totales: sencillos + 2·dobles + 3·triples + 4·jonrones."""
    return h + b2 + 2 * b3 + 3 * hr


def avg(h: int, ab: int) -> float | None:
    return _div(h, ab)


def obp(h: int, bb: int, hbp: int, ab: int, sf: int) -> float | None:
    return _div(h + bb + hbp, ab + bb + hbp + sf)


def slg(tb: int, ab: int) -> float | None:
    return _div(tb, ab)


def ops(obp_value: float | None, slg_value: float | None) -> float | None:
    if obp_value is None or slg_value is None:
        return None
    return obp_value + slg_value


def iso(tb: int, h: int, ab: int) -> float | None:
    """Poder aislado: (TB − H) / AB, igual a SLG − AVG."""
    return _div(tb - h, ab)


def babip(h: int, hr: int, ab: int, so: int, sf: int) -> float | None:
    return _div(h - hr, ab - so - hr + sf)


def k_pct(so: int, pa: int) -> float | None:
    return _div(so, pa)


def bb_pct(bb: int, pa: int) -> float | None:
    return _div(bb, pa)


def era(er: int, outs: int) -> float | None:
    """ERA = 9 · ER / IP, con IP = outs / 3."""
    return _div(27 * er, outs)


def whip(bb: int, h: int, outs: int) -> float | None:
    return _div(3 * (bb + h), outs)


def k9(so: int, outs: int) -> float | None:
    return _div(27 * so, outs)


def bb9(bb: int, outs: int) -> float | None:
    return _div(27 * bb, outs)


def fip(hr: int, bb: int, hbp: int, so: int, outs: int, constant: float) -> float | None:
    """FIP = (13·HR + 3·(BB+HBP) − 2·K) / IP + constante de liga."""
    base = _div(3 * (13 * hr + 3 * (bb + hbp) - 2 * so), outs)
    return None if base is None else base + constant
