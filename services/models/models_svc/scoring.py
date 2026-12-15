"""Probabilidades por clase y paso a Stuff+.

El significado de las 6 clases y la fórmula final del Stuff+ son decisiones
abiertas (D-02). stuff_plus_from_probs es una PROPUESTA genérica; no se usa en
la API hasta que la calibración esté confirmada.
"""

from __future__ import annotations

import numpy as np

from .features import FEATURES


def class_probabilities(booster, features: dict[str, float]) -> list[float]:
    missing = [name for name in FEATURES if name not in features]
    if missing:
        raise ValueError(f"Faltan variables: {missing}")
    import xgboost as xgb

    row = np.array([[float(features[name]) for name in FEATURES]], dtype=float)
    dmat = xgb.DMatrix(row, feature_names=FEATURES)
    return [float(p) for p in booster.predict(dmat)[0]]


def stuff_plus_from_probs(
    probs: list[float],
    class_values: list[float],
    orientation: int,
    mean: float,
    std: float,
) -> float:
    """100 + 10 · orientation · (EV − mean) / std, con EV = Σ p_i · v_i."""
    if len(probs) != len(class_values):
        raise ValueError("probs y class_values deben tener la misma longitud")
    if std <= 0:
        raise ValueError("std debe ser positiva")
    if orientation not in (-1, 1):
        raise ValueError("orientation debe ser +1 o -1")
    ev = sum(p * v for p, v in zip(probs, class_values, strict=True))
    return 100 + 10 * orientation * (ev - mean) / std
