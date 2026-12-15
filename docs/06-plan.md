# 06. Plan por etapas

Sin fechas. Cada etapa termina cuando cumple su **criterio de salida**; la persona decide cuándo pasar a la siguiente. El plan por días del Excel ya no aplica.

## Etapa 0. Cimientos

- Subir este repositorio a GitHub y confirmar que `make setup` y `make test` funcionan.
- Probar `docker compose up --build` y corregir lo que falle.
- Compartir el notebook de entrenamiento y el resto de modelos JSON; resolver D-01, D-02, D-03 y D-13.
- Inventariar los datos de lanzamientos (CU-00, primera parte) y escribir `docs/esquema.md`.
- Probar la fuente de estadísticas oficiales con **una temporada** (D-05).
- Escribir la página de definiciones finales (ligas, mínimos, escala de Stuff+) y las primeras 15 preguntas de evaluación.

Salida: repo en GitHub, inventario hecho, decisiones abiertas críticas resueltas.

## Etapa 1. Núcleo de cálculo

- Completar `sabermetrics_core`: ISO, BABIP, K%, BB%, FIP, índices ajustados por liga (OPS+ y ERA+ simplificados).
- Pruebas con valores de referencia de fuentes oficiales.

Salida: `make test` verde con cobertura de todas las fórmulas del glosario.

## Etapa 2. Datos y estadísticas (CU-00 a CU-06)

- ETL y tablas `batting_season` y `pitching_season` validadas con 5 jugadores.
- Servicio `data` con los endpoints de la sección de contratos.
- Pestañas de estadísticas por año y leaderboards en `web`.

Salida: elegir un jugador, ver su tabla por años, y el top 10 de una temporada con calificación mínima, con cifras validadas.

## Etapa 3. Modelos Stuff+ por liga (CU-10 a CU-13, y CU-11 y CU-12 si aplican)

- Servicio `models` con registro de modelos por liga y tipo.
- Calibración por liga y tipo; índices precalculados.
- Pestaña "Modelos" con aviso de escala relativa a la liga.
- Empezar por **una liga y un tipo de lanzamiento** de punta a punta, y luego ampliar.

Salida: Stuff+ de un pitcher por tipo, con distribución validada (media y desviación por liga y tipo).

## Etapa 4. Análisis derivado (CU-09, CU-14, CU-15, CU-16)

- Comparador con gráficas, índice de suerte, gemelos y "Mito o dato".

Salida: cada mito publicado tiene su verificación guardada.

## Etapa 5. Conocimiento (CU-07, CU-08, CU-20)

- Fichas de conceptos, RAG con citas, profesor con tres niveles, mini quiz.

Salida: la ficha correcta se recupera en el porcentaje acordado del conjunto de evaluación.

## Etapa 6. Agentes y calidad (CU-17, CU-19, CU-21)

- Orquestador, consultor de datos con funciones fijas y revisor de cifras.
- Evaluación con preguntas trampa.

Salida: el revisor detecta todas las cifras alteradas; ninguna trampa recibe cifras inventadas.

## Etapa 7. Producto (CU-18, CU-22)

- Informe de temporada, interfaz pulida, Docker Compose probado en una máquina limpia, README final con diagrama y capturas.

Salida: alguien clona el repo y lo levanta siguiendo solo el README.

## Después (opcional)

Despliegue en nube, datos en vivo, otras ligas, más modelos.
