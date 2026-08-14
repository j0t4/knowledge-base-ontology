---
type: "concept"
title: "Buscar tabuladores con grep -P"
description: "grep -P '\\t' fichero encuentra las líneas con tabulador usando un patrón compatible con Perl."
tags: [grep, tabulador, regex]
videos: [cmdchallenge-38]
created: "2026-08-08"
updated: "2026-08-08"
---

# Buscar tabuladores con grep -P

grep -P '\t' fichero encuentra las líneas con tabulador usando un patrón compatible con Perl.

## Related

- [Tabuladores con awk](./awk-tabulador.md)

## Sources

- [CmdChallenge 38](../sources/cmdchallenge-38.md) - "[0:00:19] Sabemos una cosa: si barra n es el salto de línea, barra t el de tabulador; podemos hacer un grep con la opción -p, el patrón que nos interesa es uno de tipo compatible con perl, y le pasamos el patrón barra t y el nombre del fichero." · "[0:00:38] Nos pide líneas, no nos olvidemos: hay que hacer un wc -l, las contamos."
