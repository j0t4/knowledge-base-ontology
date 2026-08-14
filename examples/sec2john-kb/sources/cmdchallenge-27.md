---
type: "source"
title: "CmdChallenge 27"
description: "CmdChallenge 27: listar los ficheros del directorio actual reemplazando los espacios de los nombres por puntos, con ls + tr o con ls + sed 's/ /./g' escapando el espacio."
youtube_id: "7Ixd_90SFCk"
url: "https://www.youtube.com/watch?v=7Ixd_90SFCk"
slug: "cmdchallenge-27"
published: "2024-11-12"
duration: "1:25"
recency_rank: 85
raw: "../raw/cmdchallenge-27.md"
tags: [cmdchallenge, ls, tr, sed, sustitucion]
created: "2026-08-08"
updated: "2026-08-08"
---

# CmdChallenge 27

Resolución de CmdChallenge 27 (nivel caballo): los archivos de este challenge contienen espacios; hay que listar todos los ficheros solo con el nombre, en el directorio actual, reemplazando todos los espacios con un carácter punto. Primer paso: ls — se ven archivos con nombres de personas con un espacio en medio. Solución 1: tubería a tr para traducir directamente los espacios en puntos. Solución 2: tubería a sed, el stream editor: 's/ /./g' — la s de sustitución, la barra, el espacio que es el carácter a sustituir, el punto, y la g de global por si acaso hay más de un espacio en el nombre del fichero; el espacio hay que escaparlo con una contrabarra para que no se interprete.

## Concepts covered

- [tr: traducir caracteres](../concepts/tr-traducir.md)
- [sed s/ /./g](../concepts/sed-sustitucion.md)

## Entities

- [CmdChallenge](../entities/organizations/cmdchallenge.md)

## Key moments

- **[0:00:24]** ls muestra ficheros con espacios; tr traduce espacios en puntos
- **[0:00:43]** sed 's/ /./g': la s de sustitución con la g de global
- **[0:01:05]** El espacio se escapa con una contrabarra

## Transcript

[Raw transcript](../raw/cmdchallenge-27.md)
