---
type: "source"
title: "CmdChallenge 19"
description: "CmdChallenge 19: ordenar el contenido de access.log con sort; sort acepta el fichero como parámetro directo, sin necesidad de cat previo (que además es contraproducente con ficheros grandes)."
youtube_id: "56JnzBQ1jQI"
url: "https://www.youtube.com/watch?v=56JnzBQ1jQI"
slug: "cmdchallenge-19"
published: "2024-10-15"
duration: "1:29"
recency_rank: 97
raw: "../raw/cmdchallenge-19.md"
tags: [cmdchallenge, sort, ordenacion, cat]
created: "2026-08-08"
updated: "2026-08-08"
---

# CmdChallenge 19

Resolución de CmdChallenge 19 (nivel lombriz): imprimir los contenidos de access.log ordenados. Para ordenar en Linux existe el comando sort; no dan ninguna indicación de criterio, así que se prueba un sort directo de access.log. Mirando la salida, sort ordena carácter a carácter: como el fichero son IPs al principio de la línea, es un contenido numérico (1, 1, 1, 2, 2, 2, 5, 6, 7 ascendente, después la segunda cifra forma un 10, 16, 19, 20 hacia arriba). Un detalle: en muchas soluciones la gente usa cat para sacar por salida estándar el contenido y luego una tubería con sort; esto no es realmente necesario porque sort ya permite indicar access.log como un parámetro. Es más, puede ser contraproducente sacar primero todo el contenido del fichero por pantalla si access.log es demasiado grande, del orden de megas o de gigas: siempre es recomendable utilizar el comando con el fichero directamente, lo otro es un poco redundante.

## Concepts covered

- [sort con el fichero como parámetro](../concepts/sort-sin-cat.md)
- [Ordenación carácter a carácter](../concepts/ordenacion-caracter.md)

## Entities

- [CmdChallenge](../entities/organizations/cmdchallenge.md)

## Key moments

- **[0:00:22]** sort ordena carácter a carácter; las IPs son contenido numérico
- **[0:00:42]** cat | sort es redundante: sort acepta el fichero como parámetro
- **[0:01:03]** Con ficheros de megas o gigas, el cat previo es contraproducente

## Transcript

[Raw transcript](../raw/cmdchallenge-19.md)
