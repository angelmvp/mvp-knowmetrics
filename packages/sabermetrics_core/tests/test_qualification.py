import pytest
from sabermetrics_core import (
    is_higher_better,
    min_outs_pitcher,
    min_plate_appearances,
    qualifies_batter,
    qualifies_pitcher,
)


def test_minimos_temporada_completa():
    assert min_plate_appearances(162) == 502
    assert min_outs_pitcher(162) == 486  # 162 IP


def test_minimos_temporada_acortada():
    assert min_plate_appearances(60) == 186
    assert min_outs_pitcher(60) == 180  # 60 IP


def test_califica():
    assert qualifies_batter(502, 162)
    assert not qualifies_batter(501, 162)
    assert qualifies_pitcher(486, 162)
    assert not qualifies_pitcher(485, 162)


def test_direccion_de_metricas():
    assert is_higher_better("OPS") is True
    assert is_higher_better("era") is False
    with pytest.raises(KeyError):
        is_higher_better("XYZ")
