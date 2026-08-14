---
type: "concept"
title: "sort con el fichero como parámetro"
description: "sort access.log es suficiente: no hace falta cat previo, y con ficheros grandes el cat es contraproducente."
tags: [sort, cat, buenas-practicas]
videos: [cmdchallenge-19]
created: "2026-08-08"
updated: "2026-08-08"
---

# sort con el fichero como parámetro

sort access.log es suficiente: no hace falta cat previo, y con ficheros grandes el cat es contraproducente.

## Related

- [Ordenación carácter a carácter](./ordenacion-caracter.md)

## Sources

- [CmdChallenge 19](../sources/cmdchallenge-19.md) - "[0:00:42] Veo que en muchas soluciones la gente utiliza cat para primero sacar por salida estándar el contenido de access log y luego con una tubería concatenar con sort; esto no es realmente necesario porque sort ya permite indicarle el access..." · "[0:01:03] Es más, puede ser contraproducente sacar primero todo el contenido del fichero por pantalla si access log es demasiado grande, hablo de un fichero del orden de megas o de gigas: siempre es recomendable utilizar el comando y el fichero,..."
