# 02. Stuff+ por liga y tipo de lanzamiento

## Resumen

Hay un modelo por **liga** (LMB, MLB, MiLB) y por **tipo de lanzamiento**. Cada modelo es un JSON de XGBoost. La escala de Stuff+ se calcula **por liga** (y por tipo), porque el nivel promedio de cada liga es distinto: un 100 en una liga no equivale a un 100 en otra.

## Lo que se observó en el archivo recibido

Archivo: `stuff_Curveball.json` (2.0 MB, SHA-256 `9fc3d542f3d449e7a85d16a4142709b6045723f7aabf1905d395726bb407cfec`). Datos comprobados al inspeccionarlo con `tools/inspect_model.py` y con `xgboost`:

| Dato | Valor |
| --- | --- |
| Formato | XGBoost guardado como JSON, versión 3.2.0 |
| Objetivo | `multi:softprob` con **6 clases** |
| Variables de entrada | 16 (lista abajo) |
| Árboles | 1188 = 198 rondas × 6 clases |
| Tamaño de árbol | máximo 31 nodos (profundidad máxima 4) |
| `base_score` | vector de 6 valores, uno por clase |
| Metadatos (`attributes`) | vacíos: el archivo no dice qué significan las clases ni la liga |
| Carga | se carga con `xgboost` 3.4.1 y devuelve 6 probabilidades que suman 1 |

La carga se probó con valores de entrada inventados, solo para comprobar que el modelo funciona; esas salidas no tienen valor analítico.

### Variables de entrada (en el orden del modelo)

| # | Nombre | Lectura probable (por confirmar) |
| --- | --- | --- |
| 1 | `RelSpeed` | Velocidad de salida del lanzamiento |
| 2 | `SpinRate` | Giro (rpm) |
| 3 | `SpinAxis_sin` | Seno del eje de giro |
| 4 | `SpinAxis_cos` | Coseno del eje de giro |
| 5 | `InducedVertBreak` | Movimiento vertical inducido |
| 6 | `HorzBreak_m` | Movimiento horizontal (el sufijo `_m` no está claro: ¿metros o espejado por mano?) |
| 7 | `RelHeight` | Altura de liberación |
| 8 | `RelSide_m` | Posición lateral de liberación (sufijo `_m`, igual duda) |
| 9 | `Extension` | Extensión |
| 10 | `VertRelAngle` | Ángulo vertical de liberación |
| 11 | `HorzRelAngle_m` | Ángulo horizontal de liberación (sufijo `_m`) |
| 12 | `same_hand` | 1 si lanzador y bateador usan la misma mano |
| 13 | `speed_diff` | Diferencia de velocidad respecto a una referencia del pitcher (¿bola rápida?) |
| 14 | `ivb_diff` | Diferencia de movimiento vertical respecto a esa referencia |
| 15 | `hb_diff` | Diferencia de movimiento horizontal respecto a esa referencia |
| 16 | `density_index` | Índice de densidad del aire (probablemente relacionado con altitud y clima) |

La columna "lectura probable" es una inferencia a partir de los nombres. **No es información confirmada**. Los nombres recuerdan a las columnas de datos tipo TrackMan, pero eso tampoco está confirmado.

## Lo que NO se sabe (decisiones abiertas)

Ver [08-decisiones-abiertas.md](08-decisiones-abiertas.md):

- **D-01.** A qué liga pertenece cada archivo y qué ligas y tipos existen.
- **D-02.** Qué significa cada una de las 6 clases y cómo se convierte la salida del modelo en un Stuff+ (por ejemplo, valor esperado de cada clase, signo, escala).
- **D-03.** Unidades y significado del sufijo `_m`, y cómo se construye `density_index`.
- **D-13.** Si las tres ligas usan el mismo esquema de 16 variables.

Hasta resolverlas, el servicio `models` expone las **probabilidades por clase** y devuelve **501** para el Stuff+ final.

## Convención de carpetas

