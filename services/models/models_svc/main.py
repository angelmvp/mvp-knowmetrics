"""Servicio de modelos Stuff+ por liga y tipo de lanzamiento. Contratos en docs/01."""

from __future__ import annotations

import os
import uuid
from typing import Literal

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel

from .calibration import load_calibration
from .features import FEATURES
from .registry import ModelRegistry
from .scoring import class_probabilities, stuff_plus_from_probs


def error(status: int, code: str, message: str) -> JSONResponse:
    return JSONResponse(status_code=status, content={"error": {"code": code, "message": message}})


class ScoreRequest(BaseModel):
    league: Literal["mlb", "milb", "lmb"]
    pitch_type: str
    features: dict[str, float]


def create_app(models_dir: str) -> FastAPI:
    app = FastAPI(title="sabermetria-models", version="0.1.0")
    registry = ModelRegistry(models_dir)

    @app.middleware("http")
    async def request_id(request: Request, call_next):
        rid = request.headers.get("X-Request-ID") or str(uuid.uuid4())
        response = await call_next(request)
        response.headers["X-Request-ID"] = rid
        return response

    @app.get("/health")
    def health() -> dict:
        return {"status": "ok", "service": "models", "models": len(registry.discover())}

    @app.get("/v1/models")
    def list_models() -> dict:
        return {
            "features": FEATURES,
            "models": [
                {"league": k.league, "pitch_type": k.pitch_type} for k in registry.discover()
            ],
        }

    @app.post("/v1/stuff/score")
    def score(req: ScoreRequest):
        try:
            booster = registry.load(req.league, req.pitch_type)
        except KeyError:
            return error(
                404, "model_not_found", f"No hay modelo para {req.league}/{req.pitch_type}"
            )
        try:
            probs = class_probabilities(booster, req.features)
        except ValueError as exc:
            return error(422, "invalid_features", str(exc))

        calibration = load_calibration(models_dir, req.league, req.pitch_type)
        if calibration is None:
            stuff, status = None, "calibration_pending"
        else:
            stuff = stuff_plus_from_probs(
                probs,
                calibration.class_values,
                calibration.orientation,
                calibration.mean,
                calibration.std,
            )
            status = "ok"
        return {
            "league": req.league,
            "pitch_type": req.pitch_type.lower(),
            "class_probabilities": probs,
            "stuff_plus": stuff,
            "stuff_plus_status": status,
        }

    return app


app = create_app(os.getenv("MODELS_DIR", "./models"))
