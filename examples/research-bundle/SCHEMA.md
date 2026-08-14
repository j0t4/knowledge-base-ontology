---
type: overview
title: "SCHEMA — el contrato de este bundle"
description: "Cómo está estructurado el bundle y qué reglas obedece cada página."
tags: [meta, contrato]
generated: { by: human:jota, at: 2026-08-01T09:00:00Z }
created: 2026-08-01
updated: 2026-08-14
---

# El contrato

Este fichero es la capa de contrato: lo que un agente lee antes de escribir nada.
Es el equivalente al `CLAUDE.md` / `AGENTS.md` del patrón de wiki mantenida por LLM.

# Reglas

1. Toda página no reservada lleva frontmatter con un `type` no vacío.
2. `index.md` y `log.md` son nombres reservados y no son páginas de concepto.
3. La identidad de una página es su ruta sin `.md`. Los ficheros no se renombran
   a la ligera: renombrar es romper todos los IRIs que dependen de ellos.
4. Los enlaces son markdown relativo ordinario. El TIPO de la relación lo aporta
   el encabezado bajo el que vive el enlace.
5. Si A enlaza a B bajo un encabezado tipado, B enlaza de vuelta a A.
6. Toda página de concepto o entidad termina en `## Sources`.
7. Las contradicciones se marcan con `> **Contradicción:**` y se citan las dos
   fuentes enfrentadas. No se resuelven en silencio.
8. La capa `raw/` es inmutable. Se lee, nunca se edita.

# Encabezados tipados en uso

| Encabezado         | Relación                  |
|--------------------|---------------------------|
| `## Prerequisites` | requiere como prerrequisito |
| `## Builds on`     | se construye sobre        |
| `## Contrasts with`| contrasta con             |
| `## Implemented by`| implementado por          |
| `## Evaluated on`  | evaluado en (perfil de investigación) |
| `## Trained on`    | entrenado con (perfil de investigación) |
| `## Outperforms`   | supera a (perfil de investigación) |
| `## Related`       | relacionado               |
| `## Sources`       | cita la fuente            |
