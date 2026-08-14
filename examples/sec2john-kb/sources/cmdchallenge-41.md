---
type: "source"
title: "CmdChallenge 41"
description: "CmdChallenge 41: fusionar dos ficheros de procesos (ps1, ps2), ordenar por la columna PID numéricamente y eliminar líneas repetidas, con sort -t ' ' -k2n y uniq, o la variante sin tuberías con sort -u."
youtube_id: "nsIB8q3iD3E"
url: "https://www.youtube.com/watch?v=nsIB8q3iD3E"
slug: "cmdchallenge-41"
published: "2024-12-18"
duration: "1:44"
recency_rank: 67
raw: "../raw/cmdchallenge-41.md"
tags: [cmdchallenge, sort, uniq, pid, tuberias]
created: "2026-08-08"
updated: "2026-08-08"
---

# CmdChallenge 41

Resolución de CmdChallenge 41 (nivel rosa): hay dos ficheros, ps1 y ps2, con salidas de procesos; hay que imprimir el contenido de los dos ficheros ordenado por el PID y eliminar las líneas repetidas. Primero se hace cat de ambos (con sort -s ps1 ps2 para evitar problemas), y se pasa por una tubería a sort: es un comando muy versátil que permite ordenar incluso por columnas — con -t ' ' se indica el separador (el espacio), y con -k2n la clave: la columna 2 (el PID) en orden numérico; luego uniq elimina los duplicados. Segunda solución sin tuberías: sort -s ps1 ps2 -k2n -u — el parámetro -u hace lo mismo que uniq y ahorra una tubería. Así se resuelve el penúltimo ejercicio de la serie.

## Concepts covered

- [sort por columnas](../concepts/sort-columnas.md)
- [uniq y sort -u](../concepts/sort-u-uniq.md)

## Entities

- [CmdChallenge](../entities/organizations/cmdchallenge.md)

## Key moments

- **[0:00:20]** cat de los dos ficheros: salida de procesos; objetivo: ordenar por PID y eliminar duplicados
- **[0:00:39]** sort con -t ' ' (separador) y -k2n (columna PID numérica)
- **[0:00:58]** uniq para eliminar duplicados
- **[0:01:19]** Variante sin tuberías: sort -u hace lo mismo que uniq

## Transcript

[Raw transcript](../raw/cmdchallenge-41.md)
