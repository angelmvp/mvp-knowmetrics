"""Servicio de agentes (andamio). El orquestador llega en la etapa 6."""

from __future__ import annotations

import uuid

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel

app = FastAPI(title="sabermetria-agents", version="0.1.0")


@app.middleware("http")
async def request_id(request: Request, call_next):
    rid = request.headers.get("X-Request-ID") or str(uuid.uuid4())
    response = await call_next(request)
    response.headers["X-Request-ID"] = rid
    return response


class ChatRequest(BaseModel):
    message: str
    level: str = "aficionado"  # nunca | aficionado | numeros


@app.get("/health")
def health() -> dict:
    return {"status": "ok", "service": "agents"}


@app.post("/v1/chat")
def chat(_: ChatRequest):
    return JSONResponse(
        status_code=501,
        content={
            "error": {"code": "not_implemented", "message": "Orquestador pendiente (etapa 6)."}
        },
    )
