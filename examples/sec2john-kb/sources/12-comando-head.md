---
type: "source"
title: "12: Comando HEAD"
description: "El comando head imprime las 10 primeras líneas por defecto; -n indica el número de líneas (con signo menos, todas menos las n últimas), -c los primeros bytes, -q suprime cabeceras, -v las muestra siempre y -z trata entradas delimitadas por bytes null."
youtube_id: "pfGbSjpwjv8"
url: "https://www.youtube.com/watch?v=pfGbSjpwjv8"
slug: "12-comando-head"
published: "2024-10-13"
duration: "1:42"
recency_rank: 98
raw: "../raw/12-comando-head.md"
tags: [head, lineas, bytes, cabeceras, coreutils]
created: "2026-08-08"
updated: "2026-08-08"
---

# 12: Comando HEAD

Resumen del comando head: imprime las 10 primeras líneas por defecto del fichero pasado por parámetro. Si se provee de más de un fichero, head añade el delimitador que se ve en pantalla, uno detrás de otro. -n indica el número de líneas que se desea extraer; ese número puede tener un símbolo menos por delante, lo que significa que se extraigan todas las líneas menos las n últimas. -c con un número indica que se extraigan los n primeros bytes del fichero; con un menos delante, imprimir todos los bytes del fichero excepto los n últimos. Ojo: por norma general un carácter ocupará un byte, pero existen caracteres que ocupan más de un byte en el entorno Unix. -q, --quiet o --silent hace que nunca se impriman las cabeceras de los archivos dados como parámetro: útil para recuperar las n primeras líneas de los ficheros y unirlas todas en una única salida sin ruido. -v o --verbose es la salida contraria: siempre indica el nombre del fichero. -z o --zero-terminated trata una entrada que no venga delimitada por saltos de línea sino por bytes null. Existe otro comando análogo, tail, que se verá más adelante.

## Concepts covered

- [El comando head](../concepts/head.md)
- [Cabeceras y opciones de head](../concepts/head-cabeceras.md)

## Entities

- [head](../entities/tools/head.md)

## Key moments

- **[0:00:00]** head imprime las 10 primeras líneas por defecto; -n indica el número de líneas
- **[0:00:20]** Con menos delante de -n: todas las líneas menos las n últimas; -c para bytes
- **[0:00:37]** Un carácter puede ocupar más de un byte en Unix
- **[0:01:01]** -q suprime cabeceras; -v las muestra siempre; -z entradas con bytes null

## Transcript

[Raw transcript](../raw/12-comando-head.md)
