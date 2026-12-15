# ADR 0005: funciones fijas en lugar de SQL libre

- Estado: aceptada
- Fecha: 2026-12-15

## Decisión

El agente de pregunta libre traduce la pregunta a una llamada de una lista cerrada de funciones con parámetros validados. No genera ni ejecuta SQL arbitrario.

## Consecuencias

- Más seguro y más fácil de evaluar.
- Una pregunta que no encaje en ninguna función recibe una respuesta honesta de "no puedo responder eso todavía"; se amplía la lista de funciones cuando haga falta.
