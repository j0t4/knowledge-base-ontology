---
type: "source"
title: "CmdChallenge 4"
description: "CmdChallenge 4: imprimir los contenidos de access.log, con cat (la forma natural), con head/tail (el fichero tiene 10 líneas), con grep '.', con awk, con sed -n '.*p', o con more/less."
youtube_id: "lXAI3TKm4LQ"
url: "https://www.youtube.com/watch?v=lXAI3TKm4LQ"
slug: "cmdchallenge-4"
published: "2023-09-04"
duration: "2:28"
recency_rank: 122
raw: "../raw/cmdchallenge-4.md"
tags: [cmdchallenge, cat, head, tail, grep, awk, sed, more]
created: "2026-08-08"
updated: "2026-08-08"
---

# CmdChallenge 4

Resolución de CmdChallenge 4 (nivel hormiga): hay un archivo llamado access.log en el directorio actual, hay que imprimir los contenidos. Opción 1: cat — concatena ficheros; en este caso solo hay uno y su salida por defecto es la salida estándar, con lo cual vale. Opción 2: head o tail — ambos imprimen por pantalla las 10 primeras líneas (head) o las 10 últimas (tail); con head access.log lo imprime porque el archivo tiene 10 líneas exactamente; si el fichero tuviera más líneas, habría que usar -n con el número de líneas que quieras. Opción 3: grep, un procesador de patrones muy conocido que vuelca el resultado por la salida estándar: grep con el comodín punto procesa cada línea del texto y si contiene al menos un carácter, cosa que es correcta, la imprime. Opción 4: awk, un procesador que también trabaja hacia la salida estándar: de esta forma tan sencilla lo que decimos es que imprima la línea, indicamos access.log, y en principio imprime las líneas. Opción 5: sed con comillas simples: indicamos el separador, el punto representa cualquier carácter, y todo lo que coincida se va a imprimir; una cosa importante es añadir -n, porque por defecto sed siempre devuelve la salida que va procesando a la salida estándar y no queremos que devuelva las líneas más de una vez. Opción 6: more o less — less no funciona porque CmdChallenge no debe tenerlo instalado; more sí, pero añade una cabecera por delante; se puede combinar more con tail, sabiendo que tail devuelve las 10 últimas líneas y justo son 10 las que queremos.

## Concepts covered

- [cat para imprimir contenidos](../concepts/cat-contenidos.md)
- [head y tail con 10 líneas](../concepts/head-tail-10.md)
- [grep con el comodín punto](../concepts/grep-punto.md)

## Entities

- [CmdChallenge](../entities/organizations/cmdchallenge.md)

## Key moments

- **[0:00:21]** head/tail imprimen 10 líneas; el fichero tiene exactamente 10
- **[0:00:42]** grep con el comodín: imprime cada línea con al menos un carácter
- **[0:01:17]** awk imprime la línea; sed con -n para que no duplique la salida
- **[0:01:53]** more/less: less no está instalado; more + tail funciona

## Transcript

[Raw transcript](../raw/cmdchallenge-4.md)
