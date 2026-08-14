---
type: "concept"
title: "Detectar primos con factor"
description: "La función factor descompone un número; si solo produce un factor (él mismo), el número es primo."
tags: [factor, primos, bash]
videos: [cmdchallenge-33]
created: "2026-08-08"
updated: "2026-08-08"
---

# Detectar primos con factor

La función factor descompone un número; si solo produce un factor (él mismo), el número es primo.

## Related

- [Contar únicos con sort -u y wc -l](./sort-u-wc.md)

## Sources

- [CmdChallenge 33](../sources/cmdchallenge-33.md) - "[0:00:22] En bash tenemos la función factor: haciéndola sobre un número nos va a indicar los factores que componen ese número; un número primo, por ejemplo el siete, nos va a dar un factor de sí mismo, aquí ya tenemos un discriminante." · "[0:01:09] Todas aquellas líneas en las que solo haya un espacio son números primos: con awk tenemos que hacer uso de una variable especial que es NF, number of fields; si NF es igual a dos, lo que hacemos es imprimir dólar uno."
