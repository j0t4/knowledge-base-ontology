---
type: "source"
title: "CmdChallenge 40"
description: "CmdChallenge 40: eliminar los ficheros cuyo nombre empieza con un guion, usando la expansión de la shell con rutas relativas (rm ./-*) o find con -name y -delete."
youtube_id: "BCB2JFfXu6M"
url: "https://www.youtube.com/watch?v=BCB2JFfXu6M"
slug: "cmdchallenge-40"
published: "2024-12-12"
duration: "1:28"
recency_rank: 68
raw: "../raw/cmdchallenge-40.md"
tags: [cmdchallenge, rm, find, globbing, guiones]
created: "2026-08-08"
updated: "2026-08-08"
---

# CmdChallenge 40

Resolución de CmdChallenge 40 (nivel rosa): hay algunos ficheros en el directorio que empiezan con un guion en el nombre; hay que eliminarlos todos menos secret.txt. Primero se hace find . para ver qué hay: aparecen ficheros como -a, -m, -f. Solución 1: rm ./-* — la expansión de la shell sustituye el asterisco por todo lo que encuentra en el directorio; el ./ delante evita que los guiones se interpreten como opciones de rm; borra todo menos secret.txt. Solución 2 con find: find . -type f -name '-*' (la expresión regular del guion con el asterisco que representa todo lo demás) y aplicar -exec rm {} ; o el operando -delete. Así se resuelve el nivel 40.

## Concepts covered

- [Eliminar ficheros que empiezan con guion](../concepts/rm-guiones.md)
- [find -delete](../concepts/find-delete.md)

## Entities

- [CmdChallenge](../entities/organizations/cmdchallenge.md)

## Key moments

- **[0:00:19]** find . para ver los ficheros con guion: -a, -m, -f
- **[0:00:37]** Solución 1: rm ./-* — la expansión con ./ evita que se lean como opciones
- **[0:01:02]** Solución 2: find . -type f -name '-*' con -exec rm o -delete

## Transcript

[Raw transcript](../raw/cmdchallenge-40.md)
