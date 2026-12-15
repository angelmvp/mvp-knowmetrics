# 08. Decisiones abiertas

Lo que **no** está decidido o no se sabe. Los agentes no deben resolver estos puntos por su cuenta: presentan opciones y la persona decide. Al resolver uno, se mueve a un ADR en `docs/adr/` y se marca aquí como resuelto.

| ID | Pregunta | Opciones / propuesta | Impacto |
| --- | --- | --- | --- |
| D-01 | ¿A qué liga pertenece `stuff_Curveball.json` y qué ligas y tipos de lanzamiento existen en total? | La persona lo indica y mueve el archivo a `models/<liga>/`. | Estructura de `models/` y del servicio |
| D-02 | ¿Qué significan las 6 clases del modelo y cómo se obtiene el Stuff+ final? | Revisar el notebook de entrenamiento. Propuesta: valor esperado por clase + normalización por liga y tipo (ver doc 02). | Servicio `models`, CU-10 a CU-13 |
| D-03 | ¿Qué significa el sufijo `_m` y cómo se construye `density_index`? | Documentarlo desde el notebook. | Preparar las entradas del modelo |
| D-04 | ¿Qué cubren los datos de lanzamientos (años, ligas, columnas, huecos) y cómo se cruzan los ids de jugador? | Ejecutar el inventario (CU-00). | Esquema de datos |
| D-05 | ¿De dónde salen las estadísticas oficiales de MLB (IP, ER, W, L, SV, RBI, R, SB)? | Probar la MLB Stats API con una temporada; alternativa: base Lahman; plan B: derivar lo posible y marcar el resto "no disponible". | Etapa 2 |
| D-06 | ¿Qué estadísticas tradicionales habrá para LMB y MiLB? | Solo las derivables de los lanzamientos; o una fuente propia que la persona cargue. | Alcance de CU-02 a CU-06 por liga |
| D-07 | ¿`web` llama directo a `data` y `models`, o todo pasa por un gateway? | Propuesta: directo para vistas de solo lectura y por `agents` para chat. | Contratos y despliegue |
| D-08 | ¿Qué proveedor de LLM será el principal? | Groq o Gemini (planes gratis, límites cambian), Ollama como local. Revisar límites actuales. | Servicio `agents` |
| D-09 | ¿Qué licencia tendrá el código y se publicarán datos? | MIT para el código; datos solo si la licencia de origen lo permite. | Publicación |
| D-10 | ¿Modelos JSON en Git normal o Git LFS? | Un modelo pesa ~2 MB; con muchos tipos y ligas puede crecer. Propuesta: Git normal al inicio, LFS si pasa de ~100 MB. | Repositorio |
| D-11 | ¿Cómo se nombran en español las métricas en la interfaz? | Mantener siglas (OPS, ERA) con explicación en español. | Fichas y UI |
| D-12 | ¿Qué almacén de vectores se usa para el RAG? | Chroma, FAISS local o pgvector. Propuesta: Chroma por simplicidad. | Servicio `agents` |
| D-13 | ¿Las tres ligas usan el mismo esquema de 16 variables y las mismas clases? | Confirmar con el notebook. | Servicio `models` |
| D-14 | Mínimo de lanzamientos para mostrar un pitcher en cada liga y tipo. | Definir tras ver la distribución. | CU-10 |
| D-15 | Tratamiento de jugadores que cambian de equipo a mitad de temporada. | Fila total más desglose por equipo. | CU-02, CU-03 |
