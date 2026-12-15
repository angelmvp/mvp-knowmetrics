import pytest
from sabermetrics_core import format_ip, ip_to_outs, outs_to_ip


def test_ip_notacion_beisbol():
    assert ip_to_outs(6.1) == 19  # 6 entradas y un tercio
    assert ip_to_outs("6.2") == 20  # 6 entradas y dos tercios
    assert ip_to_outs(200) == 600
    assert ip_to_outs("200.0") == 600


def test_ip_invalida():
    with pytest.raises(ValueError):
        ip_to_outs("6.3")
    with pytest.raises(ValueError):
        ip_to_outs(-1)


def test_outs_a_entradas():
    assert outs_to_ip(19) == pytest.approx(6.3333333)
    assert format_ip(19) == "6.1"
    assert format_ip(20) == "6.2"
