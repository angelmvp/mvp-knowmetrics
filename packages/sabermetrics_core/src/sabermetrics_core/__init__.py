"""Núcleo de cálculo sabermétrico. Sin red, sin disco, sin LLM."""

from .direction import is_higher_better
from .innings import format_ip, ip_to_outs, outs_to_ip
from .qualification import (
    min_outs_pitcher,
    min_plate_appearances,
    qualifies_batter,
    qualifies_pitcher,
)
from .rates import (
    avg,
    babip,
    bb9,
    bb_pct,
    era,
    fip,
    iso,
    k9,
    k_pct,
    obp,
    ops,
    slg,
    total_bases,
    whip,
)

__all__ = [
    "avg",
    "babip",
    "bb9",
    "bb_pct",
    "era",
    "fip",
    "format_ip",
    "ip_to_outs",
    "is_higher_better",
    "iso",
    "k9",
    "k_pct",
    "min_outs_pitcher",
    "min_plate_appearances",
    "obp",
    "ops",
    "outs_to_ip",
    "qualifies_batter",
    "qualifies_pitcher",
    "slg",
    "total_bases",
    "whip",
]
