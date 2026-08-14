---
type: "source"
title: "CmdChallenge 37"
description: "CmdChallenge 37: imprimir un archivo con nombre incómodo (con puntos, espacios y guiones), usando comillas simples para el literal, expansión de la shell con doble asterisco, redirección de errores o find con -exec."
youtube_id: "fwAMIMBhidg"
url: "https://www.youtube.com/watch?v=fwAMIMBhidg"
slug: "cmdchallenge-37"
published: "2024-12-04"
duration: "2:01"
recency_rank: 72
raw: "../raw/cmdchallenge-37.md"
tags: [cmdchallenge, cat, comillas, globbing, find, exec]
created: "2026-08-08"
updated: "2026-08-08"
---

# CmdChallenge 37

Resolución de CmdChallenge 37 (nivel rana): hay un archivo en ./.pun bar espacio dflt.txt y hay que mostrar sus contenidos. Cat directo no funciona: la shell interpreta puntos, espacios y guiones. Forma 1: las comillas simples son las más restrictivas de las dos que existen: pasan el literal completamente, sin que la shell haga interpretaciones previas. Forma 2 con expansión de la shell: ./*/*/.* — el doble asterisco indica cualquier directorio, y .* el fichero oculto; la shell lo expande, pero al expandir todo lo que encuentra da errores; se arregla redirigiendo los errores a /dev/null (2>/dev/null). Forma 3: find del directorio actual con -type f, -name '*.txt' y -exec cat {} ; — funciona sin conocer ni expansiones ni comillas.

## Concepts covered

- [Comillas simples para literales](../concepts/comillas-simples-literal.md)
- [Doble asterisco (**) en la expansión](../concepts/globbing-doble-asterisco.md)

## Entities

- [CmdChallenge](../entities/organizations/cmdchallenge.md)

## Key moments

- **[0:00:21]** Cat directo no funciona; las comillas simples pasan el literal sin interpretaciones
- **[0:01:00]** Expansión con doble asterisco (**) para directorios y redirección de errores a /dev/null
- **[0:01:36]** find -type f -name '*.txt' -exec cat {} ;

## Transcript

[Raw transcript](../raw/cmdchallenge-37.md)
