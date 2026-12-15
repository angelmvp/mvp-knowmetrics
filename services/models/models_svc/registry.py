"""Registro de modelos: models/<liga>/stuff_<Tipo>.json (solo lectura)."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from .features import FEATURES

LEAGUES = ("mlb", "milb", "lmb")
PREFIX = "stuff_"


@dataclass(frozen=True)
class ModelKey:
    league: str
    pitch_type: str  # en minúsculas, derivado del nombre del archivo


class ModelRegistry:
    def __init__(self, base_dir: str | Path):
        self.base_dir = Path(base_dir)
        self._cache: dict[ModelKey, object] = {}

    def discover(self) -> list[ModelKey]:
        keys: list[ModelKey] = []
        for league in LEAGUES:
            folder = self.base_dir / league
            if not folder.is_dir():
                continue
            for path in sorted(folder.glob(f"{PREFIX}*.json")):
                pitch_type = path.stem[len(PREFIX) :].lower()
                keys.append(ModelKey(league, pitch_type))
        return keys

    def path_for(self, key: ModelKey) -> Path | None:
        folder = self.base_dir / key.league
        if not folder.is_dir():
            return None
        for path in folder.glob(f"{PREFIX}*.json"):
            if path.stem[len(PREFIX) :].lower() == key.pitch_type:
                return path
        return None

    def load(self, league: str, pitch_type: str):
        """Carga (y guarda en caché) el Booster. Lanza KeyError si no existe."""
        key = ModelKey(league.lower(), pitch_type.lower())
        if key in self._cache:
            return self._cache[key]
        path = self.path_for(key)
        if path is None:
            raise KeyError(f"No hay modelo para {key.league}/{key.pitch_type}")
        import xgboost as xgb  # import tardío: las pruebas puras no lo necesitan

        booster = xgb.Booster()
        booster.load_model(str(path))
        if list(booster.feature_names or []) != FEATURES:
            raise ValueError(
                f"Las variables de {path.name} no coinciden con FEATURES (decisión D-13): "
                f"{booster.feature_names}"
            )
        self._cache[key] = booster
        return booster
