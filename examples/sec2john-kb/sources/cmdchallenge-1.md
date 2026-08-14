---
type: "source"
title: "CmdChallenge 1"
description: "CmdChallenge 1: imprimir la frase Hello World en el terminal con un único comando, usando echo (la solución natural), printf, cat con un heredoc, o incluso un one-liner con base64."
youtube_id: "rPnv6YPvW9M"
url: "https://www.youtube.com/watch?v=rPnv6YPvW9M"
slug: "cmdchallenge-1"
published: "2023-08-03"
duration: "1:29"
recency_rank: 128
raw: "../raw/cmdchallenge-1.md"
tags: [cmdchallenge, echo, printf, base64]
created: "2026-08-08"
updated: "2026-08-08"
---

# CmdChallenge 1

Resolución de CmdChallenge 1 (nivel caracol), el primer reto: imprimir la frase Hello World en el terminal con un único comando. Hay muchas formas de imprimir texto en la línea de comandos: una forma es utilizar el comando echo: echo 'Hello World' — ya nos ha dado una solución. Opción 2: printf 'Hello World' — correcto. Se revisan soluciones de la gente: una forma de imprimir con cat, interesante, nos lo apuntamos; y una solución curiosa del autor: coger el string Hello World en base64 (más de 64 caracteres), hacerle un echo y concatenarlo con base64 -d para decodificarlo: debería dar Hello World; el autor intenta buscar su solución en la lista de la gente pero no aparece.

## Concepts covered

- [Imprimir texto con echo](../concepts/imprimir-texto.md)
- [printf](../concepts/printf.md)
- [Imprimir con base64](../concepts/base64-decode.md)

## Entities

- [CmdChallenge](../entities/organizations/cmdchallenge.md)

## Key moments

- **[0:00:17]** echo 'Hello World': la solución natural
- **[0:00:32]** printf 'Hello World' también funciona
- **[0:00:55]** One-liner curioso: echo + base64 -d

## Transcript

[Raw transcript](../raw/cmdchallenge-1.md)
