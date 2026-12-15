# AGENTS.md: servicio data

- Único escritor de DuckDB (ETL). Los endpoints lo abren en solo lectura.
- No reimplementes fórmulas: usa `sabermetrics_core`.
- Todo leaderboard aplica la calificación mínima y devuelve la regla usada.
- Toda respuesta incluye `data_through` (cobertura).
- Los datos de `data/` no se suben a Git. Las pruebas usan datos pequeños inventados dentro de `tests/`.
- Antes de cambiar el esquema de las tablas, actualiza `docs/03-datos.md`.
