# 01. Arquitectura

Estado: **propuesta v1**. Los contratos son borradores; se formalizan con OpenAPI al implementar cada servicio.

## Principios

1. **El LLM nunca calcula.** Código calcula, código grafica, el LLM explica.
2. **Núcleo de cálculo como librería** (`sabermetrics_core`): pura, sin red ni disco, probada. Los servicios la importan.
3. **Servicios pequeños con contratos explícitos.** Cada uno se puede probar solo.
4. **Datos en capas** (`raw` → `clean` → `serving`). El entrenamiento ocurre fuera de los servicios.
5. **Proveedor de LLM detrás de una interfaz.** Cambiar de Groq a Gemini u Ollama no toca el resto.
6. **Local primero.** Todo corre con Docker Compose en una sola máquina.
7. **Funciones fijas, no SQL libre.** El agente solo llama a operaciones definidas.

## Vista general

```
                 ┌────────────────────────────┐
                 │  web (Streamlit)  :8501    │
                 └───────┬──────────┬─────────┘
                         │          │
              dashboards │          │ chat
                         ▼          ▼
        ┌────────────────────┐   ┌────────────────────┐
        │ data      :8001    │◄──┤ agents     :8003   │
        │ estadísticas,      │   │ LangGraph, RAG,    │
        │ leaderboards       │   │ revisor de cifras  │
        └─────────┬──────────┘   └─────────┬──────────┘
                  │                        │
        ┌─────────▼──────────┐             │
        │ models    :8002    │◄────────────┘
        │ Stuff+ por liga    │
        └────────────────────┘

        packages/sabermetrics_core  ← importada por data, models y agents
```

## Servicios

| Servicio | Puerto | Responsabilidad | Lee | Escribe |
| --- | --- | --- | --- | --- |
| `data` | 8001 | ETL, estadísticas por año, leaderboards, metadatos de cobertura | `data/raw` | `data/clean`, `data/serving` (único escritor de DuckDB) |
| `models` | 8002 | Carga modelos XGBoost por liga y tipo; puntuaciones Stuff+ e índices derivados (suerte, gemelos) | `models/`, `data/serving` (solo lectura) | nada |
| `agents` | 8003 | Orquestación LangGraph, RAG, proveedor de LLM, revisor de cifras | servicios `data` y `models` por HTTP, fichas del RAG | almacén de vectores |
| `web` | 8501 | Interfaz Streamlit; solo presenta | HTTP a `data`, `models` y `agents` | nada |

Dependencias permitidas: `web → data | models | agents`; `agents → data | models`; `models → data` (solo para leer perfiles de pitcher si hiciera falta). **Nunca** `data → agents` ni `data → models`.

## Datos en capas

| Capa | Contenido | Formato | Quién escribe |
| --- | --- | --- | --- |
| `raw` | Datos de lanzamientos tal cual llegaron | Parquet/CSV | Persona (descarga) |
| `clean` | Tablas normalizadas (`pitches`, `players`) | Parquet | ETL |
| `serving` | Tablas listas para consultar (`batting_season`, `pitching_season`, índices Stuff+ precalculados) | DuckDB | ETL |

## Contratos (borrador v1)

Todos los servicios aceptan y devuelven JSON, usan el encabezado `X-Request-ID` (se genera si no llega) y exponen `GET /health`.

### data (`:8001`)

| Método y ruta | Descripción |
| --- | --- |
| `GET /health` | Estado del servicio |
| `GET /v1/meta` | Ligas y temporadas disponibles; "datos hasta" |
| `GET /v1/players?query=` | Búsqueda de jugadores (devuelve id, nombre, equipo, años) |
| `GET /v1/players/{player_id}/batting-seasons` | Una fila por temporada y fila de carrera |
| `GET /v1/players/{player_id}/pitching-seasons` | Idem para pitchers |
| `GET /v1/leaderboards?kind=&season=&stat=&order=&limit=` | `kind`: batting o pitching; `order`: best o worst; aplica calificación mínima |
| `POST /v1/calc/batting-rates` | Calcula AVG, OBP, SLG, OPS desde conteos (usa `sabermetrics_core`) |

Ejemplo de respuesta de un leaderboard:

```json
{
  "kind": "batting",
  "season": 2024,
  "stat": "OPS",
  "order": "best",
  "qualification": {"rule": "3.1 PA por juego de equipo", "team_games": 162, "min_pa": 502},
  "data_through": "2024",
  "rows": [{"rank": 1, "player_id": "000000", "name": "Nombre", "team": "XXX", "value": 1.012}]
}
```

### models (`:8002`)

| Método y ruta | Descripción |
| --- | --- |
| `GET /health` | Estado y modelos cargados |
| `GET /v1/models` | Lista de `liga/tipo de lanzamiento` disponibles |
| `POST /v1/stuff/score` | Probabilidades por clase (y Stuff+ si hay calibración) para un lanzamiento |
| `GET /v1/stuff/pitchers/{player_id}?league=&season=` | Stuff+ por tipo de lanzamiento y total ponderado |
| `GET /v1/luck/{player_id}` | Índice de suerte |
| `GET /v1/similar/{player_id}` | Jugadores parecidos |

El cuerpo de `POST /v1/stuff/score`:

```json
{
  "league": "mlb",
  "pitch_type": "curveball",
  "features": {"RelSpeed": 78.2, "SpinRate": 2450, "...": "las 16 variables"}
}
```

### agents (`:8003`)

| Método y ruta | Descripción |
| --- | --- |
| `GET /health` | Estado |
| `POST /v1/chat` | `{message, level, history}` → `{answer, sources, figures_checked, data_through}` |

## Flujo de una pregunta (chat)

1. `web` envía la pregunta y el nivel a `agents`.
2. El **enrutador** decide: concepto, estadística por año, leaderboard, modelo, mito o pregunta libre.
3. Si es concepto: el **profesor** recupera la ficha (RAG) y responde con cita.
4. Si necesita cifras: el **analista** llama a funciones fijas de `data` o `models`.
5. El **revisor** compara cada cifra del texto con lo que devolvieron las herramientas. Si no coincide, regenera (máximo 2 intentos) o entrega sin la cifra dudosa.
6. La respuesta incluye fuentes y "Datos hasta la temporada X".

## Errores y tiempos

- Cada llamada entre servicios tiene tiempo máximo (por defecto 10 s) y devuelve errores con la forma `{"error": {"code": "...", "message": "..."}}`.
- Un servicio caído no tumba a los demás: la interfaz muestra qué parte no está disponible.
- Los códigos HTTP siguen su significado: 404 jugador inexistente, 422 parámetros inválidos, 501 función aún no implementada, 503 datos no cargados.

## Observabilidad

- Logs JSON con `request_id`, servicio, ruta y duración.
- El `X-Request-ID` se propaga entre servicios para seguir una petición completa.

## Seguridad y configuración

- Variables de entorno para claves y URLs (ver `.env.example`).
- El servicio de agentes no puede ejecutar SQL arbitrario ni código del usuario.
- Los modelos y datos se montan en solo lectura en los contenedores que no los escriben.

## Despliegue

Primera versión: `docker compose` en local. Más adelante, cada servicio ya tiene su contenedor y se puede llevar a AWS, Azure o GCP. Los planes gratis suelen tener poca memoria: se desplegarían solo tablas pequeñas e índices ya calculados.

## Decisiones relacionadas

Ver [docs/adr/](adr/) y [08-decisiones-abiertas.md](08-decisiones-abiertas.md) (en especial D-07: si `web` llama directo a `data` y `models` o todo pasa por un gateway).
