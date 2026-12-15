# AGENTS.md: sabermetrics_core

Librería pura de cálculo. **Sin red, sin disco, sin base de datos, sin LLM.**

- Toda función recibe números y devuelve números (o `None` si el denominador es cero). No lanza excepciones por división entre cero.
- Una prueba por fórmula, con el valor esperado escrito a mano y su fuente en un comentario.
- IP siempre se convierte con `innings.py` antes de cualquier tasa.
- No importes de `services/`. Los servicios importan de aquí, nunca al revés.
- Funciones pequeñas, con tipos y docstring corto en español.
