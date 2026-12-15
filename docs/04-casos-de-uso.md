# 04. Casos de uso

La fuente completa (flujo, alternos, criterios de aceptación, datos requeridos) está en [casos_de_uso_sabermetria.xlsx](casos_de_uso_sabermetria.xlsx), con hojas de pruebas, plan y resumen. Esta página es el índice. Los "días estimados" del Excel eran una guía con presión de tiempo y **se ignoran**: manda el orden de [06-plan.md](06-plan.md).

## Cómo se usan

Cada caso de uso se construye **de punta a punta** (datos → cálculo → servicio → pantalla → prueba) y los **criterios de aceptación** se convierten en pruebas automáticas. No se avanza al siguiente hasta que el anterior cumple sus criterios.

## Índice

| ID | Módulo | Caso de uso | Prioridad | Servicios que toca |
| --- | --- | --- | --- | --- |
| CU-00 | Datos | Inventariar y cargar los datos de lanzamientos en DuckDB | Alta | data |
| CU-01 | Datos | Construir tablas de temporada de bateo y pitcheo | Alta | data, core |
| CU-02 | Estadísticas | Ver estadísticas por año de un bateador | Alta | data, web |
| CU-03 | Estadísticas | Ver estadísticas por año de un pitcher | Alta | data, web |
| CU-04 | Leaderboards | Ver el top 10 de una estadística | Alta | data, web |
| CU-05 | Leaderboards | Ver los 10 más bajos de una estadística | Media | data, web |
| CU-06 | Leaderboards | Comparar el ranking entre dos métricas | Media | data, web |
| CU-07 | Aprende | Consultar un concepto con explicación y cita | Alta | agents, web |
| CU-08 | Aprende | Cambiar el nivel de explicación | Alta | agents, web |
| CU-09 | Compara | Comparar dos jugadores con una gráfica | Media | data, web |
| CU-10 | Modelos | Ver el Stuff+ de un pitcher por tipo de lanzamiento | Alta | models, web |
| CU-11 | Modelos | Ver Location+ y Pitching+ | Media | models, web |
| CU-12 | Modelos | Ver el Contacto+ de un bateador | Media | models, web |
| CU-13 | Modelos | Entender por qué un pitcher tiene buen Stuff+ | Media | models, agents |
| CU-14 | Suerte | Ver el índice de suerte de un jugador | Media | models, web |
| CU-15 | Gemelos | Encontrar jugadores parecidos | Media | models, web |
| CU-16 | Mito o dato | Desmontar un mito con una gráfica | Media | data, agents, web |
| CU-17 | Pregunta libre | Hacer una pregunta libre sobre los datos | Media | agents |
| CU-18 | Informe | Generar el informe de temporada de un jugador | Baja | agents, web |
| CU-19 | Calidad | Revisar las cifras de cada respuesta | Alta | agents |
| CU-20 | Aprende | Hacer un mini quiz | Baja | agents, web |
| CU-21 | Calidad | Preguntar por datos que no existen | Media | agents |
| CU-22 | Despliegue | Ejecutar la app con Docker | Media | todos |

## Cambios respecto al Excel original

- Los casos de Stuff+ (CU-10 a CU-13) ahora deben considerar **liga y tipo de lanzamiento**: el criterio "media cercana a 100 y desviación cercana a 10" se evalúa **por liga y por tipo**.
- Los casos de estadísticas (CU-02 a CU-06) deben decir **qué ligas** tienen datos; para LMB y MiLB puede haber menos columnas (ver D-06).
- Antes de implementar CU-11 y CU-12 hay que confirmar con el notebook de entrenamiento qué modelos existen (D-02).

## Plantilla para casos nuevos

```
CU-XX: <nombre>
Actor: ...            Prioridad: Alta/Media/Baja
Precondiciones: ...
Flujo principal: 1. ... 2. ...
Flujos alternos y errores: ...
Criterios de aceptación: (cada uno se vuelve una prueba)
Fuera de alcance: ...
Datos requeridos: ...
```
