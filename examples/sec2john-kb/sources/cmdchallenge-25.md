---
type: "source"
title: "CmdChallenge 25"
description: "CmdChallenge 25: imprimir recursivamente los ficheros del directorio actual sin el path, con find -exec basename, con xargs basename -a, o con sed para suprimir la parte inicial de cada línea hasta la última barra."
youtube_id: "MUH3icPvXrU"
url: "https://www.youtube.com/watch?v=MUH3icPvXrU"
slug: "cmdchallenge-25"
published: "2024-11-05"
duration: "2:31"
recency_rank: 88
raw: "../raw/cmdchallenge-25.md"
tags: [cmdchallenge, find, basename, xargs, sed, paths]
created: "2026-08-08"
updated: "2026-08-08"
---

# CmdChallenge 25

Resolución de CmdChallenge 25 (nivel leona): imprimir todos los ficheros en el directorio actual recursivamente, sin el path o la ruta al mismo; exclusivamente el nombre del archivo, eliminando todo el path hasta él. Solución 1: find . -type f (solo ficheros, pasando de directorios) con -exec basename: basename procesa cada ruta y extrae el nombre; se cierra con llaves (el fichero que find pasa) y contrabarra punto y coma. Solución 2: tubería a xargs basename — pero si se deja así da error por un operando extra (le pasa todos los nombres separados por espacio); hay que habilitar la opción -a de basename, que permite incluir una línea de parámetros en lugar de solo uno. Solución 3 con sed: de cada línea suprimir la parte inicial hasta la primera barra — con expresiones regulares extendidas (-E): sustituir la primera parte por la nada; detectarla escapando el punto para que se lea literal, luego cualquier carácter o caracteres hasta la última barra (con contrabarras para que no se interpreten), y una interrogación para indicar que el punto puede estar o no estar.

## Concepts covered

- [basename: el nombre sin el path](../concepts/basename.md)
- [Quitar el path con sed](../concepts/sed-quitar-path.md)

## Entities

- [CmdChallenge](../entities/organizations/cmdchallenge.md)

## Key moments

- **[0:00:19]** find -type f -exec basename {} \; : extrae solo el nombre de cada ruta
- **[0:01:11]** xargs basename -a: la opción -a permite múltiples parámetros
- **[0:01:28]** sed -E: suprimir la parte inicial de cada línea hasta la última barra

## Transcript

[Raw transcript](../raw/cmdchallenge-25.md)
