---
type: "source"
title: "CmdChallenge 5"
description: "CmdChallenge 5: imprimir las cinco últimas líneas de access.log con tail -n 5 (o tail -5); sed y awk necesitarían conocer el número total de líneas, y el cat + pipe es innecesario porque tail acepta el fichero directamente."
youtube_id: "Tewy-HGOMRU"
url: "https://www.youtube.com/watch?v=Tewy-HGOMRU"
slug: "cmdchallenge-5"
published: "2023-11-03"
duration: "1:49"
recency_rank: 120
raw: "../raw/cmdchallenge-5.md"
tags: [cmdchallenge, tail, lineas, sed, awk]
created: "2026-08-08"
updated: "2026-08-08"
---

# CmdChallenge 5

Resolución de CmdChallenge 5 (nivel telaraña): imprimir las cinco últimas líneas de access.log. Hay un comando que hace exactamente eso: tail. Pero tail por defecto imprime las 10 últimas líneas, así que hay que indicarle con -n que queremos 5: tail -n 5 access.log. Tail -5 también funciona. Los procesadores de líneas tipo awk o sed no resuelven tanto en este caso porque procesan el fichero secuencialmente línea a línea: necesitaríamos conocer el número de líneas total del fichero antes de poder usarlos; con sed hay que hacer lo mismo, conocer la línea inicial y la final para imprimirlas. Y el resto son opciones: con tail no es realmente necesario imprimir el fichero por pantalla y luego pipearlo con un tail -5, porque realmente puedes hacer tail -5 del fichero directamente, sin necesidad de utilizar una tubería: funcionaría igual, pero no es necesario.

## Concepts covered

- [tail -n N](../concepts/tail-n.md)
- [tail sin tubería](../concepts/tail-sin-cat.md)

## Entities

- [CmdChallenge](../entities/organizations/cmdchallenge.md)

## Key moments

- **[0:00:24]** tail -n 5 access.log: tail por defecto imprime 10, hay que indicar 5
- **[0:00:40]** sed y awk procesan secuencialmente: necesitarían el número total de líneas
- **[0:00:49]** cat | tail es innecesario: tail acepta el fichero directamente

## Transcript

[Raw transcript](../raw/cmdchallenge-5.md)
