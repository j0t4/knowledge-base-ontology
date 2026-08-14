---
type: "source"
title: "CmdChallenge 3"
description: "CmdChallenge 3: listar los nombres de todos los ficheros del directorio actual, uno por línea, con ls -1, dir -1 o find *."
youtube_id: "xOhnDU19hSQ"
url: "https://www.youtube.com/watch?v=xOhnDU19hSQ"
slug: "cmdchallenge-3"
published: "2023-09-03"
duration: "1:15"
recency_rank: 123
raw: "../raw/cmdchallenge-3.md"
tags: [cmdchallenge, ls, dir, find, listado]
created: "2026-08-08"
updated: "2026-08-08"
---

# CmdChallenge 3

Resolución de CmdChallenge 3 (nivel gusano): listar los nombres de todos los ficheros en el actual directorio, un archivo por línea. Siempre que veamos listar tenemos que pensar en ls: si hago un ls directamente funciona, pero la opción concreta que da el listado tal como pide el ejercicio es aplicar el parámetro -1, que precisamente lista un archivo por línea, justo lo que queremos. Opción 2: dir — pero sin más no funciona, está devolviendo la salida de los ficheros todos en una línea; hay que añadirle el parámetro -1 igual que con ls, y ahí sí funciona. Opción 3: find — encuentra en función de un criterio los ficheros y los muestra en un listado; si le decimos find del directorio actual no funciona porque en la salida me está anteponiendo el punto barra; entonces le decimos find * — es una variable de expansión de la shell — y con eso sí va a funcionar.

## Concepts covered

- [ls -1](../concepts/ls-1.md)
- [find *](../concepts/find-asterisco.md)

## Entities

- [CmdChallenge](../entities/organizations/cmdchallenge.md)

## Key moments

- **[0:00:19]** ls -1: lista un archivo por línea
- **[0:00:39]** dir -1: igual que ls, necesita el parámetro -1
- **[0:00:57]** find *: evita el punto barra que antepone find .

## Transcript

[Raw transcript](../raw/cmdchallenge-3.md)
