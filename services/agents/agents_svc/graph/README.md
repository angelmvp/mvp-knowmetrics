# Grafo de agentes (pendiente, etapa 6)

Nodos previstos (ver `docs/01-arquitectura.md`):

- **enrutador**: concepto, estadística por año, leaderboard, modelo, mito o pregunta libre.
- **profesor**: RAG sobre las fichas, adapta el nivel.
- **analista**: llama a funciones fijas de `data` y `models`.
- **consultor de datos**: traduce la pregunta a una función de la lista cerrada.
- **revisor**: compara cada cifra del texto con la salida de las herramientas.

Las herramientas viven en `agents_svc/tools/` y solo hacen llamadas HTTP validadas.
