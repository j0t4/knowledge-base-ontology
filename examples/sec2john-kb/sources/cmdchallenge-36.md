---
type: "source"
title: "CmdChallenge 36"
description: "CmdChallenge 36: imprimir los archivos .bin cuyo contenido difiera de base.bin, usando md5sum como discriminante de igualdad y awk para comparar hashes."
youtube_id: "W51agtME-wk"
url: "https://www.youtube.com/watch?v=W51agtME-wk"
slug: "cmdchallenge-36"
published: "2024-12-02"
duration: "1:57"
recency_rank: 73
raw: "../raw/cmdchallenge-36.md"
tags: [cmdchallenge, md5sum, awk, hash, comparacion]
created: "2026-08-08"
updated: "2026-08-08"
---

# CmdChallenge 36

Resolución de CmdChallenge 36 (nivel pavo real): imprimir todos los archivos con extensión .bin del directorio actual que son diferentes al archivo base.bin. 'Diferente' quiere decir que el contenido al menos difiera en un carácter. Para detectarlo se usa md5sum, que calcula el hash md5 de un fichero: todos los que tengan el mismo hash son exactamente el mismo contenido; a poco que difiera aunque sea un carácter, el hash ya es diferente. Solución: md5sum sobre los .bin, tubería a awk: en la primera línea (NR==1) capturamos el hash de base.bin en una variable (hash=$1, porque por defecto awk separa por espacio), y para el resto de líneas comparamos hash != $1, imprimiendo el nombre del archivo ($2) cuando difiere.

## Concepts covered

- [md5sum como discriminante de igualdad](../concepts/md5sum-discriminante.md)
- [Comparar hashes con awk](../concepts/awk-comparar-hash.md)

## Entities

- [CmdChallenge](../entities/organizations/cmdchallenge.md)

## Key moments

- **[0:00:21]** md5sum calcula el hash de un fichero; mismo hash = mismo contenido
- **[0:00:58]** awk: en NR==1 capturar el hash en una variable; comparar con el resto de líneas
- **[0:01:39]** Imprimir el nombre del archivo ($2) cuando el hash difiere

## Transcript

[Raw transcript](../raw/cmdchallenge-36.md)
