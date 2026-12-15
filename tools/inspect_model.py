"""Resume un modelo XGBoost guardado como JSON, sin necesitar xgboost.

Uso: python tools/inspect_model.py models/pendiente_liga/stuff_Curveball.json
"""

import hashlib
import json
import sys
from pathlib import Path


def main(path: str) -> None:
    p = Path(path)
    raw = p.read_bytes()
    data = json.loads(raw)
    learner = data["learner"]
    model = learner["gradient_booster"]["model"]
    params = learner["learner_model_param"]
    trees = model["trees"]
    max_nodes = max(int(t["tree_param"]["num_nodes"]) for t in trees)
    n_classes = int(params["num_class"])

    print(f"Archivo        : {p.name} ({len(raw) / 1e6:.2f} MB)")
    print(f"SHA-256        : {hashlib.sha256(raw).hexdigest()}")
    print(f"Versión XGBoost: {'.'.join(map(str, data.get('version', [])))}")
    print(f"Objetivo       : {learner['objective']['name']}")
    print(f"Clases         : {n_classes}")
    print(f"Variables      : {params['num_feature']}")
    for i, name in enumerate(learner.get("feature_names", []), start=1):
        print(f"  {i:>2}. {name}")
    print(
        f"Árboles        : {len(trees)} (= {len(trees) // max(n_classes, 1)} rondas x {n_classes})"
    )
    print(f"Nodos por árbol (máx.): {max_nodes}")
    print(f"base_score     : {params['base_score']}")
    print(f"Atributos      : {learner.get('attributes') or 'vacíos (no dicen liga ni clases)'}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
