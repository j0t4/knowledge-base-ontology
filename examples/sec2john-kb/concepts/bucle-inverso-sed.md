---
type: "concept"
title: "Bucle for inverso con sed"
description: "Recorrer las líneas de la última a la primera con un for y extraer cada una con sed -n."
tags: [for, sed, wc, bucles]
videos: [cmdchallenge-31]
created: "2026-08-08"
updated: "2026-08-08"
---

# Bucle for inverso con sed

Recorrer las líneas de la última a la primera con un for y extraer cada una con sed -n.

## Related

- [tac: cat al revés](./tac.md)

## Sources

- [CmdChallenge 31](../sources/cmdchallenge-31.md) - "[0:01:26] Length va a ser igual a un wc -l del fichero, imprimimos la variable para ver qué sale, y con una tubería le decimos que nos haga un cut con el delimitador espacio y el campo uno, para que solo coja el número." · "[0:02:04] Utilizamos el for: nuestra variable va a ser igual al valor de length, i sea mayor que cero, e i va a ir decrementando; vamos a generar un bucle que vaya desde la última línea hasta la primera, y ahora vamos a la línea i en el momento..."
