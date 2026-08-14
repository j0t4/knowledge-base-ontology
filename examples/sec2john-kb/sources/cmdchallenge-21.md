---
type: "source"
title: "CmdChallenge 21"
description: "CmdChallenge 21: separar por líneas los números de un fichero delimitado por punto y coma, con sed 's/;/\\n/g' o con tr ';' '\\n' (tr no admite fichero, requiere tubería)."
youtube_id: "aqDWIhkxwpE"
url: "https://www.youtube.com/watch?v=aqDWIhkxwpE"
slug: "cmdchallenge-21"
published: "2024-10-22"
duration: "2:00"
recency_rank: 94
raw: "../raw/cmdchallenge-21.md"
tags: [cmdchallenge, sed, tr, sustitucion, stream-editor]
created: "2026-08-08"
updated: "2026-08-08"
---

# CmdChallenge 21

Resolución de CmdChallenge 21 (nivel mono): el archivo splitme.txt contiene una lista de números separados por un carácter punto y coma; hay que separar los números por el carácter punto y coma, un número por línea. Solución 1 con sed, el stream editor: trabajar esa línea transformando los puntos y comas a un salto de línea: 's/;/\n/g' — la s de sustitución (sintaxis de sed), slash punto y coma que es el carácter a sustituir, otro slash como separador, contrabarra n que es el carácter de salto de línea por el que vamos a sustituir, y otro slash con G para indicar sustitución general en toda la línea; al final el fichero a atacar. Solución 2 con tr: tr sustituye caracteres o los elimina de un stream; apreciación: tr no admite un fichero como entrada, así que hay que soltar ese fichero por pantalla mediante una tubería y pasarle el string a tr, indicando cambiar los puntos y comas por contrabarra n, el salto de línea.

## Concepts covered

- [sed s/;/\n/g](../concepts/sed-sustitucion-salto.md)
- [tr para sustituir caracteres](../concepts/tr-sustitucion.md)

## Entities

- [CmdChallenge](../entities/organizations/cmdchallenge.md)

## Key moments

- **[0:00:33]** sed 's/;/\n/g': transformar los puntos y comas a saltos de línea
- **[0:01:31]** tr ';' '\n': tr no admite fichero como entrada, hay que usar tubería

## Transcript

[Raw transcript](../raw/cmdchallenge-21.md)
