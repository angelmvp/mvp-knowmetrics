# AGENTS.md: servicio models

- Carga modelos XGBoost de `models/<liga>/stuff_<Tipo>.json` (solo lectura). **No entrena.**
- Un modelo = una liga + un tipo de lanzamiento. Nunca mezclar.
- El orden y los nombres de las 16 variables son los del modelo (`FEATURES` en `models_svc/features.py`). Si el modelo trae otros, falla con un mensaje claro.
- El Stuff+ final depende de decisiones abiertas (D-02). Mientras no se resuelvan, `POST /v1/stuff/score` devuelve las probabilidades y el campo `stuff_plus` en `null`. No inventes `class_values`, `mean` ni `std`.
- Al agregar un modelo: actualiza `models/README.md` (hash SHA-256, versión de xgboost, notas) y las pruebas de regresión.
- Fija la versión de `xgboost` y prueba al actualizarla.
