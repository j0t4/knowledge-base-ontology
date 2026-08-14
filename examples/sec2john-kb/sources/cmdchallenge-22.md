---
type: "source"
title: "CmdChallenge 22"
description: "CmdChallenge 22: imprimir los números del 1 al 100 separados por espacios, con seq -s ' ' 100, con seq 100 + xargs, o con un bucle for + echo -n."
youtube_id: "jgpiK8XCXOc"
url: "https://www.youtube.com/watch?v=jgpiK8XCXOc"
slug: "cmdchallenge-22"
published: "2024-10-24"
duration: "1:56"
recency_rank: 93
raw: "../raw/cmdchallenge-22.md"
tags: [cmdchallenge, seq, xargs, for, echo]
created: "2026-08-08"
updated: "2026-08-08"
---

# CmdChallenge 22

Resolución de CmdChallenge 22 (nivel perro): imprimir los números del 1 al 100 separados por espacios. Solución 1: el comando seq imprime una lista de números; con -s se indica un separador (en este caso un espacio) y luego el límite final 100. Solución 2 con seq sin conocer -s: seq 100 imprime los números hacia abajo, uno por línea; para separarlos por espacio, una tubería a xargs: xargs recibe cada línea del comando anterior (la primera línea uno, la segunda dos...) y las introduce en el siguiente comando; por defecto, si no se le indica ningún comando, xargs imprime las líneas por pantalla según le llegan, con lo que quedan separadas por espacios. Solución 3 con un bucle for: for i in {1..100}; do echo -n $i' '; done — la variable I recorre el rango de 1 a 100; echo por defecto introduce un salto de línea, así que se le indica -n para que no lo haga, y se imprime el valor de la variable I seguido de un espacio; el bucle se cierra con done.

## Concepts covered

- [seq](../concepts/seq.md)
- [xargs como separador de líneas](../concepts/xargs-separador.md)
- [Bucle for con echo -n](../concepts/for-echo-n.md)

## Entities

- [CmdChallenge](../entities/organizations/cmdchallenge.md)

## Key moments

- **[0:00:20]** seq -s ' ' 100: imprimir del 1 al 100 separados por un espacio
- **[0:00:51]** seq 100 | xargs: xargs por defecto imprime las líneas separadas por espacios
- **[0:01:24]** Bucle for con echo -n para evitar el salto de línea

## Transcript

[Raw transcript](../raw/cmdchallenge-22.md)
