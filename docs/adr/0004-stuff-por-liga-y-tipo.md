# ADR 0004: un modelo Stuff+ por liga y tipo de lanzamiento

- Estado: aceptada
- Fecha: 2026-12-15

## Contexto

Existen modelos entrenados por separado para LMB, MLB y MiLB, y por tipo de lanzamiento. Las distribuciones de las ligas son distintas.

## Decisión

El servicio `models` organiza los modelos en `models/<liga>/stuff_<Tipo>.json` y calibra la escala (100 / 10) por liga y por tipo. La interfaz avisa que el Stuff+ es relativo a su liga.

## Consecuencias

- No se comparan valores entre ligas sin aviso.
- Cada modelo nuevo exige su fila en `models/README.md` con hash y su entrada en la calibración.
- Pendiente: significado de las clases y fórmula final del Stuff+ (D-02).
