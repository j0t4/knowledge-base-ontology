---
type: "source"
title: "CmdChallenge 14"
description: "CmdChallenge 14: imprimir los nombres de los archivos del directorio actual que contienen el string 500, con grep -l 500 * (opción que suprime la salida normal y escribe solo el nombre), o con grep + cut + uniq."
youtube_id: "h0cXQmD_CLE"
url: "https://www.youtube.com/watch?v=h0cXQmD_CLE"
slug: "cmdchallenge-14"
published: "2024-09-26"
duration: "1:16"
recency_rank: 107
raw: "../raw/cmdchallenge-14.md"
tags: [cmdchallenge, grep, cut, uniq]
created: "2026-08-08"
updated: "2026-08-08"
---

# CmdChallenge 14

Resolución de CmdChallenge 14 (nivel avispa): imprimir todos los archivos en el directorio actual, uno por línea, no el path, solamente el nombre del archivo que contiene el string 500. Camino corto: grep del patrón 500 para todos los archivos del directorio da un error porque la salida no es la que piden: solo se quiere el nombre del archivo, nada más. Curiosamente grep tiene una opción, -l, que elimina el output normal de grep y en su lugar escribe el nombre del fichero: es exactamente lo que queremos; se indica con -l y el patrón 500 para todos los archivos del directorio (con * o sin control). Camino largo: grep sin la opción -l con el mismo patrón 500 sobre todos los archivos da una salida con repeticiones: se concatena con cut con el delimitador dos puntos y el campo primero, que da el nombre del fichero; pero sigue siendo incorrecta porque hay repeticiones, así que se usa el comando uniq.

## Concepts covered

- [grep -l: solo nombres de fichero](../concepts/grep-l.md)
- [grep + cut + uniq](../concepts/grep-cut-uniq.md)

## Entities

- [CmdChallenge](../entities/organizations/cmdchallenge.md)

## Key moments

- **[0:00:18]** grep -l 500 *: solo escribe el nombre del fichero que contiene el patrón
- **[0:00:52]** Camino largo: grep 500 * | cut -d: -f1 | uniq

## Transcript

[Raw transcript](../raw/cmdchallenge-14.md)
