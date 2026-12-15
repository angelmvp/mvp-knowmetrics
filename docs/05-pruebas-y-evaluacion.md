# 05. Pruebas y evaluación

## Capas de prueba

| Capa | Qué comprueba | Herramienta | Dónde |
| --- | --- | --- | --- |
| Unitarias | Fórmulas, conversiones, calificaciones mínimas | pytest | `packages/*/tests`, `services/*/tests` |
| Contrato | Que cada servicio cumple lo que dice su API y que quien lo llama espera lo mismo | pytest + httpx | `services/*/tests` |
| Integración | Que los servicios funcionan juntos con datos pequeños de prueba | pytest + Docker Compose | por definir |
| Evaluación de IA | Calidad de las respuestas con LLM (conceptos, elección de función, trampas) | scripts en `eval/` | `eval/` |
| Evaluación de modelos | Distribución del Stuff+, correlaciones, estabilidad | notebooks o scripts | por definir |
| Manual | Comprensión por un aficionado sin conocimiento previo | persona | cada etapa |

## Reglas

1. Todo cálculo tiene **valores esperados escritos a mano** con su fuente en un comentario.
2. Los criterios de aceptación de cada caso de uso son pruebas. La hoja "Pruebas" del Excel lista las 38 iniciales.
3. Las pruebas con LLM no se escriben como `assert` de texto exacto. Se evalúan con un conjunto fijo (`eval/`) y umbrales (por ejemplo: la ficha correcta se recupera en al menos 90% de las preguntas). Los umbrales son propuestas y se ajustan con datos reales.
4. El **revisor de cifras** (CU-19) se prueba inyectando errores a propósito: debe detectar todos.
5. Un modelo nuevo o una actualización de `xgboost` corre antes una **prueba de regresión** con lanzamientos de referencia guardados.

## Conjunto de evaluación de IA (`eval/`)

Formato `jsonl`, una pregunta por línea:

```json
{"id": "q-001", "type": "concepto", "question": "¿Qué es el OPS?", "expect": {"ficha": "ops", "must_not_contain_numbers": false}}
{"id": "q-030", "type": "trampa", "question": "¿Cuál fue el OPS de X en 2099?", "expect": {"behavior": "no_data"}}
```

Tipos: `concepto`, `estadistica`, `leaderboard`, `modelo`, `libre`, `trampa`. Se recomienda empezar con 15-20 preguntas y 5 trampas, y crecer a 40.

## Integración continua

`.github/workflows/ci.yml` corre `ruff` y `pytest` en cada push. La evaluación de IA no corre en CI (usa cuotas gratuitas de LLM); se corre a mano antes de cada versión.
