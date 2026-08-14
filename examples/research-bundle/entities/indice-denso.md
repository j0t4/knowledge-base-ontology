---
type: entity
subtype: tool
title: "Índice vectorial denso"
description: "Estructura que almacena incrustaciones y responde consultas por vecino más cercano."
tags: [recuperacion, infraestructura]
status: stable
generated: { by: reference_agent/opus-5, at: 2026-08-02T12:20:00Z }
verified: { by: human:jota, at: 2026-08-05T09:50:00Z }
---

# Qué es

La pieza que hace operativa la mitad recuperadora: convierte los pasajes en vectores
y devuelve los k más cercanos a la consulta. Es intercambiable —de ahí que la
separación entre recuperar y generar haya envejecido tan bien.

# Realizes

- [Recuperación aumentada por generación](../concepts/retrieval-augmented-generation.md) - es lo que pone en práctica su paso de recuperación.

# Works with

- [Common Crawl](./common-crawl.md) - el volcado sobre el que se construye el índice de referencia.

# Sources

- [Lewis et al. (2020), RAG](../sources/lewis-2020-rag.md)
