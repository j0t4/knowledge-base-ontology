---
type: "source"
title: "CmdChallenge 39"
description: "CmdChallenge 39: eliminar recursivamente todos los ficheros que no tengan extensión .txt ni .exe, con cuatro enfoques: find+grep+xargs, agrupación de regex, find con -not y -exec, y sustitución de comandos."
youtube_id: "THD2JhXpfPg"
url: "https://www.youtube.com/watch?v=THD2JhXpfPg"
slug: "cmdchallenge-39"
published: "2024-12-10"
duration: "3:10"
recency_rank: 70
raw: "../raw/cmdchallenge-39.md"
tags: [cmdchallenge, find, grep, xargs, rm, sustitucion]
created: "2026-08-08"
updated: "2026-08-08"
---

# CmdChallenge 39

Resolución de CmdChallenge 39 (nivel florecilla rosa): hay archivos con diferentes extensiones; hay que eliminar todos los que no tengan .txt ni .exe como extensión, recursivamente. Solución 1: find . -type f, tubería a grep -vE (negación de expresiones regulares extendidas) con dos -e: '.*\..txt$' y '.*\..exe$' (sin olvidar el final de línea $), y pasar el listado a xargs rm — xargs coge línea a línea y lo pasa como parámetro al comando. Solución 2: agrupar las dos expresiones en una: '.*\..\((txt\||exe\))$'. Solución 3: solo find: find . -type f -not -name '*.txt' -not -name '*.exe' -exec rm {} ;. Solución 4: sustitución de comandos: rm $(comando), la shell primero resuelve el comando envuelto, devuelve un listado, y eso se usa como entrada de rm.

## Concepts covered

- [find + grep -v + xargs](../concepts/grep-v-eliminar.md)
- [find con -not y -exec](../concepts/find-not-name.md)
- [Sustitución de comandos con rm](../concepts/sustitucion-rm.md)

## Entities

- [CmdChallenge](../entities/organizations/cmdchallenge.md)

## Key moments

- **[0:00:20]** find . para ver los ficheros; objetivo: eliminar los que no sean .txt ni .exe
- **[0:00:39]** find + grep -vE con dos -e (txt y exe) + xargs rm
- **[0:01:40]** Variante: agrupar las regex en una con paréntesis y barra vertical
- **[0:02:03]** Solo find: -type f -not -name ... -exec rm
- **[0:02:29]** Sustitución de comandos: rm $(comando)

## Transcript

[Raw transcript](../raw/cmdchallenge-39.md)
