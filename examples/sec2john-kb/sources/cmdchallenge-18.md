---
type: "source"
title: "CmdChallenge 18"
description: "CmdChallenge 18: contar el número de ficheros del directorio actual con find . -type f | wc -l; la variante ls -l | wc -l da un resultado incorrecto por las líneas de cabecera."
youtube_id: "dZSwTI8SMdU"
url: "https://www.youtube.com/watch?v=dZSwTI8SMdU"
slug: "cmdchallenge-18"
published: "2024-10-10"
duration: "1:41"
recency_rank: 99
raw: "../raw/cmdchallenge-18.md"
tags: [cmdchallenge, find, wc, contar, ls]
created: "2026-08-08"
updated: "2026-08-08"
---

# CmdChallenge 18

Resolución de CmdChallenge 18 (nivel mosca): contar el número de ficheros en el directorio actual de trabajo e imprimir el número como un entero. Primero se usa find para ver qué hay: find del directorio actual con -type f para que solamente considere ficheros, no directorios; con una tubería se usa wc (word count) con la opción -l que cuenta líneas: el resultado es un 2, correcto. Otra forma: ls -l y wc -l da dos, pero no es correcto: ls -l devuelve una línea de cabecera (total) más las líneas de los ficheros, así que el número de líneas de salida no coincide con el número de ficheros real; la salida del primer comando (find | wc -l) son dos líneas distintas de las del segundo. En opinión del autor el test no está bien porque solamente mide el número de líneas que salen, no cuáles son — un pequeño error de CmdChallenge — pero se pasa igualmente.

## Concepts covered

- [Contar ficheros con find | wc -l](../concepts/find-wc.md)
- [Por qué ls -l | wc -l es incorrecto](../concepts/ls-wc-incorrecto.md)

## Entities

- [CmdChallenge](../entities/organizations/cmdchallenge.md)

## Key moments

- **[0:00:19]** find . -type f | wc -l: solo ficheros y contarlos con word count
- **[0:01:07]** ls -l | wc -l cuenta la línea de cabecera: resultado incorrecto

## Transcript

[Raw transcript](../raw/cmdchallenge-18.md)
