"""Prueba con el JSON real incluido en el repo. Se omite si falta xgboost o el archivo.

Los valores de entrada son inventados: solo se comprueba que el modelo carga y
devuelve 6 probabilidades que suman 1, no que tengan sentido analítico.
"""

import shutil
from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from models_svc.features import FEATURES
from models_svc.main import create_app

pytest.importorskip("xgboost")

REAL = Path(__file__).resolve().parents[3] / "models" / "pendiente_liga" / "stuff_Curveball.json"
pytestmark = pytest.mark.skipif(not REAL.exists(), reason="falta el modelo de ejemplo")

SAMPLE = {
    "RelSpeed": 78.0,
    "SpinRate": 2400.0,
    "SpinAxis_sin": 0.5,
    "SpinAxis_cos": -0.8,
    "InducedVertBreak": -8.0,
    "HorzBreak_m": 10.0,
    "RelHeight": 1.8,
    "RelSide_m": 0.5,
    "Extension": 1.9,
    "VertRelAngle": -5.0,
    "HorzRelAngle_m": 2.0,
    "same_hand": 1,
    "speed_diff": -12.0,
    "ivb_diff": -10.0,
    "hb_diff": 5.0,
    "density_index": 1.0,
}


@pytest.fixture()
def client(tmp_path):
    folder = tmp_path / "mlb"  # la liga aquí es arbitraria: solo para la prueba
    folder.mkdir()
    shutil.copy(REAL, folder / "stuff_Curveball.json")
    return TestClient(create_app(str(tmp_path)))


def test_lista_modelos(client):
    body = client.get("/v1/models").json()
    assert body["features"] == FEATURES
    assert body["models"] == [{"league": "mlb", "pitch_type": "curveball"}]


def test_score_devuelve_6_probabilidades(client):
    r = client.post(
        "/v1/stuff/score",
        json={"league": "mlb", "pitch_type": "Curveball", "features": SAMPLE},
    )
    assert r.status_code == 200
    body = r.json()
    assert len(body["class_probabilities"]) == 6
    assert sum(body["class_probabilities"]) == pytest.approx(1.0, abs=1e-4)
    assert body["stuff_plus"] is None
    assert body["stuff_plus_status"] == "calibration_pending"


def test_modelo_inexistente_404(client):
    r = client.post(
        "/v1/stuff/score",
        json={"league": "lmb", "pitch_type": "slider", "features": SAMPLE},
    )
    assert r.status_code == 404


def test_faltan_variables_422(client):
    incompleta = {k: v for k, v in SAMPLE.items() if k != "SpinRate"}
    r = client.post(
        "/v1/stuff/score",
        json={"league": "mlb", "pitch_type": "curveball", "features": incompleta},
    )
    assert r.status_code == 422
    assert r.json()["error"]["code"] == "invalid_features"
