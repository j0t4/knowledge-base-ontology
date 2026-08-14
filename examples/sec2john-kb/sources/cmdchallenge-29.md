---
type: "source"
title: "CmdChallenge 29"
description: "CmdChallenge 29: listar recursivamente los nombres (sin path) de los ficheros que empiezan por un número, con find + basename + grep, find -printf '%f\\n', find -name '[0-9]*', o la expansión ** con la opción -s."
youtube_id: "RHzTbMsa05A"
url: "https://www.youtube.com/watch?v=RHzTbMsa05A"
slug: "cmdchallenge-29"
published: "2024-11-19"
duration: "2:59"
recency_rank: 81
raw: "../raw/cmdchallenge-29.md"
tags: [cmdchallenge, find, basename, grep, globbing, globstar]
created: "2026-08-08"
updated: "2026-08-08"
---

# CmdChallenge 29

Resolución de CmdChallenge 29 (nivel vaca): hay una mezcla de ficheros que empiezan con letras y números; hay que imprimir solo los nombres de todos los ficheros que empiezan con un número, recursivamente en el directorio actual. Un ls -R muestra un directorio padre con dos hijos y ficheros que empiezan por números y letras. Variante 1: find . -type f -exec basename {} \; — basename nos devuelve solo el nombre del fichero sin el path; luego tubería a grep -E '^[0-9]' — el circunflejo indica que el primer carácter solo puede pertenecer al grupo 0-9. Variante 2: find con -printf '%f\n' en lugar de -exec, con el mismo filtrado después. Variante 3: condensar todo en un único find con -name '[0-9]*' y -printf '%f\n'. Forma de pros con expansión de la shell: '**/[0-9]*' devuelve ficheros hacia abajo que empiecen de 0 a 9; hace falta el parámetro -s (globstar) para que funcione.

## Concepts covered

- [find + basename + grep](../concepts/find-basename-grep.md)
- [find -name '[0-9]*' -printf](../concepts/find-name-printf.md)
- [Globstar (**) y la opción -s](../concepts/globstar.md)

## Entities

- [CmdChallenge](../entities/organizations/cmdchallenge.md)

## Key moments

- **[0:00:34]** find -type f -exec basename {} \; + grep -E '^[0-9]'
- **[0:01:46]** Variante con -printf '%f\n'
- **[0:02:04]** Condensar con find -name '[0-9]*' -printf
- **[0:02:21]** Expansión '**/[0-9]*' con el parámetro globstar (-s)

## Transcript

[Raw transcript](../raw/cmdchallenge-29.md)
