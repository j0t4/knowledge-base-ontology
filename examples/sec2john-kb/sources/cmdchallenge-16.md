---
type: "source"
title: "CmdChallenge 16"
description: "CmdChallenge 16: imprimir las líneas que contienen el string 500, sin el nombre del archivo ni la ruta, en todos los ficheros access.log* recursivos, con grep -rh 500 o con find + xargs grep -h."
youtube_id: "XBjtriRz1mA"
url: "https://www.youtube.com/watch?v=XBjtriRz1mA"
slug: "cmdchallenge-16"
published: "2024-10-03"
duration: "1:31"
recency_rank: 104
raw: "../raw/cmdchallenge-16.md"
tags: [cmdchallenge, grep, recursivo, find, xargs]
created: "2026-08-08"
updated: "2026-08-08"
---

# CmdChallenge 16

Resolución de CmdChallenge 16 (nivel araña): imprimir todas las líneas que coinciden, sin el nombre del archivo o la ruta, en todos los ficheros debajo del directorio actual que empiezan con access.log y conteniendo el string 500. No hay archivos llamados access.log en el directorio actual, así que hay que recuperarlos recursivamente. Solución 1 con grep: hay que hacerlo de forma recursiva porque hay archivos hacia abajo dentro de la estructura de directorios: grep con la opción -r para acceder recursivamente, e incluir -h, porque la h le quita el nombre o el path al fichero; se indica el patrón 500. Solución 2 con find: find access.log* va a encontrar todos los archivos de tipo access.log; con xargs se pasa esa salida como input a grep -h con el string 500, y funciona igual.

## Concepts covered

- [grep -r y -h](../concepts/grep-rh.md)
- [find + xargs grep](../concepts/find-xargs-grep.md)

## Entities

- [CmdChallenge](../entities/organizations/cmdchallenge.md)

## Key moments

- **[0:00:41]** grep -rh 500: -r recursivo y -h sin nombre de fichero
- **[0:01:00]** find access.log* + xargs grep -h 500

## Transcript

[Raw transcript](../raw/cmdchallenge-16.md)
