---
type: "concept"
title: "mv + cut para quitar la extensión"
description: "Con find -exec sh -c se calcula el destino sin extensión con $(echo {} | cut -d. -f1)."
tags: [mv, cut, exec, sustitucion]
videos: [cmdchallenge-26]
created: "2026-08-08"
updated: "2026-08-08"
---

# mv + cut para quitar la extensión

Con find -exec sh -c se calcula el destino sin extensión con $(echo {} | cut -d. -f1).

## Related

- [El comando rename](./rename.md)

## Sources

- [CmdChallenge 26](../sources/cmdchallenge-26.md) - "[0:01:38] El fichero origen, como estamos dentro de un find, se representa con abre y cierra la llave; y nuestro fichero sin la extensión: abrimos una expansión de la shell, le decimos que haga un echo de ese nombre de fichero pero procesado de..."
