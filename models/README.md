# Modelos

Modelos Stuff+ en JSON de XGBoost, uno por **liga** y **tipo de lanzamiento**. Convención y detalles en [docs/02-stuff-plus-por-liga.md](../docs/02-stuff-plus-por-liga.md).

```
models/
  mlb/    stuff_<Tipo>.json
  milb/   stuff_<Tipo>.json
  lmb/    stuff_<Tipo>.json
  pendiente_liga/   # sin clasificar todavía
```

## Tabla de modelos

| Liga | Tipo | Archivo | SHA-256 | XGBoost (guardado) | Notas |
| --- | --- | --- | --- | --- | --- |
| ¿? (D-01) | Curveball | `pendiente_liga/stuff_Curveball.json` | `9fc3d542f3d449e7a85d16a4142709b6045723f7aabf1905d395726bb407cfec` | 3.2.0 | 6 clases, 16 variables; significado de clases pendiente (D-02) |

## Cómo agregar un modelo

1. Copia el archivo a `models/<liga>/stuff_<Tipo>.json`.
2. Calcula el hash: `sha256sum models/<liga>/stuff_<Tipo>.json`.
3. Agrega la fila a la tabla de arriba.
4. Agrega la calibración en `models/<liga>/calibration.json` (ver `calibration.example.json`).
5. Corre `make test`.

## Inspeccionar un modelo

```bash
python tools/inspect_model.py models/pendiente_liga/stuff_Curveball.json
```
