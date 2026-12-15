# ADR 0001: servicios separados con Docker Compose

- Estado: aceptada
- Fecha: 2026-12-15

## Contexto

El proyecto no tiene fecha límite y la persona ya domina APIs y cloud. Se busca una arquitectura que obligue a pensar contratos y que se pueda llevar a la nube después.

## Decisión

Cuatro piezas: `data`, `models`, `agents` y `web`, comunicadas por HTTP y levantadas con Docker Compose en local. Las fórmulas viven en una librería compartida, `sabermetrics_core`.

## Alternativas consideradas

- Monolito modular con un solo agente: más rápido, pero menos práctica de contratos y despliegue.
- Backend único con interfaz separada: punto medio; descartado porque se dispone de tiempo.
- Arquitectura orientada a eventos: sin datos en vivo no aporta valor.

## Consecuencias

- Más trabajo de armado y más puntos de fallo; se mitiga construyendo de adentro hacia afuera (primero la librería, luego cada servicio).
- Cada servicio se prueba solo, con pruebas de contrato.
- Los planes gratis de la nube pueden no aguantar los cuatro; se desplegarían tablas pequeñas e índices precalculados.
