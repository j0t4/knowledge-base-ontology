---
type: "concept"
title: "Primera instancia de cada duplicado con awk"
description: "Guardar las líneas vistas en un array y solo imprimir las que aún no están dentro."
tags: [awk, arrays, duplicados]
videos: [cmdchallenge-32]
created: "2026-08-08"
updated: "2026-08-08"
---

# Primera instancia de cada duplicado con awk

Guardar las líneas vistas en un array y solo imprimir las que aún no están dentro.

## Related

- [Eliminar duplicados sin ordenar](./orden-sin-sort.md)

## Sources

- [CmdChallenge 32](../sources/cmdchallenge-32.md) - "[0:00:56] Utilizamos awk con una condición if: creamos un array que se llame vistos, utilizamos el dólar uno dentro de ese array; esto quiere decir que si la línea actual no está dentro del array, porque la igualamos a cero, entonces la imprime:..." · "[0:01:38] Como procesamos secuencialmente de arriba a abajo, solamente nos va a imprimir las primeras líneas que encuentra; aquí hay que decirle en algún sitio que nos agregue esa línea al array, y esto se hace con un autoincremental: vistos..."
