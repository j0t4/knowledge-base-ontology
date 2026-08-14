---
type: paper
title: "Lewis et al. (2020), RAG"
description: "El paper que fija la formulación canónica de la recuperación aumentada."
resource: https://ejemplo.org/papers/lewis-2020-rag
url: https://ejemplo.org/papers/lewis-2020-rag
doi: "10.0000/ejemplo.2020.rag"
venue: "NeurIPS (ficticio)"
citations: 18400
published: 2020-05-22
pages: "19 pp."
raw: ../raw/lewis-2020-rag.md
tags: [recuperacion, fundacional]
status: stable
generated: { by: reference_agent/opus-5, at: 2026-08-02T10:00:00Z }
verified: { by: human:jota, at: 2026-08-05T09:00:00Z }
---

# Resumen

Plantea la recuperación aumentada como un modelo generativo condicionado a
documentos latentes recuperados por un recuperador denso, entrenables juntos. Su
aportación duradera no es la arquitectura concreta sino la separación limpia entre
recuperar y generar, que sobrevivió a todo lo que vino después.

# Concepts covered

- [Recuperación aumentada por generación](../concepts/retrieval-augmented-generation.md)

# Entities

- [MTEB](../entities/mteb.md)
- [Common Crawl](../entities/common-crawl.md)

# Key moments

> [§3.1] "Recuperamos los documentos latentes con un recuperador denso y los
> marginalizamos sobre la salida del generador."

> [§5.2] "El conocimiento paramétrico y el no paramétrico se pueden actualizar de
> forma independiente."

# Transcript

Texto verbatim en [raw/lewis-2020-rag.md](../raw/lewis-2020-rag.md).
