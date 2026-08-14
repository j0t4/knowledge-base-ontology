---
type: "source"
title: "CmdChallenge 31"
description: "CmdChallenge 31: imprimir el fichero reverseme.txt en orden inverso de líneas, con el comando tac (la versión corta) o con un bucle for + wc -l + sed -n (la versión larga genérica)."
youtube_id: "cyLaIef6KLE"
url: "https://www.youtube.com/watch?v=cyLaIef6KLE"
slug: "cmdchallenge-31"
published: "2024-11-23"
duration: "2:45"
recency_rank: 78
raw: "../raw/cmdchallenge-31.md"
tags: [cmdchallenge, tac, sed, for, wc, orden-inverso]
created: "2026-08-08"
updated: "2026-08-08"
---

# CmdChallenge 31

Resolución de CmdChallenge 31 (nivel ratón): imprimir las líneas del fichero reverseme.txt en el orden inverso, de modo que la última línea se imprime la primera y viceversa. Hay dos caminos: uno cortísimo y otro tedioso y largo. El corto: existe el comando tac, que es lo mismo que cat pero concatena e imprime al revés: tac reverseme.txt. La forma larga: primero la longitud del fichero (11 líneas), pero de forma genérica: length=wc -l del fichero; para quedarnos solo con el número, cut con delimitador espacio y campo 1; después un bucle for con i=length; i>0; i-- que recorra las líneas en orden inverso; dentro del bucle, sed -n para imprimir solo la línea i del fichero (sed -n suprime la impresión por defecto) y se cierra con done. Esto imprime el fichero al revés línea a línea.

## Concepts covered

- [tac: cat al revés](../concepts/tac.md)
- [Bucle for inverso con sed](../concepts/bucle-inverso-sed.md)

## Entities

- [CmdChallenge](../entities/organizations/cmdchallenge.md)

## Key moments

- **[0:00:44]** El camino corto: tac, lo mismo que cat pero imprime al revés
- **[0:01:09]** Forma larga: length=wc -l con cut para quedarse con el número
- **[0:02:04]** Bucle for invertido y sed -n para imprimir solo la línea i

## Transcript

[Raw transcript](../raw/cmdchallenge-31.md)
