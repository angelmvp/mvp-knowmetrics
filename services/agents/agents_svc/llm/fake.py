"""LLM falso y determinista para pruebas."""

from __future__ import annotations

from .base import Message


class FakeLLM:
    def __init__(self, reply: str = "respuesta de prueba"):
        self.reply = reply
        self.calls: list[list[Message]] = []

    def complete(self, messages: list[Message], **kwargs) -> str:
        self.calls.append(messages)
        return self.reply
