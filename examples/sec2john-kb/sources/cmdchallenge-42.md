---
type: "source"
title: "CmdChallenge 42"
description: "Último reto de CmdChallenge (nivel diente de león): procesar una salida de netstat con grep, awk y cut para listar los puertos IPv4 en estado LISTEN, ordenados de mayor a menor y sin duplicados."
youtube_id: "cMqyw5kRcx8"
url: "https://www.youtube.com/watch?v=cMqyw5kRcx8"
slug: "cmdchallenge-42"
published: "2024-12-20"
duration: "3:15"
recency_rank: 66
raw: "../raw/cmdchallenge-42.md"
tags: [cmdchallenge, netstat, grep, awk, cut, sort, puertos]
created: "2026-08-08"
updated: "2026-08-08"
---

# CmdChallenge 42

Resolución de CmdChallenge 42, el último de la serie. En el directorio hay un fichero netstat.out con una salida de netstat; hay que imprimir todos los puertos de IPs versión 4 que estén escuchando, ordenados del más alto al más bajo. Solución con tuberías: grep 'tcp ' (distinguir tcp de tcp6), luego grep -E 'LISTEN$' (expresiones regulares extendidas, palabra LISTEN y final de línea); con awk imprimir la columna 4 (Local Address); luego cut -d: -f2 para extraer el puerto; y finalmente sort -u (únicos) -n (numérico) -r (revertido) para ordenar de mayor a menor. Solución alternativa más elaborada con un solo awk: con separador espacio, filtrar que la columna 6 contenga LISTEN y la columna 1 sea exactamente tcp, e imprimir la columna 4; luego grep -oE ':[0-9]+$' para extraer el puerto al final de línea; y sort -ur -n. Con esto se completan los 42 ejercicios del command challenge.

## Concepts covered

- [Parsear salida de netstat](../concepts/parsear-netstat.md)
- [sort -u -n -r](../concepts/sort-unico.md)

## Entities

- [CmdChallenge](../entities/organizations/cmdchallenge.md)

## Key moments

- **[0:00:22]** Ver el fichero netstat.out: salida de netstat; objetivo: puertos IPv4 en LISTEN
- **[0:00:41]** grep 'tcp ' para distinguir de tcp6; grep -E 'LISTEN$'
- **[0:01:07]** awk columna 4 y cut -d: -f2 para el puerto
- **[0:01:47]** sort -u -n -r: únicos, numérico, de mayor a menor
- **[0:02:09]** Alternativa con un solo awk y grep -oE ':[0-9]+$'

## Transcript

[Raw transcript](../raw/cmdchallenge-42.md)
