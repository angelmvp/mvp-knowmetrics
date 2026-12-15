"""Entradas lanzadas (IP).

En la notación del béisbol, 6.1 significa 6 entradas y un tercio (19 outs),
y 6.2 significa 6 entradas y dos tercios (20 outs). Nunca se usa como decimal.
Internamente se trabaja con outs (tercios de entrada), que son enteros.
"""

from __future__ import annotations


def ip_to_outs(value: float | int | str) -> int:
    """Convierte IP en notación de béisbol (6.1, "6.2", 200) a outs enteros."""
    text = str(value).strip()
    if text.startswith("-"):
        raise ValueError(f"IP no puede ser negativa: {value!r}")
    if "." not in text:
        return int(text) * 3
    whole, frac = text.split(".", 1)
    frac = frac.rstrip("0") or "0"
    if frac not in {"0", "1", "2"}:
        raise ValueError(f"Fracción de IP inválida (solo .0, .1 o .2): {value!r}")
    return int(whole or "0") * 3 + int(frac)


def outs_to_ip(outs: int) -> float:
    """Outs a entradas reales (6⅓ → 6.3333...). Para calcular tasas."""
    return outs / 3


def format_ip(outs: int) -> str:
    """Outs a notación de béisbol: 19 → "6.1"."""
    return f"{outs // 3}.{outs % 3}"
