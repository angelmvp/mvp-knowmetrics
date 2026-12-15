import pytest
from agents_svc.llm.base import Message
from agents_svc.llm.factory import get_llm
from agents_svc.llm.fake import FakeLLM
from agents_svc.main import app
from fastapi.testclient import TestClient

client = TestClient(app)


def test_fake_llm_es_determinista():
    llm = FakeLLM("hola")
    msgs: list[Message] = [{"role": "user", "content": "x"}]
    assert llm.complete(msgs) == "hola"
    assert llm.calls == [msgs]


def test_factory():
    assert isinstance(get_llm("fake"), FakeLLM)
    with pytest.raises(NotImplementedError):
        get_llm("groq")
    with pytest.raises(ValueError):
        get_llm("otro")


def test_health_y_chat_pendiente():
    assert client.get("/health").json()["service"] == "agents"
    r = client.post("/v1/chat", json={"message": "hola"})
    assert r.status_code == 501
