# ADR 0002: DuckDB y Parquet por capas, un solo escritor

- Estado: aceptada
- Fecha: 2026-12-15

## Contexto

Hay cientos de miles de lanzamientos por temporada y liga, y consultas analíticas.

## Decisión

Datos en tres capas (`raw`, `clean`, `serving`). Parquet para `raw` y `clean`; DuckDB para `serving`. Solo el ETL del servicio `data` escribe en DuckDB; los demás lo abren en solo lectura.

## Consecuencias

- DuckDB admite un solo escritor a la vez; esta regla evita bloqueos.
- Los servicios no se comunican "por base de datos compartida" sino por API, salvo lectura de índices precalculados.
