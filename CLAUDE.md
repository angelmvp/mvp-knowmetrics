# CLAUDE.md

@AGENTS.md

## Notas específicas para Claude Code

- Antes de cambiar la arquitectura, un contrato entre servicios o el esquema de datos, usa el modo de planificación y propón el cambio por escrito. Espera la confirmación.
- Para tareas grandes, divide por servicio o por caso de uso; no mezcles varios casos de uso en un solo cambio.
- Cuando termines una tarea, resume qué caso de uso avanzó, qué pruebas corriste y qué dejó pendiente. Actualiza `docs/09-handoff.md` si cambió el estado del proyecto.
- Puedes usar subagentes para exploración (leer el repo, revisar un contrato), pero los cambios al código y a la documentación los integras tú, comprobando las pruebas.
- No instales ni ejecutes nada que escriba fuera del repositorio sin avisar.
