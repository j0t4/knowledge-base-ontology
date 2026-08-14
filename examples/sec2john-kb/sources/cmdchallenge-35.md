---
type: "source"
title: "CmdChallenge 35"
description: "CmdChallenge 35: imprimir la línea anterior a cada línea que contenga '404' en todos los access.log* del directorio, recursivamente, acumulando la línea previa con awk o usando el globbing ** de la shell."
youtube_id: "d3RU1-YwEfY"
url: "https://www.youtube.com/watch?v=d3RU1-YwEfY"
slug: "cmdchallenge-35"
published: "2024-11-30"
duration: "1:59"
recency_rank: 74
raw: "../raw/cmdchallenge-35.md"
tags: [cmdchallenge, awk, find, globbing, logs, 404]
created: "2026-08-08"
updated: "2026-08-08"
---

# CmdChallenge 35

Resolución de CmdChallenge 35 (nivel pollito): imprimir todas las líneas coincidentes sin el nombre del archivo o el path, en todos los archivos bajo el directorio actual que empiezan con access.log, donde la siguiente línea contiene el string 404; buscar recursivamente. Básicamente, cuando encontremos la línea que matchea con un 404, imprimir la anterior. Solución 1: find . -type f -name 'access.log*' -exec awk: se detecta el patrón 404, acumulando la línea anterior en una variable (anterior=$0) para que, al encontrar 404, se imprima la variable antes de reasignarla. Solución 2 con expansión de la shell: en lugar de find, ejecutar el mismo awk con '**/*access.log*' — la shell expande esto antes de ejecutar awk a todos los ficheros que empiecen por access.log y hacia abajo, y funciona igual.

## Concepts covered

- [Imprimir la línea anterior con awk](../concepts/awk-linea-anterior.md)
- [Globbing recursivo con **](../concepts/globbing-recursivo.md)

## Entities

- [CmdChallenge](../entities/organizations/cmdchallenge.md)

## Key moments

- **[0:00:21]** Objetivo: imprimir la línea anterior a la que contiene 404
- **[0:00:43]** awk: acumular la línea anterior en una variable y imprimirla al encontrar 404
- **[0:01:23]** Alternativa: globbing **/*access.log* en lugar de find

## Transcript

[Raw transcript](../raw/cmdchallenge-35.md)
