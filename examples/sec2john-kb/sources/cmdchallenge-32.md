---
type: "source"
title: "CmdChallenge 32"
description: "CmdChallenge 32: imprimir la primera instancia de cada línea duplicada sin alterar el orden, guardando las líneas ya vistas en un array de awk con una condición if y un autoincremental."
youtube_id: "knHEI7l4WVg"
url: "https://www.youtube.com/watch?v=knHEI7l4WVg"
slug: "cmdchallenge-32"
published: "2024-11-25"
duration: "2:04"
recency_rank: 77
raw: "../raw/cmdchallenge-32.md"
tags: [cmdchallenge, awk, arrays, duplicados, orden]
created: "2026-08-08"
updated: "2026-08-08"
---

# CmdChallenge 32

Resolución de CmdChallenge 32 (nivel hámster): imprimir el archivo f.txt pero solamente la primera instancia de cada línea duplicada, incluso si los duplicados no aparecen uno junto al otro; el orden importa, así que no se pueden ordenar las líneas antes de eliminar los duplicados. La forma fácil (sort + uniq) está prohibida aquí. Hay que ir recorriendo el fichero, guardando lo que vamos encontrando en un array para comparar contra él. Solución con awk: se usa una condición if creando un array llamado vistos; vistos[$1]==0 significa que la línea actual no está dentro del array, por lo tanto no está duplicada y se imprime; si la línea ya está, no se imprime. Como se procesa secuencialmente de arriba abajo, solo se imprimen las primeras instancias. Imprescindible: un autoincremental (vistos[$1]++) para agregar la línea al array, porque sin él el array queda siempre vacío.

## Concepts covered

- [Primera instancia de cada duplicado con awk](../concepts/awk-primera-instancia.md)
- [Eliminar duplicados sin ordenar](../concepts/orden-sin-sort.md)

## Entities

- [CmdChallenge](../entities/organizations/cmdchallenge.md)

## Key moments

- **[0:00:21]** sort + uniq está prohibido: hay que mantener el orden y eliminar duplicados
- **[0:00:56]** awk: array 'vistos'; si vistos[$1]==0 la línea no está duplicada y se imprime
- **[0:01:38]** El autoincremental vistos[$1]++ agrega la línea al array en cada pasada

## Transcript

[Raw transcript](../raw/cmdchallenge-32.md)
