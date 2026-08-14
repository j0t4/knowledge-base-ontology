---
type: "concept"
title: "find + grep -v + xargs"
description: "Listar ficheros con find, negar el patrón con grep -vE y borrarlos pasando el listado a xargs rm."
tags: [find, grep, xargs, rm]
videos: [cmdchallenge-39]
created: "2026-08-08"
updated: "2026-08-08"
---

# find + grep -v + xargs

Listar ficheros con find, negar el patrón con grep -vE y borrarlos pasando el listado a xargs rm.

## Related

- [find con -not y -exec](./find-not-name.md)
- [Sustitución de comandos con rm](./sustitucion-rm.md)

## Sources

- [CmdChallenge 39](../sources/cmdchallenge-39.md) - "[0:00:39] Utilizamos find -type f y le concatenamos una tubería con grep: -v para lo contrario, una negación de las expresiones que vienen a continuación, y como tenemos dos discriminantes, .txt y .exe, aplico un -e por cada uno, sin olvidar el..."
