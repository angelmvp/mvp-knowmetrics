# 07. Glosario

Definiciones cortas y generales para las fichas educativas y para que los agentes usen los términos igual. Las fichas completas del RAG se escribirán en la etapa 5.

| Término | Significado breve |
| --- | --- |
| **AVG (average)** | Hits entre turnos oficiales al bat. |
| **OBP** | Porcentaje de embasarse: (H + BB + HBP) / (AB + BB + HBP + SF). |
| **SLG** | Poder al bat: bases totales entre turnos oficiales. |
| **OPS** | OBP + SLG. Resume embasarse y pegar con poder. |
| **ISO** | Poder aislado: SLG − AVG. |
| **BABIP** | Promedio de hits en bolas puestas en juego (sin jonrones ni ponches). |
| **K% y BB%** | Porcentaje de apariciones al plato que terminan en ponche o en base por bolas. |
| **ERA** | Carreras limpias permitidas por cada 9 entradas. |
| **WHIP** | (BB + H) / IP: corredores permitidos por entrada. |
| **K/9 y BB/9** | Ponches y bases por bolas por cada 9 entradas. |
| **FIP** | Medida de pitcheo que usa solo lo que controla el pitcher (jonrones, bases por bolas, ponches) más una constante de liga. |
| **IP** | Entradas lanzadas. En la notación del béisbol, 6.1 es 6⅓ y 6.2 es 6⅔. |
| **wOBA / xwOBA** | Medida de valor ofensivo que pondera cada resultado por su aporte; la "x" es la versión esperada según la calidad del contacto. |
| **WAR** | Victorias sobre un jugador de reemplazo. Se explica como concepto; no se calcula en el proyecto. |
| **Stuff+** | Índice de qué tan difícil de pegar es un lanzamiento por sus características físicas. 100 es el promedio de la liga y 10 puntos suelen equivaler a una desviación estándar. **Aquí es una versión propia, por liga y por tipo de lanzamiento.** |
| **Location+** | Índice de la calidad de la ubicación del lanzamiento. |
| **Pitching+** | Índice que combina Stuff+ y Location+. |
| **Contacto+** | Índice propio de calidad del contacto de un bateador (idea del proyecto, no un estándar). |
| **Calificación mínima** | Cantidad mínima de apariciones al plato (3.1 por juego de equipo) o entradas (1 por juego) para entrar en un leaderboard. |
| **Statcast / TrackMan** | Sistemas de seguimiento que miden cada lanzamiento. Aquí "Statcast" se refiere a los datos de MLB; las otras ligas usan sus propios datos de seguimiento. |
| **Liga** | `mlb`, `milb` o `lmb`. Cada una tiene sus propios modelos y su propia escala. |
