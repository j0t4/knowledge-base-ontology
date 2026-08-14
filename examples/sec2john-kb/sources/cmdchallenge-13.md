---
type: "source"
title: "CmdChallenge 13"
description: "CmdChallenge 13: imprimir las líneas del archivo access.log que contienen el string get, con grep (la forma natural), con sed -n '/get/p', o con awk '/get/{print $0}'."
youtube_id: "2dPD1Qaslj4"
url: "https://www.youtube.com/watch?v=2dPD1Qaslj4"
slug: "cmdchallenge-13"
published: "2024-09-24"
duration: "1:32"
recency_rank: 109
raw: "../raw/cmdchallenge-13.md"
tags: [cmdchallenge, grep, sed, awk, patrones]
created: "2026-08-08"
updated: "2026-08-08"
---

# CmdChallenge 13

Resolución de CmdChallenge 13 (nivel avispa): hay un archivo llamado access.log en el directorio actual de trabajo; hay que imprimir todas las líneas de este archivo que contienen la palabra o el string get. Forma 1: siempre que hablemos de patrones en un fichero tenemos que pensar en grep, un comando que se utiliza en el día a día y que hay que dominar casi a la perfección: grep con el patrón (la palabra o string get) y el fichero destino imprime en pantalla todas las líneas que contengan la palabra get. Forma 2 con sed: sed con el parámetro -n, para que no imprima por defecto todas las líneas ya que solo queremos las que contengan la palabra get; se le indica el patrón, que se hace de esta forma, y se le dice que lo imprima — sintaxis de sed que hay que saber — y se le indica access.log. Forma 3 con awk: awk permite procesar el fichero de arriba a abajo igual que sed, solo que con una sintaxis ligeramente diferente: primero se indica el patrón que se está buscando (get) y ahora se le dice qué queremos hacer con esa línea que contiene el patrón: simplemente imprimirla por pantalla, y eso se dice con print $0; se le indica el fichero.

## Concepts covered

- [grep para patrones en ficheros](../concepts/grep-patron.md)
- [sed -n '/get/p'](../concepts/sed-n-p.md)
- [awk '/get/{print $0}'](../concepts/awk-patron.md)

## Entities

- [CmdChallenge](../entities/organizations/cmdchallenge.md)

## Key moments

- **[0:00:17]** grep get access.log: imprime todas las líneas que contienen la palabra
- **[0:00:46]** sed -n '/get/p': -n para no imprimir todo y el patrón con p
- **[0:01:03]** awk '/get/{print $0}': el patrón y la acción de imprimir

## Transcript

[Raw transcript](../raw/cmdchallenge-13.md)
