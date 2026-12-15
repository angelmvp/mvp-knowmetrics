# 03. Datos

## Fuentes

| Fuente | Estado | Para qué |
| --- | --- | --- |
| Datos de lanzamientos propios (Statcast y seguimiento de otras ligas) | Descargados, sin inventariar | Stuff+, estadísticas derivadas |
| Modelos Stuff+ en JSON | Recibido 1 de N archivos | Servicio `models` |
| Estadísticas oficiales por temporada | **Falta** | IP, ER, ERA, W, L, SV, RBI, R, SB y validación |

### Estadísticas tradicionales (lo que falta)

Dos caminos que se combinan:

1. **Derivar de los lanzamientos.** Agrupando por jugador y temporada, usando el resultado que aparece en el último lanzamiento de cada turno, se obtienen PA, H, 2B, 3B, HR, BB, SO y las tasas que dependen de ellos (AVG, OBP, SLG, OPS, K%, BB%). Solo temporada regular.
2. **Fuente oficial por temporada.** Para lo que los lanzamientos no traen (IP, ER, ERA, W, L, SV, RBI, R, SB) y para validar. Para MLB se probará la **MLB Stats API** con una sola temporada antes de automatizar (los wrappers de Python existentes se describen como proyectos educativos y no comerciales; revisar términos). Alternativa a evaluar: la base de datos Lahman (CSV gratuitos; puede no incluir las temporadas más recientes).
3. **Para LMB y MiLB** no se encontró una API pública equivalente. Hasta resolverlo (D-06), esas ligas tendrán solo lo que se pueda derivar de los lanzamientos, y lo demás aparecerá como "no disponible".

## Reglas de negocio

- **Temporada regular solamente.** Se filtra por tipo de juego.
- **Entradas lanzadas:** `6.1` es 6⅓ y `6.2` es 6⅔. Se convierten a tercios de entrada antes de calcular.
- **Calificación mínima** para leaderboards: 3.1 apariciones al plato por juego de equipo (bateadores) y 1 entrada por juego de equipo (pitchers). En 162 juegos son 502 PA y 162 IP. En una temporada acortada el mínimo baja con los juegos reales. La implementación usa el entero inferior de `3.1 × juegos` (consistente con 502 en 162 juegos); **verificar contra una fuente oficial**.
- **Dirección de cada métrica:** en AVG, OBP, SLG, OPS y K/9 más alto es mejor; en ERA, WHIP y BB/9 más bajo es mejor. Guardada en una tabla de configuración.
- **Cambio de equipo a mitad de temporada:** se decide (D-04) si se muestra una fila por equipo o una total. Por defecto: fila total más desglose.
- **Totales de carrera:** se suman conteos y se recalculan las tasas; nunca se promedian promedios.
- **Cobertura:** toda respuesta incluye "Datos hasta la temporada X". Si se pregunta por algo fuera de rango, se dice que no hay datos.

## Identificadores

Los jugadores se identifican por **id**, no por nombre (hay homónimos y acentos). Hay que confirmar que los ids de cada fuente se pueden cruzar (D-04). Si no, se construye una tabla de equivalencias `players` en la capa `clean`.

## Esquema propuesto (capa `serving`)

Tablas en DuckDB. Los nombres de columnas son propuestas; se ajustan tras el inventario.

### `batting_season`

| Columna | Descripción |
| --- | --- |
| `player_id`, `season`, `league`, `team` | Claves |
| `g`, `pa`, `ab`, `h`, `b2`, `b3`, `hr`, `rbi`, `r`, `bb`, `hbp`, `sf`, `so`, `sb` | Conteos |
| `avg`, `obp`, `slg`, `ops` | Derivadas con `sabermetrics_core` |

### `pitching_season`

| Columna | Descripción |
| --- | --- |
| `player_id`, `season`, `league`, `team` | Claves |
| `g`, `gs`, `w`, `l`, `sv`, `outs` | `outs` = tercios de entrada (IP × 3), entero |
| `h`, `er`, `hr`, `bb`, `so`, `bf` | Conteos |
| `era`, `whip`, `k9`, `bb9` | Derivadas |

### `stuff_by_pitcher` (índices precalculados)

| Columna | Descripción |
| --- | --- |
| `player_id`, `season`, `league`, `pitch_type` | Claves |
| `n_pitches`, `stuff_plus` | Número de lanzamientos y valor (según calibración, ver doc 02) |

### `pitches` (capa `clean`)

Una fila por lanzamiento, con las 16 variables del modelo y las claves necesarias (jugador, juego, liga, temporada, tipo). Se define tras el inventario.

## Inventario (primer paso real)

Antes de diseñar el esquema final, ejecutar un inventario de los datos propios y guardar el resultado en `docs/esquema.md`:

- Años y ligas cubiertos, número de lanzamientos por liga.
- Columnas, tipos y porcentaje de nulos.
- Dónde está (si existe) el score de Stuff+ ya calculado: por lanzamiento o agregado.
- Si hay huecos (juegos o meses faltantes).

## Datos que no se suben a Git

`data/` está en `.gitignore`. Antes de publicar cualquier dato, revisar si se puede redistribuir (D-09).
