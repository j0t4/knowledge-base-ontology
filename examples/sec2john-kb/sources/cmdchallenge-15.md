---
type: "source"
title: "CmdChallenge 15"
description: "CmdChallenge 15: imprimir las rutas relativas de cada archivo que empieza con access.log; con un ls se resuelve directamente (el autor cree que es un error del challenge) o con find -name 'access.log*' -printf '%p\\n'."
youtube_id: "P8myyeuIGxA"
url: "https://www.youtube.com/watch?v=P8myyeuIGxA"
slug: "cmdchallenge-15"
published: "2024-10-01"
duration: "1:39"
recency_rank: 105
raw: "../raw/cmdchallenge-15.md"
tags: [cmdchallenge, find, printf, paths, ls]
created: "2026-08-08"
updated: "2026-08-08"
---

# CmdChallenge 15

Resolución de CmdChallenge 15 (nivel saltamontes): imprimir las rutas relativas de cada archivo que empieza con access.log en el directorio actual. El autor cree que hay un error en CmdChallenge porque con un ls directamente se consigue el ejercicio: ese comando ya se usó para resolver el número 3, así que no tiene mucho sentido. Para darle un poco más de chicha al ejercicio se crea una estructura con más directorios. Los archivos que hay que imprimir son los que empiezan por access.log: con un find en el directorio actual con -name le indicamos que solamente los archivos que empiecen por access.log son los que nos interesan; pero evidentemente hay que devolverlos sin el punto barra inicial. Lo que se le indica es que imprima con un -printf, otro operando de find, en el que el tanto por ciento p es el path desde el directorio en el que estamos, y se le añade un salto de línea al final.

## Concepts covered

- [find -printf '%p' para rutas relativas](../concepts/find-printf-p.md)
- [El ls directo y el error del challenge](../concepts/ls-directo.md)

## Entities

- [CmdChallenge](../entities/organizations/cmdchallenge.md)

## Key moments

- **[0:00:43]** find -name 'access.log*' para los ficheros que empiecen por access.log
- **[0:01:02]** -printf '%p\n': el path relativo sin el punto barra inicial
- **[0:01:33]** Un ls directo ya resolvía el ejercicio: el autor sospecha de un error del challenge

## Transcript

[Raw transcript](../raw/cmdchallenge-15.md)
