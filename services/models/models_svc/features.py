"""Variables de entrada de los modelos Stuff+, en el orden del modelo.

Observadas en stuff_Curveball.json (docs/02-stuff-plus-por-liga.md). Si los modelos
de otras ligas o tipos usan otras variables, es la decisión abierta D-13.
"""

FEATURES: list[str] = [
    "RelSpeed",
    "SpinRate",
    "SpinAxis_sin",
    "SpinAxis_cos",
    "InducedVertBreak",
    "HorzBreak_m",
    "RelHeight",
    "RelSide_m",
    "Extension",
    "VertRelAngle",
    "HorzRelAngle_m",
    "same_hand",
    "speed_diff",
    "ivb_diff",
    "hb_diff",
    "density_index",
]
