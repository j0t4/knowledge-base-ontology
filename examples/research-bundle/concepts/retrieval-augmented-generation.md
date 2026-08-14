---
type: method
title: "Recuperación aumentada por generación"
description: "Recuperar pasajes de un índice externo y condicionar la generación con ellos."
tags: [recuperacion, generacion, nucleo]
status: stable
generated: { by: reference_agent/opus-5, at: 2026-08-02T11:15:00Z }
verified:
  - { by: human:jota, at: 2026-08-05T09:30:00Z }
  - { by: process:nightly-citation-check, at: 2026-08-13T02:00:00Z }
stale_after: 2027-02-01
reading_time: "8 min"
sources:
  - id: lewis-rag
    resource: ../sources/lewis-2020-rag.md
    title: "Lewis et al. (2020), RAG"
  - id: encuesta-rag
    resource: https://ejemplo.org/encuestas/rag-2025
    title: "Encuesta de sistemas de recuperación aumentada"
    author: team:ir-survey
    usage_count: 4200
    last_modified: 2026-03-11
usage_window: { from: 2026-07-01, to: 2026-07-31 }
---

# Definición

Un sistema de recuperación aumentada resuelve una pregunta en dos tiempos: primero
recupera pasajes de un índice externo, después genera la respuesta condicionada a
esos pasajes. El conocimiento vive en el índice, no en los pesos, así que se puede
actualizar sin reentrenar nada.[^lewis-rag]

La formulación separa dos componentes que se pueden mejorar por separado: el
recuperador, que decide qué se mira, y el generador, que decide qué se dice. Esa
separación es la razón de que la técnica sobreviviera a varias generaciones de
modelos.[^encuesta-rag]

> [§3.1] "Recuperamos los documentos latentes con un recuperador denso y los
> marginalizamos sobre la salida del generador."

# Prerequisites

- [Compactación de contexto](./context-compaction.md) - qué cabe realmente en la ventana determina cuántos pasajes tiene sentido recuperar.

# Contrasts with

- [Búsqueda agéntica](./agentic-search.md) - una pasada de recuperación frente a un bucle de consultas que el propio agente dirige.

# Implemented by

- [Índice vectorial denso](../entities/indice-denso.md) - la pieza intercambiable que ejecuta el paso de recuperación.

# Evaluated on

- [MTEB](../entities/mteb.md) - el banco de pruebas con el que se compara la mitad recuperadora del sistema.

# Trained on

- [Common Crawl](../entities/common-crawl.md) - los índices de referencia se construyen sobre volcados de la web abierta.

# Related

- [Recall@10 sobre MTEB](../computations/recall-at-10.md) - la manera sancionada de calcular la métrica que estas páginas citan.
- [Reordenación por modelo cruzado](./cross-encoder-reranking.md) - todavía sin escribir; el enlace se deja como intención declarada.

# Sources

- [Lewis et al. (2020), RAG](../sources/lewis-2020-rag.md)
- [Ardilla Lab (2026), búsqueda agéntica](../sources/ardilla-2026-agentic.md)

[^lewis-rag]: Lewis et al. (2020), RAG
[^encuesta-rag]: Encuesta de sistemas de recuperación aumentada
