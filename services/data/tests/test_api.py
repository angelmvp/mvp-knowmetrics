from data_svc.main import app
from fastapi.testclient import TestClient

client = TestClient(app)


def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok", "service": "data"}
    assert "X-Request-ID" in r.headers


def test_meta_sin_datos():
    r = client.get("/v1/meta")
    assert r.status_code in (501, 503)
    assert r.json()["error"]["code"] in {"data_not_loaded", "not_implemented"}


def test_calc_batting_rates():
    body = {"ab": 500, "h": 150, "b2": 30, "b3": 3, "hr": 25, "bb": 60, "hbp": 5, "sf": 5}
    r = client.post("/v1/calc/batting-rates", json=body)
    assert r.status_code == 200
    data = r.json()
    assert data["avg"] == 0.3
    assert abs(data["slg"] - 0.522) < 1e-9
    assert abs(data["ops"] - 0.899193) < 1e-6


def test_calc_rechaza_negativos():
    r = client.post("/v1/calc/batting-rates", json={"ab": -1, "h": 0})
    assert r.status_code == 422
