"""Calibración por liga y tipo: models/<liga>/calibration.json.

Solo se usa si la entrada trae "confirmed": true. Los valores de ejemplo
(models/calibration.example.json) son marcadores y no deben usarse.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Calibration:
    class_values: list[float]
    orientation: int
    mean: float
    std: float


def load_calibration(base_dir: str | Path, league: str, pitch_type: str) -> Calibration | None:
    path = Path(base_dir) / league / "calibration.json"
    if not path.exists():
        return None
    data = json.loads(path.read_text(encoding="utf-8"))
    entry = data.get(pitch_type.lower())
    if not entry or entry.get("confirmed") is not True:
        return None
    return Calibration(
        class_values=list(entry["class_values"]),
        orientation=int(entry["orientation"]),
        mean=float(entry["mean"]),
        std=float(entry["std"]),
    )
