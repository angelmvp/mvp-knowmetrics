# Sabermetría para todos

Aplicación educativa que explica la sabermetría a quien nunca la ha escuchado: estadísticas por año, leaderboards, índices tipo Stuff+ por liga (MLB, MiLB y LMB), gráficas y un asistente con IA que explica sin inventar cifras.

> Estado: **etapa 0 (cimientos)**. El repositorio tiene el esqueleto, la documentación y el núcleo de cálculo con pruebas. Los servicios son andamios con `/health`. Ver [docs/09-handoff.md](docs/09-handoff.md).

## Idea en una línea

El código calcula, las gráficas las dibuja el código, y el LLM solo explica. Ninguna cifra sale del modelo de lenguaje.

## Arquitectura (resumen)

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
```

Detalle en [docs/01-arquitectura.md](docs/01-arquitectura.md).

## Estructura

| Ruta | Qué hay |
| --- | --- |
| `packages/sabermetrics_core/` | Librería de cálculo pura (sin red ni disco). Aquí viven las fórmulas. |
| `services/data/` | Servicio de datos: ETL, DuckDB, estadísticas y leaderboards. |
| `services/models/` | Servicio de modelos: carga los JSON de XGBoost por liga y tipo de lanzamiento. |
| `services/agents/` | Servicio de agentes: LLM intercambiable, RAG, orquestación. |
| `services/web/` | Interfaz Streamlit. |
| `models/` | Modelos Stuff+ en JSON, organizados por liga. |
| `data/` | Datos locales (no se suben a Git). |
| `eval/` | Conjunto de preguntas de evaluación de la parte con IA. |
| `docs/` | Documentación, casos de uso, decisiones. |
| `tools/` | Scripts de apoyo (por ejemplo, inspeccionar un modelo). |

## Cómo empezar

```bash
make setup      # crea .venv e instala dependencias de desarrollo
make test       # corre las pruebas
make up         # levanta los servicios con Docker Compose (ver nota)
```

Nota: el `docker-compose.yml` y los Dockerfile están escritos pero **no se han probado todavía**. Probarlos es parte de la etapa 0.

## Documentación

Para trabajar con un agente (Claude Code, Codex, Cursor u otro), el punto de entrada es [AGENTS.md](AGENTS.md). Para retomar el proyecto en una conversación nueva, ver [docs/09-handoff.md](docs/09-handoff.md).

1. [Contexto](docs/00-contexto.md)
2. [Arquitectura](docs/01-arquitectura.md)
3. [Stuff+ por liga](docs/02-stuff-plus-por-liga.md)
4. [Datos](docs/03-datos.md)
5. [Casos de uso](docs/04-casos-de-uso.md)
6. [Pruebas y evaluación](docs/05-pruebas-y-evaluacion.md)
7. [Plan por etapas](docs/06-plan.md)
8. [Glosario](docs/07-glosario.md)
9. [Decisiones abiertas](docs/08-decisiones-abiertas.md)
10. [Handoff](docs/09-handoff.md)
11. [Decisiones de arquitectura (ADR)](docs/adr/)

## Licencia

Pendiente de decidir (ver decisión D-09 en docs/08-decisiones-abiertas.md). Hasta entonces, todos los derechos reservados.
