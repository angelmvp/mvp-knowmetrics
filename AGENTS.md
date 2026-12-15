# Guía para agentes

Este archivo es para cualquier agente de código (Claude Code, Codex, Cursor, etc.) que vaya a leer o modificar este repositorio. Si eres una persona, también te sirve.

## Qué es este proyecto

"Sabermetría para todos": una aplicación local, hecha por una sola persona, que explica sabermetría de béisbol a aficionados con gráficas y un asistente de IA. Incluye modelos tipo Stuff+ separados por liga (MLB, MiLB, LMB) y por tipo de lanzamiento. Presupuesto de $0 y sin fecha límite: se prioriza hacerlo bien sobre hacerlo rápido.

## Orden de lectura antes de tocar nada

1. `docs/00-contexto.md`: quién, para qué y bajo qué restricciones.
2. `docs/01-arquitectura.md`: servicios, contratos y reglas de dependencia.
3. `docs/09-handoff.md`: en qué estado está el proyecto y qué sigue.
4. `docs/08-decisiones-abiertas.md`: lo que **no** está decidido. No lo des por hecho.
5. El `AGENTS.md` de la carpeta donde vayas a trabajar (por ejemplo `services/models/AGENTS.md`).

## Reglas que no se negocian

1. **El LLM nunca calcula ni inventa cifras.** Toda cifra viene de una función de `sabermetrics_core` o de una consulta a los servicios. El LLM solo redacta y explica.
2. **No inventes datos ni supuestos.** Si algo falta (por ejemplo, el significado de las 6 clases del modelo), está en `docs/08-decisiones-abiertas.md`: pregunta o propón, no lo rellenes con una suposición silenciosa.
3. **Las fórmulas viven solo en `packages/sabermetrics_core/`.** Ningún servicio reimplementa una fórmula.
4. **Cada fórmula nueva lleva prueba** contra un valor conocido, escrito a mano en la prueba y con su fuente en un comentario.
5. **Entradas lanzadas (IP):** `6.1` significa 6⅓, no 6.1. Siempre se convierte con `sabermetrics_core.innings` antes de calcular ERA, WHIP o K/9.
6. **Leaderboards siempre con calificación mínima** (`sabermetrics_core.qualification`).
7. **DuckDB tiene un solo escritor:** el ETL del servicio `data`. Todo lo demás lo abre en solo lectura.
8. **Sin SQL libre desde el LLM.** El servicio de agentes solo llama a funciones fijas y a endpoints definidos.
9. **Un modelo Stuff+ pertenece a una liga y a un tipo de lanzamiento.** Nunca se mezclan ni se comparan sin avisar que las escalas son por liga.
10. **Secretos solo en variables de entorno.** Nunca en el código ni en Git. Se documentan en `.env.example`.
11. **Los datos y las claves no se suben a Git** (`data/` y `.env` están en `.gitignore`). Los modelos JSON sí van en `models/` (ver decisión D-10).
12. **Las respuestas de la app avisan de la cobertura:** "Datos hasta la temporada X". Si no hay datos, se dice; no se improvisa.

## Convenciones

- **Idioma:** documentación, textos de la interfaz, fichas y mensajes de commit en **español**. Identificadores de código (variables, funciones, clases, endpoints) en **inglés** y `snake_case`.
- **Python:** 3.12. Tipado con anotaciones. Formato y lint con `ruff` (`make lint`).
- **Commits:** [Conventional Commits](https://www.conventionalcommits.org/es/v1.0.0/), por ejemplo `feat(core): agregar conversión de IP` o `docs: actualizar decisiones abiertas`. Un commit por cambio coherente.
- **Ramas:** una rama corta por caso de uso (`cu-04-leaderboard-top10`).
- **Contratos:** si cambias un endpoint, actualiza `docs/01-arquitectura.md` y la prueba de contrato en el mismo cambio.
- **Dependencias:** se fijan en `requirements*.txt` del servicio. No agregues una librería pesada sin anotar el motivo en un ADR.

## Cómo trabajar un cambio

1. Identifica el caso de uso en `docs/04-casos-de-uso.md` (y su fila en `docs/casos_de_uso_sabermetria.xlsx`).
2. Lee sus **criterios de aceptación**: son lo que hay que cumplir.
3. Escribe primero la prueba que falla (los criterios se convierten en pruebas).
4. Implementa lo mínimo para que pase.
5. Corre `make test` y `make lint`.
6. Actualiza la documentación que el cambio afecte (arquitectura, casos de uso, handoff).
7. Si tomaste una decisión de diseño, agrega un ADR en `docs/adr/`.
8. Haz el commit y describe qué caso de uso avanzó.

## Definición de terminado

Un cambio está terminado cuando: funciona de punta a punta, tiene prueba, pasa `make test` y `make lint`, la documentación afectada está al día y no rompe ningún criterio anterior.

## Comandos

```bash
make setup     # entorno virtual y dependencias de desarrollo
make test      # pytest
make lint      # ruff check
make format    # ruff format
make up        # docker compose up --build (sin probar todavía)
make down      # docker compose down
```

## Lo que NO debes hacer

- Entrenar modelos dentro de un servicio. El entrenamiento ocurre fuera; los servicios solo cargan modelos ya entrenados.
- Cambiar los archivos de `models/` sin actualizar su hash y su nota en `models/README.md`.
- Mezclar lógica de negocio en `services/web/`. La interfaz solo presenta lo que devuelven los servicios.
- Subir datos crudos, claves o archivos grandes.
- Ampliar el alcance (playoffs, ligas menores adicionales, datos en vivo) sin una decisión escrita. Ver "Fuera de alcance" en `docs/00-contexto.md`.
- Dar por bueno un resultado sin haberlo comprobado con una prueba o una fuente.

## Cuando algo no está claro

Revisa `docs/08-decisiones-abiertas.md`. Si tu duda ya está ahí, no la resuelvas por tu cuenta: explica las opciones y deja que la persona decida. Si es nueva, agrégala a ese archivo con opciones y una propuesta.