```
models/
  README.md                 # tabla de modelos, hashes y notas
  calibration.example.json  # ejemplo de calibración por liga y tipo
  mlb/    stuff_<Tipo>.json
  milb/   stuff_<Tipo>.json
  lmb/    stuff_<Tipo>.json
  pendiente_liga/           # archivos aún sin clasificar
    stuff_Curveball.json
```

- La carpeta es la **liga** (`mlb`, `milb`, `lmb`).
- El archivo se llama `stuff_<Tipo>.json` (por ejemplo `stuff_Curveball.json`), igual que como ya los tienes. El servicio deriva el tipo de lanzamiento del nombre, en minúsculas.
- Cada modelo tiene su fila en `models/README.md` con hash SHA-256, versión de XGBoost, fecha y notas.

## Calibración por liga y tipo

Para pasar de probabilidades a Stuff+ hacen falta parámetros que dependen de la liga y del tipo de lanzamiento. Se guardan en `models/<liga>/calibration.json` (ver `models/calibration.example.json`):

```json
{
  "curveball": {
    "confirmed": false,
    "class_values": [0, 0, 0, 0, 0, 0],
    "orientation": 1,
    "mean": 0.0,
    "std": 1.0
  }
}
```

Propuesta de cálculo (a confirmar con el notebook de entrenamiento):

1. Valor esperado del lanzamiento: `ev = Σ p_i · class_values_i`.
2. Normalización dentro de la liga y el tipo: `z = (ev − mean) / std`.
3. Escala: `stuff_plus = 100 + 10 · orientation · z` (100 es el promedio de la liga y 10 puntos son una desviación estándar; `orientation` es +1 o −1 según el sentido de `class_values`).
4. Agregación por pitcher: promedio ponderado por número de lanzamientos, con un mínimo de lanzamientos para aparecer.

Los valores de `class_values`, `mean` y `std` están en cero/uno como marcador. **No usar estos números como resultados reales.** El servicio solo usa una entrada si trae `"confirmed": true`; sin eso, `stuff_plus` queda en `null` con estado `calibration_pending`.

## Por qué por liga

- Las distribuciones de velocidad, giro y movimiento cambian entre ligas.
- La referencia de "promedio" cambia: un Stuff+ de 105 en MiLB y uno de 105 en MLB no significan lo mismo.
- La interfaz debe avisar siempre que el Stuff+ es **relativo a la liga** y no comparar entre ligas sin decirlo. Una equivalencia entre ligas, si se quisiera, sería un análisis aparte.

## Dependencias entre lanzamientos

`speed_diff`, `ivb_diff` y `hb_diff` parecen comparar un lanzamiento con otro del mismo pitcher. Si es así, puntuar un lanzamiento requiere el perfil de referencia del pitcher (por ejemplo, su bola rápida), y el servicio debe recibirlo o calcularlo. Se confirma en D-02.

## Validación sugerida

- Distribución del Stuff+ por tipo y liga: media cercana a 100 y desviación cercana a 10 (con tolerancia a definir).
- Correlación con resultados observados en datos no usados en el entrenamiento (por ejemplo, tasa de swings fallados).
- Estabilidad entre temporadas.
- Prueba de regresión: un conjunto pequeño de lanzamientos con probabilidades esperadas, guardadas, para detectar cambios no intencionados al actualizar `xgboost`.

## Reproducibilidad

- Fijar la versión de `xgboost` en `services/models/requirements.txt`. Los archivos fueron guardados con la 3.2.0 y se cargaron sin problema con la 3.4.1, pero conviene fijar una versión y probar al actualizar.
- Guardar el hash de cada modelo en `models/README.md`.
- No reentrenar dentro de la aplicación.

## Qué falta de los modelos

- Recibir el resto de archivos (por liga y por tipo) y el notebook de entrenamiento.
- Confirmar D-01, D-02, D-03 y D-13.
- Definir el mínimo de lanzamientos para mostrar un pitcher en cada liga.
- Decidir si Location+ y Pitching+ existen como modelos aparte o si se omiten (CU-11).
