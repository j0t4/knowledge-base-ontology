---
type: entity
subtype: benchmark
title: "MTEB"
description: "Banco de pruebas agregado para modelos de incrustación."
resource: https://ejemplo.org/benchmarks/mteb
tags: [evaluacion, recuperacion]
status: stable
generated: { by: reference_agent/opus-5, at: 2026-08-02T12:00:00Z }
verified: { by: human:jota, at: 2026-08-05T09:45:00Z }
---

# Qué es

Una colección de tareas de recuperación, clasificación y agrupamiento reunidas bajo
una sola tabla de resultados. Su utilidad no está en ninguna tarea concreta sino en
que obliga a reportar todas a la vez, lo que penaliza al modelo afinado para lucirse
en una sola.

# Evaluates

- [Recuperación aumentada por generación](../concepts/retrieval-augmented-generation.md) - se evalúa aquí la mitad recuperadora del sistema.
- [Búsqueda agéntica](../concepts/agentic-search.md)

# Related

- [Recall@10 sobre MTEB](../computations/recall-at-10.md) - la métrica que este bundle calcula de manera atestada.

# Sources

- [Lewis et al. (2020), RAG](../sources/lewis-2020-rag.md)
- [Ardilla Lab (2026), búsqueda agéntica](../sources/ardilla-2026-agentic.md)
