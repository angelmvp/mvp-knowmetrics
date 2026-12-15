# ADR 0003: el LLM nunca calcula cifras

- Estado: aceptada
- Fecha: 2026-12-15

## Decisión

Todas las cifras, gráficas y rankings salen de código (`sabermetrics_core` y los servicios). El LLM redacta y explica. Un revisor compara cada cifra del texto con la salida de las herramientas.

## Consecuencias

- La parte numérica es verificable y se prueba con `pytest`.
- Se necesita un revisor y un conjunto de evaluación con errores inyectados y preguntas trampa.
