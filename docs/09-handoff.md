# 09. Handoff: cómo retomar el proyecto

Este documento sirve para continuar en una conversación nueva con Claude, o para que un agente (por ejemplo Claude Code) entienda el estado en un par de minutos.

## Estado actual

**Etapa 0 (cimientos), incompleta.**

Hecho:
- Idea, alcance y arquitectura de servicios definidos (ver docs 00 y 01).
- Lista de 23 casos de uso con criterios de aceptación y 38 pruebas iniciales (Excel).
- Esqueleto del repositorio con documentación, reglas para agentes y CI.
- Núcleo de cálculo `sabermetrics_core` con conversión de IP, tasas básicas y calificación mínima, con pruebas.
- Andamios de los servicios `data`, `models`, `agents` y `web` con `/health` y contrato de ejemplo.
- Registro de modelos XGBoost por liga y tipo, probado con `stuff_Curveball.json` (carga y devuelve 6 probabilidades).

No hecho (en orden):
1. Subir el repo a GitHub y verificar `make test`.
2. Probar `docker compose up --build` (los Dockerfile no se han ejecutado).
3. Compartir el notebook de entrenamiento y los demás modelos (resolver D-01, D-02, D-03, D-13).
4. Inventariar los datos de lanzamientos (D-04).
5. Probar la fuente de estadísticas oficiales con una temporada (D-05).

## Cosas que no se saben (no suponer)

- Significado de las 6 clases del modelo y cómo se obtiene el Stuff+.
- Liga del archivo `stuff_Curveball.json`.
- Cobertura y esquema de los datos de lanzamientos.
- Fuente de estadísticas tradicionales para LMB y MiLB.

Lista completa en [08-decisiones-abiertas.md](08-decisiones-abiertas.md).

## Decisiones tomadas

- Servicios separados con Docker Compose, todo en local (ADR 0001).
- DuckDB y Parquet por capas, con un solo escritor (ADR 0002).
- El LLM nunca calcula cifras (ADR 0003).
- Un modelo Stuff+ por liga y tipo de lanzamiento, con escala por liga (ADR 0004).
- Funciones fijas en lugar de SQL libre para el agente (ADR 0005).

## Primeros pasos sugeridos para la siguiente sesión

1. Ejecutar `make setup && make test` y confirmar que todo pasa.
2. Pedir a la persona el notebook de entrenamiento y la lista de modelos por liga y tipo; completar `models/README.md`.
3. Ejecutar el inventario de datos y escribir `docs/esquema.md`.
4. Con esa información, actualizar `docs/03-datos.md` y empezar CU-01.

## Prompt para empezar en un chat nuevo

```
Voy a continuar un proyecto llamado "Sabermetría para todos". Lee estos archivos
del repositorio en este orden: AGENTS.md, docs/00-contexto.md,
docs/01-arquitectura.md, docs/09-handoff.md y docs/08-decisiones-abiertas.md.
Cuando termines, resume en 10 líneas el estado del proyecto y propón el siguiente
paso concreto. No inventes datos: si algo no está en los documentos, pregúntame.
```

## Prompt para Claude Code

```
Lee AGENTS.md y docs/09-handoff.md. Ejecuta make setup y make test. Luego
propón un plan para el siguiente caso de uso pendiente, con las pruebas que
escribirías primero, y espera mi confirmación antes de cambiar código.
```
