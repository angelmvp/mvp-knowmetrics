import pytest
from models_svc.scoring import stuff_plus_from_probs


def test_stuff_plus_promedio_es_100():
    # EV = 0.5*1 + 0.5*3 = 2.0; con media 2.0 el z es 0 -> 100
    assert stuff_plus_from_probs([0.5, 0.5], [1, 3], 1, 2.0, 1.0) == pytest.approx(100)


def test_stuff_plus_una_desviacion_suma_10():
    # EV = 3.0, media 2.0, std 1.0 -> z = 1 -> 110
    assert stuff_plus_from_probs([0.0, 1.0], [1, 3], 1, 2.0, 1.0) == pytest.approx(110)
    # con orientacion -1 el mismo EV baja a 90
    assert stuff_plus_from_probs([0.0, 1.0], [1, 3], -1, 2.0, 1.0) == pytest.approx(90)


def test_validaciones():
    with pytest.raises(ValueError):
        stuff_plus_from_probs([1.0], [1, 2], 1, 0.0, 1.0)
    with pytest.raises(ValueError):
        stuff_plus_from_probs([1.0], [1.0], 1, 0.0, 0.0)
    with pytest.raises(ValueError):
        stuff_plus_from_probs([1.0], [1.0], 0, 0.0, 1.0)
