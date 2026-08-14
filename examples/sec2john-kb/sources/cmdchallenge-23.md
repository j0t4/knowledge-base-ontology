---
type: "source"
title: "CmdChallenge 23"
description: "CmdChallenge 23: eliminar la frase 'challenges are difficult' de todos los ficheros .txt recursivamente, con find -exec sed -i 's/challenges are difficult//g' {} \\; o con la expansión **/*.txt de la shell."
youtube_id: "Vc1iBf4uAbs"
url: "https://www.youtube.com/watch?v=Vc1iBf4uAbs"
slug: "cmdchallenge-23"
published: "2024-10-29"
duration: "2:27"
recency_rank: 91
raw: "../raw/cmdchallenge-23.md"
tags: [cmdchallenge, sed, find, exec, sustitucion, globbing]
created: "2026-08-08"
updated: "2026-08-08"
---

# CmdChallenge 23

Resolución de CmdChallenge 23 (nivel zorro): ficheros de texto con extensión .txt contienen la frase 'challenges are difficult'; hay que eliminarla de todos los ficheros de texto recursivamente, sin tocar nada de lo demás. El ejercicio tiene dos partes: encontrar todos los ficheros txt desde la raíz del directorio y, para aquellos que contengan la frase, eliminarla del fichero. Primer paso: find en el directorio actual con -name '*.txt'. Segundo paso: con find -exec se usa el stream editor sed con la opción -i para hacer el cambio directamente en el fichero: una sustitución 's/challenges are difficult//g' — la frase se cambia por nada, con la g para una sustitución general en todas las líneas. Ojo: el operando exec exige incluir un carácter escape y el punto y coma, es sintaxis de exec. Alternativa: ahorrarse find con la expansión de la shell '**/*.txt' — todos los txt desde el directorio actual hacia abajo — y aplicar la misma sustitución de sed sobre esos archivos.

## Concepts covered

- [sed -i: editar el fichero en el sitio](../concepts/sed-i-inplace.md)
- [Sintaxis de find -exec](../concepts/find-exec-sintaxis.md)

## Entities

- [CmdChallenge](../entities/organizations/cmdchallenge.md)

## Key moments

- **[0:00:38]** find -name '*.txt' para localizar los ficheros a procesar
- **[0:00:56]** sed -i 's/challenges are difficult//g': sustitución en el propio fichero
- **[0:01:35]** El exec exige el escape y el punto y coma
- **[0:02:00]** Alternativa: expansión '**/*.txt' en lugar de find

## Transcript

[Raw transcript](../raw/cmdchallenge-23.md)
