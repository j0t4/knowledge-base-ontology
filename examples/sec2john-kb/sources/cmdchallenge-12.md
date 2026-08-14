---
type: "source"
title: "CmdChallenge 12"
description: "CmdChallenge 12: eliminar todos los archivos con extensión .doc recursivamente, con find -name '*.doc' -delete, con find + xargs rm, o con rm -rf y el globstar '**/*.doc'."
youtube_id: "qbAgX-ogvbE"
url: "https://www.youtube.com/watch?v=qbAgX-ogvbE"
slug: "cmdchallenge-12"
published: "2024-09-19"
duration: "2:14"
recency_rank: 111
raw: "../raw/cmdchallenge-12.md"
tags: [cmdchallenge, find, delete, xargs, rm, globstar]
created: "2026-08-08"
updated: "2026-08-08"
---

# CmdChallenge 12

Resolución de CmdChallenge 12 (nivel lobo): hay archivos con diferentes extensiones; hay que eliminar todos los archivos con extensión .doc recursivamente en el directorio de trabajo actual. Un find directamente muestra todo el contenido: varios directorios con subdirectorios y archivos .doc que hay que eliminar. Solución 1 con find: find con -name, entre comillas dobles o simples, '*.doc': recursivamente va a encontrar todos los .doc y los va a eliminar con -delete. Solución 2 con xargs: find lista los ficheros y con xargs se usa cada una de esas salidas como el input del siguiente comando, que en este caso es rm: así puede funcionar. Solución 3 con rm: rm -rf *.doc no funciona porque no llega a todos los ficheros (no es recursivo); pero si se lee la documentación, con el globstar (doble asterisco): dos asteriscos adyacentes se usan como un único patrón que matchea con todos los archivos y cero o más directorios y subdirectorios; si está seguido de un slash, rm -rf '**/*.doc' funciona y no elimina nada más que los .doc. El autor lo ve más claro con find: rm -rf da respeto, porque si lo haces mal te cargas un directorio entero.

## Concepts covered

- [find -name '*.doc' -delete](../concepts/find-delete-doc.md)
- [find + xargs rm](../concepts/xargs-rm.md)
- [rm -rf con globstar](../concepts/globstar-doc.md)

## Entities

- [CmdChallenge](../entities/organizations/cmdchallenge.md)

## Key moments

- **[0:00:19]** find -name '*.doc' -delete: encuentra y elimina recursivamente
- **[0:00:59]** find + xargs rm: cada salida de find como input de rm
- **[0:01:16]** rm -rf '**/*.doc': el globstar matchea archivos y directorios recursivamente

## Transcript

[Raw transcript](../raw/cmdchallenge-12.md)
