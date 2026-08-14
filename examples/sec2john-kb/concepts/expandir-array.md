---
type: "concept"
title: "Expandir y mostrar arrays"
description: "${arr[@]} expande todos los valores, ${!arr[@]} los índices, ${#arr[@]} la longitud; las llaves son obligatorias."
tags: [bash, arrays, expansion]
videos: [bash-38-indexed-and-associative-arrays]
created: "2026-08-08"
updated: "2026-08-08"
---

# Expandir y mostrar arrays

${arr[@]} expande todos los valores, ${!arr[@]} los índices, ${#arr[@]} la longitud; las llaves son obligatorias.

## Related

- [Arrays indexados](./arrays-indexados.md)

## Sources

- [#! Bash 38 - Indexed and associative arrays](../sources/bash-38-indexed-and-associative-arrays.md) - "[0:02:05] Hay que ponerle llaves a la variable del array para que la shell no tenga conflicto con la expansión de otros elementos: con variables normales es optativo, pero con los arrays es obligatorio." · "[0:02:56] Si necesito expandir solamente los índices, utilizo esta expresión con el símbolo de admiración: ${!arr[@]}."
