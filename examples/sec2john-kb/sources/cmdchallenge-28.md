---
type: "source"
title: "CmdChallenge 28"
description: "CmdChallenge 28: imprimir los directorios (sin duplicados) que contienen uno o más ficheros con extensión .tf, con find -printf '%h\\n' + sort -u o con la expansión de la shell y dirname."
youtube_id: "B_9_2xK4AQc"
url: "https://www.youtube.com/watch?v=B_9_2xK4AQc"
slug: "cmdchallenge-28"
published: "2024-11-16"
duration: "2:14"
recency_rank: 83
raw: "../raw/cmdchallenge-28.md"
tags: [cmdchallenge, find, printf, sort, dirname, globbing]
created: "2026-08-08"
updated: "2026-08-08"
---

# CmdChallenge 28

Resolución de CmdChallenge 28 (nivel unicornio): hay directorios que contienen archivos con extensiones diferentes; hay que imprimir todos aquellos directorios, uno por línea sin duplicados, que contienen uno o más archivos con extensión .tf. Solución 1: find . -type f -name '*.tf' — esto da los .tf con todo su path; lo que pide el ejercicio es eliminar el fichero del path, es decir, dar el directorio padre: se usa el operando -printf de find, que con '%h' coge el path padre eliminando el nombre del fichero, más '\n' para el salto de línea. Como hay duplicados, un sort -u ordena eliminándolos. Solución 2 con expansión de la shell: ls '**/*.tf' da el mismo listado; se pasa con xargs a dirname y se eliminan duplicados con sort -u. Solución 3: dirname sobre la expansión '**/*.tf' y tubería para eliminar duplicados.

## Concepts covered

- [find -printf '%h' para el directorio padre](../concepts/find-printf-h.md)
- [dirname + sort -u](../concepts/dirname-duplicados.md)

## Entities

- [CmdChallenge](../entities/organizations/cmdchallenge.md)

## Key moments

- **[0:00:25]** find -type f -name '*.tf'; -printf '%h\n' para el directorio padre
- **[0:01:06]** sort -u elimina los directorios duplicados
- **[0:01:27]** ls '**/*.tf' + xargs dirname + sort -u
- **[0:01:49]** dirname sobre la expansión de la shell directamente

## Transcript

[Raw transcript](../raw/cmdchallenge-28.md)
