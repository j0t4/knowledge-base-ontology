---
type: "source"
title: "CmdChallenge 30"
description: "CmdChallenge 30: imprimir la línea número 25 del fichero f.txt, con head -25 + tail -1, con sed -n '25p' o con awk 'NR==25'."
youtube_id: "99o6K8U5YfA"
url: "https://www.youtube.com/watch?v=99o6K8U5YfA"
slug: "cmdchallenge-30"
published: "2024-11-21"
duration: "2:03"
recency_rank: 80
raw: "../raw/cmdchallenge-30.md"
tags: [cmdchallenge, head, tail, sed, awk, nr]
created: "2026-08-08"
updated: "2026-08-08"
---

# CmdChallenge 30

Resolución de CmdChallenge 30 (nivel cerdo): imprimir la línea número 25 del archivo f.txt. Tres formas: (1) combinación de head y tail: head -25 del fichero devuelve las 25 primeras líneas, y con una tubería tail -1 coge solo la última, que coincide con la 25; (2) con sed: sed -n '25p' — sed por defecto imprime todas las líneas según las recorre, así que -n le indica que no lo haga, y '25p' imprime internamente la línea 25; (3) con awk: awk mantiene internamente una variable global NR (number of records) que guarda el número de la línea en la que está; le decimos que si NR==25 nos la imprima (aunque por defecto awk ya imprime la línea, se pone por claridad).

## Concepts covered

- [Línea concreta con head + tail](../concepts/head-tail-linea.md)
- [sed -n '/get/p'](../concepts/sed-n-p.md)
- [awk NR==25](../concepts/awk-nr.md)

## Entities

- [CmdChallenge](../entities/organizations/cmdchallenge.md)

## Key moments

- **[0:00:19]** head -25 + tubería + tail -1: la última de las 25 primeras es la línea 25
- **[0:00:58]** sed -n '25p': -n suprime la impresión por defecto, 25p imprime la línea 25
- **[0:01:17]** awk NR==25: la variable NR guarda el número de la línea actual

## Transcript

[Raw transcript](../raw/cmdchallenge-30.md)
