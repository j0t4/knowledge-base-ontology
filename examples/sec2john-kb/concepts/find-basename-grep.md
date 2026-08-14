---
type: "concept"
title: "find + basename + grep"
description: "Extraer solo el nombre del fichero con basename y filtrar por primer carácter con grep -E '^[0-9]'."
tags: [find, basename, grep]
videos: [cmdchallenge-29]
created: "2026-08-08"
updated: "2026-08-08"
---

# find + basename + grep

Extraer solo el nombre del fichero con basename y filtrar por primer carácter con grep -E '^[0-9]'.

## Related

- [find -name '[0-9]*' -printf](./find-name-printf.md)
- [Globstar (**) y la opción -s](./globstar.md)

## Sources

- [CmdChallenge 29](../sources/cmdchallenge-29.md) - "[0:00:52] Utilizamos -exec y le decimos que solamente necesitamos el nombre del fichero, no el path: recordar que find nos devuelve paths, le hacemos un basename con llaves que dentro de exec representa todo el path que nos ha pasado find;..."
