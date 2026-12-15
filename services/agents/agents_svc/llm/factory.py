"""Elige el proveedor según LLM_PROVIDER. Los adaptadores reales están pendientes (D-08)."""

from __future__ import annotations

import os

from .base import LLMClient
from .fake import FakeLLM

PENDING = {"groq", "gemini", "ollama"}


def get_llm(provider: str | None = None) -> LLMClient:
    name = (provider or os.getenv("LLM_PROVIDER", "fake")).lower()
    if name == "fake":
        return FakeLLM()
    if name in PENDING:
        raise NotImplementedError(f"Adaptador '{name}' pendiente (ver decisión D-08).")
    raise ValueError(f"Proveedor desconocido: {name!r}")
