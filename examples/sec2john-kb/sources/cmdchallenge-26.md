---
type: "source"
title: "CmdChallenge 26"
description: "CmdChallenge 26: renombrar recursivamente todos los ficheros eliminando la extensión, con el comando rename (una llamada al kernel con sintaxis tipo sed) o con find -exec sh -c 'mv {} $(echo {} | cut -d. -f1)'."
youtube_id: "0lp2dWxZrhY"
url: "https://www.youtube.com/watch?v=0lp2dWxZrhY"
slug: "cmdchallenge-26"
published: "2024-11-07"
duration: "2:30"
recency_rank: 86
raw: "../raw/cmdchallenge-26.md"
tags: [cmdchallenge, rename, mv, find, exec, cut, extensiones]
created: "2026-08-08"
updated: "2026-08-08"
---

# CmdChallenge 26

Resolución de CmdChallenge 26 (nivel tigre), el más difícil hasta ahora: renombrar todos los ficheros eliminando la parte de la extensión, del directorio actual, recursivamente. Para renombrar se piensa en mv, pero mv no tiene la capacidad de renombrar múltiples ficheros a la vez; habría que inventar un loop en bash. La opción interesante es el comando rename, poco conocido pero muy útil: find . -type f, tubería a rename con sintaxis similar a sed: 's/\..*//' — la s de sustitución, la segunda parte es la expresión regular por la que queremos matchear (el punto a partir del cual está la extensión y todo lo que venga después), y la tercera parte es la nada: elimina la extensión. Segunda forma, más tediosa: find -exec sh -c 'mv {} $(echo {} | cut -d. -f1)' — para poder usar mv: el fichero origen es el path que find pasa con las llaves, y el destino sin la extensión se obtiene con una expansión de la shell: un echo del nombre procesado con cut -d. -f1, que corta por el punto y coge el campo uno; dentro del find hay que cerrar con el final correspondiente.

## Concepts covered

- [El comando rename](../concepts/rename.md)
- [mv + cut para quitar la extensión](../concepts/mv-cut-extension.md)

## Entities

- [CmdChallenge](../entities/organizations/cmdchallenge.md)

## Key moments

- **[0:00:20]** mv no renombra múltiples ficheros: para eso está rename, una llamada al kernel
- **[0:00:40]** find + rename 's/\..*//': matchear el punto y todo lo posterior y sustituirlo por nada
- **[0:01:21]** find -exec sh -c 'mv {} $(echo {} | cut -d. -f1)'

## Transcript

[Raw transcript](../raw/cmdchallenge-26.md)
