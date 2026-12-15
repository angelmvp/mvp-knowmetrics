# 00. Contexto

## Qué es

"Sabermetría para todos" es una aplicación educativa. Su lema: **entender por qué las estadísticas tradicionales a veces engañan y qué las reemplaza, con gráficas y explicaciones en lenguaje cotidiano**. Un aficionado que nunca ha oído "sabermetría" debe poder entender una pantalla en menos de dos minutos.

## Para quién y por qué

- Lo construye **una sola persona** (hispanohablante, en México) para aprender y para su portafolio.
- Ya no hay una vacante ni una entrevista que fije fechas: **hay todo el tiempo necesario**. Se prefiere una arquitectura limpia y bien probada sobre un resultado rápido.
- Presupuesto: **$0**. LLM gratuito (Groq o Gemini con sus planes gratis) u Ollama en local. Una suscripción de Claude Pro es una posibilidad para usar Claude Code, no un requisito.
- Se trabaja **todo en local** primero (Docker Compose). La nube es una segunda etapa opcional.

## Cómo llegó aquí

El proyecto nació como idea para practicar IA aplicada (RAG, agentes, integración de APIs, automatización). Pasó por MLB y LMB como dominio y terminó en **sabermetría educativa**, con estadísticas tradicionales por año, leaderboards y modelos Stuff+ propios. Con más tiempo disponible se eligió una arquitectura de **servicios separados**.

## Lo que ya existe

- **Datos de lanzamientos** (Statcast y datos de seguimiento de otras ligas) ya descargados por la persona. Su cobertura exacta está por inventariar (ver decisión D-04).
- **Modelos Stuff+ ya entrenados**, guardados como JSON de XGBoost: uno por **tipo de lanzamiento** y por **liga** (LMB, MLB y MiLB). Hasta ahora se recibió un solo archivo: `stuff_Curveball.json`. Ver [02-stuff-plus-por-liga.md](02-stuff-plus-por-liga.md).
- Un **notebook de entrenamiento** de Stuff+ (aún no compartido en este repositorio).

## Lo que falta

- **Estadísticas tradicionales por jugador y temporada** (AVG, OBP, SLG, OPS, ERA, WHIP, etc.). Se resolverá derivándolas de los datos de lanzamientos y, para lo que estos no traen (IP, ER, W, L, SV, RBI...), con una fuente oficial. Ver [03-datos.md](03-datos.md).
- Todo el software: servicios, interfaz, RAG, agentes.

## Alcance de la primera versión

Dentro:

- Estadísticas por año de bateadores y pitchers.
- Leaderboards (mejores y más bajos) con calificación mínima.
- Fichas educativas de conceptos y un profesor con IA que adapta el nivel.
- Stuff+ por liga y tipo de lanzamiento (y, si los datos lo permiten, Location+, Pitching+ y Contacto+).
- Índice de suerte, jugadores parecidos, "Mito o dato", comparador con gráficas.
- Pregunta libre sobre los datos mediante funciones fijas, con un revisor de cifras.

## Fuera de alcance (por ahora)

- Datos en vivo o de la temporada en curso.
- Playoffs.
- Ligas distintas de MLB, MiLB y LMB.
- Entrenar modelos desde la aplicación.
- Despliegue en nube (se documenta cómo sería, pero no se hace en la primera versión).
- Usuarios, cuentas, pagos.

Cualquier ampliación necesita una decisión escrita (ADR o entrada en [08-decisiones-abiertas.md](08-decisiones-abiertas.md)).

## Usuario objetivo

El aficionado que nunca ha oído "sabermetría". Tres niveles de explicación en la interfaz: *Nunca he visto béisbol*, *Aficionado* y *Quiero números*. Las cifras son idénticas en los tres; cambia el vocabulario y la profundidad.

## Idioma

- Documentación, interfaz, fichas y commits: **español**.
- Código: identificadores en **inglés**.
- Los términos propios del béisbol se usan como los usa el aficionado hispanohablante (average, OPS, ponches, bases por bolas). Ver [07-glosario.md](07-glosario.md).
