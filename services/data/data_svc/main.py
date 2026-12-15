"""Servicio de datos (andamio). Contratos en docs/01-arquitectura.md."""

from __future__ import annotations

import os
import uuid
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field
from sabermetrics_core import avg, obp, ops, slg, total_bases

app = FastAPI(title="sabermetria-data", version="0.1.0")


@app.middleware("http")
async def request_id(request: Request, call_next):
    rid = request.headers.get("X-Request-ID") or str(uuid.uuid4())
    response = await call_next(request)
    response.headers["X-Request-ID"] = rid
    return response


def error(status: int, code: str, message: str) -> JSONResponse:
    return JSONResponse(status_code=status, content={"error": {"code": code, "message": message}})


@app.get("/health")
def health() -> dict:
    return {"status": "ok", "service": "data"}


@app.get("/v1/meta")
def meta():
    path = Path(os.getenv("DUCKDB_PATH", "./data/serving/sabermetria.duckdb"))
    if not path.exists():
        return error(503, "data_not_loaded", "Aún no hay datos cargados (ver CU-00 y CU-01).")
    return error(501, "not_implemented", "Metadatos pendientes de implementar (etapa 2).")


class BattingCounts(BaseModel):
    ab: int = Field(ge=0)
    h: int = Field(ge=0)
    b2: int = Field(ge=0, default=0)
    b3: int = Field(ge=0, default=0)
    hr: int = Field(ge=0, default=0)
    bb: int = Field(ge=0, default=0)
    hbp: int = Field(ge=0, default=0)
    sf: int = Field(ge=0, default=0)


@app.post("/v1/calc/batting-rates")
def calc_batting_rates(c: BattingCounts) -> dict:
    tb = total_bases(c.h, c.b2, c.b3, c.hr)
    o = obp(c.h, c.bb, c.hbp, c.ab, c.sf)
    s = slg(tb, c.ab)
    return {"avg": avg(c.h, c.ab), "obp": o, "slg": s, "ops": ops(o, s), "total_bases": tb}
