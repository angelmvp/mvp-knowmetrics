"""Interfaz del proveedor de LLM. Los nodos del grafo solo conocen esta interfaz."""

from __future__ import annotations

from typing import Protocol, TypedDict


class Message(TypedDict):
    role: str  # "system" | "user" | "assistant"
    content: str


class LLMClient(Protocol):
    def complete(self, messages: list[Message], **kwargs) -> str: ...
