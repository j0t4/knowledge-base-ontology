---
type: "source"
title: "CmdChallenge 38"
description: "CmdChallenge 38: contar las líneas que contienen un tabulador en un fichero, con grep -P '\\t' + wc -l o directamente awk '/\\t/' | wc -l."
youtube_id: "2iYafaKU-6Y"
url: "https://www.youtube.com/watch?v=2iYafaKU-6Y"
slug: "cmdchallenge-38"
published: "2024-12-06"
duration: "1:34"
recency_rank: 71
raw: "../raw/cmdchallenge-38.md"
tags: [cmdchallenge, grep, awk, tabulador, wc]
created: "2026-08-08"
updated: "2026-08-08"
---

# CmdChallenge 38

Resolución de CmdChallenge 38 (nivel hombre reptil): cuántas líneas contienen un carácter de tabulador en el archivo file_with_tabs.txt. Un cat muestra el fichero: hay que distinguir los tabuladores de los espacios. Sabemos que \n es el salto de línea y \t el tabulador. Solución 1: grep -P (patrón compatible con Perl) con el patrón '\t' sobre el fichero, y como nos piden líneas, no olvidar wc -l para contarlas. Solución 2: el tabulador se puede interpretar fácilmente con awk: awk '/\t/' detecta y devuelve las líneas con tabulador (por defecto las imprime), y de nuevo wc -l para contar las líneas.

## Concepts covered

- [Buscar tabuladores con grep -P](../concepts/grep-tabulador.md)
- [Tabuladores con awk](../concepts/awk-tabulador.md)

## Entities

- [CmdChallenge](../entities/organizations/cmdchallenge.md)

## Key moments

- **[0:00:19]** cat del fichero; \n salto de línea, \t tabulador
- **[0:00:38]** grep -P con patrón '\t' + wc -l para contar
- **[0:00:52]** Alternativa con awk '/\t/' + wc -l

## Transcript

[Raw transcript](../raw/cmdchallenge-38.md)
