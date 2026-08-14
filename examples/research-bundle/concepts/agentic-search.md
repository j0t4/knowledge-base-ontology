---
type: method
title: "Búsqueda agéntica"
description: "Dejar que el agente emita sus propias consultas iterativamente en lugar de recuperar una vez."
tags: [recuperacion, agentes]
status: stable
generated: { by: reference_agent/opus-5, at: 2026-08-02T11:20:00Z }
verified: { by: process:nightly-citation-check, at: 2026-08-13T02:00:00Z }
stale_after: 2026-12-31
papers:
  - ../sources/ardilla-2026-agentic.md
sources:
  - id: ardilla
    resource: ../sources/ardilla-2026-agentic.md
    title: "Ardilla Lab (2026), búsqueda agéntica"
  - id: trazas
    resource: todas las trazas de agente del banco interno de evaluación
    author: process:eval-harness
    usage_count: 118000
usage_window: { from: 2026-06-01, to: 2026-06-30 }
---

# Definición

En vez de recuperar una vez y generar, el agente busca, lee, decide qué le falta y
vuelve a buscar. La recuperación deja de ser un paso previo y pasa a ser una
herramienta que el agente invoca cuantas veces necesite.[^ardilla]

El coste es real: varias vueltas significan varias llamadas al modelo. La apuesta
es que en preguntas de varios saltos ese coste sale más barato que la respuesta
equivocada que produce una única recuperación mal enfocada.[^trazas]

> [§4] "El agente emitió una media de 3,7 consultas por pregunta; la primera casi
> nunca fue la que trajo el pasaje decisivo."

> **Contradicción:** [Ardilla Lab (2026)](../sources/ardilla-2026-agentic.md) sostiene
> que la recuperación en una pasada es insuficiente en tareas de varios saltos,
> mientras que [Lewis et al. (2020)](../sources/lewis-2020-rag.md) reporta resultados
> sólidos precisamente con una sola pasada. Los bancos de pruebas no son los mismos
> y ninguno de los dos replica al otro; se deja sin resolver a propósito.

# Builds on

- [Recuperación aumentada por generación](./retrieval-augmented-generation.md) - conserva el recuperador y el generador, y cambia el número de vueltas.

# Contrasts with

- [Recuperación aumentada por generación](./retrieval-augmented-generation.md) - una pasada frente a un bucle.

# Outperforms

- [Recuperación aumentada por generación](./retrieval-augmented-generation.md) - según el paper de Ardilla, en preguntas de varios saltos.

# Evaluated on

- [MTEB](../entities/mteb.md)

# Related

- [Compactación de contexto](./context-compaction.md) - varias vueltas de lectura llenan la ventana antes que una sola.
- [Rosa Nogales](../entities/rosa-nogales.md) - autora del trabajo que propone el método.
- [Laboratorio Ardilla](../entities/ardilla-lab.md) - el grupo donde se desarrolló.

# Sources

- [Ardilla Lab (2026), búsqueda agéntica](../sources/ardilla-2026-agentic.md)

[^ardilla]: Ardilla Lab (2026), búsqueda agéntica
[^trazas]: Trazas del banco interno de evaluación
