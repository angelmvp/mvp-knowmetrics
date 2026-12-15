# Datos locales

Esta carpeta **no se sube a Git** (ver `.gitignore`). Estructura:

```
data/
  raw/       # datos de lanzamientos tal cual llegaron (Parquet o CSV)
  clean/     # tablas normalizadas (Parquet)
  serving/   # DuckDB con tablas listas para consultar
```

Primer paso: colocar los datos propios en `data/raw/` y ejecutar el inventario descrito en `docs/03-datos.md` (CU-00).
