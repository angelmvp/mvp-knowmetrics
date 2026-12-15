# AGENTS.md: servicio agents

- El proveedor de LLM va detrás de la interfaz `LLMClient`. No llames a un proveedor directamente desde los nodos del grafo.
- Los agentes **no calculan**: llaman a herramientas (funciones fijas) que consultan `data` y `models`.
- El **revisor de cifras** es obligatorio antes de devolver una respuesta con números.
- Sin SQL libre. Sin ejecución de código.
- Toda respuesta incluye fuentes y `data_through`.
- Las pruebas usan `FakeLLM` (determinista). La evaluación con LLM real se corre a mano desde `eval/`.
- Las claves se leen de variables de entorno.
