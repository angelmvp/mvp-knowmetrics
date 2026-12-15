import pytest
from sabermetrics_core import (
    avg,
    babip,
    bb9,
    era,
    fip,
    iso,
    k9,
    obp,
    ops,
    slg,
    total_bases,
    whip,
)

# Todos los valores esperados se calcularon a mano a partir de las fórmulas
# del glosario (docs/07-glosario.md).


def test_avg():
    assert avg(150, 500) == pytest.approx(0.300)


def test_obp():
    # (150 + 60 + 5) / (500 + 60 + 5 + 5) = 215 / 570
    assert obp(h=150, bb=60, hbp=5, ab=500, sf=5) == pytest.approx(0.377193, abs=1e-6)


def test_slg_y_total_bases():
    tb = total_bases(h=150, b2=30, b3=3, hr=25)
    assert tb == 261  # 150 + 30 + 2*3 + 3*25
    assert slg(tb, 500) == pytest.approx(0.522)


def test_ops_suma():
    assert ops(0.377193, 0.522) == pytest.approx(0.899193, abs=1e-6)
    assert ops(None, 0.5) is None


def test_iso():
    assert iso(tb=261, h=150, ab=500) == pytest.approx(0.222)


def test_babip():
    # (150 - 25) / (500 - 100 - 25 + 5) = 125 / 380
    assert babip(h=150, hr=25, ab=500, so=100, sf=5) == pytest.approx(0.328947, abs=1e-6)


def test_era_whip_k9_bb9_con_200_ip():
    outs = 600  # 200 IP
    assert era(er=70, outs=outs) == pytest.approx(3.15)  # 9 * 70 / 200
    assert whip(bb=50, h=180, outs=outs) == pytest.approx(1.15)  # 230 / 200
    assert k9(so=220, outs=outs) == pytest.approx(9.9)
    assert bb9(bb=50, outs=outs) == pytest.approx(2.25)


def test_fip():
    # (13*20 + 3*(40+5) - 2*180) / 200 + 3.10 = 35 / 200 + 3.10
    assert fip(hr=20, bb=40, hbp=5, so=180, outs=600, constant=3.10) == pytest.approx(3.275)


def test_denominador_cero_devuelve_none():
    assert avg(0, 0) is None
    assert era(0, 0) is None
    assert fip(0, 0, 0, 0, 0, 3.1) is None
