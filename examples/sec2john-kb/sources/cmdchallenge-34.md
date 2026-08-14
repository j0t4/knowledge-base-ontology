---
type: "source"
title: "CmdChallenge 34"
description: "CmdChallenge 34: imprimir las direcciones IP comunes a dos logs de servidor HTTP, con cat + cut + sort + uniq -d, o con un array en awk que detecta IPs repetidas."
youtube_id: "5rc3yy7cbOg"
url: "https://www.youtube.com/watch?v=5rc3yy7cbOg"
slug: "cmdchallenge-34"
published: "2024-11-28"
duration: "2:37"
recency_rank: 75
raw: "../raw/cmdchallenge-34.md"
tags: [cmdchallenge, cut, sort, uniq, awk, arrays, ips]
created: "2026-08-08"
updated: "2026-08-08"
---

# CmdChallenge 34

Resolución de CmdChallenge 34 (nivel oso panda): access_log1 y access_log2 son logs de un servidor HTTP; hay que imprimir las direcciones IP comunes a los dos archivos, una por línea. Solución 1: cat de ambos logs (concatenados), luego cut con delimitador espacio y campo 1 (la IP), luego sort para juntar los duplicados, y uniq -d que filtra las líneas contiguas que se hayan repetido. Solución 2 con awk: awk es casi en sí mismo un bucle que va procesando líneas; a cada línea le saca el primer campo (la IP, por defecto separador espacio) y lo va añadiendo a un array: al añadirlo comprueba si esa IP ya se repitió previamente — si está en el array, la imprime; hay que usar un incremento (array[$1]++) para guardar la línea dentro del array en cada pasada, porque sin ese incremento el array queda vacío.

## Concepts covered

- [uniq -d: duplicados contiguos](../concepts/uniq-d.md)
- [Detectar repeticiones con un array en awk](../concepts/awk-array-repeticiones.md)

## Entities

- [CmdChallenge](../entities/organizations/cmdchallenge.md)

## Key moments

- **[0:00:19]** cat de los dos logs; cut -d' ' -f1 para las IPs
- **[0:01:03]** sort para juntar duplicados y uniq -d para las repetidas
- **[0:01:22]** awk con array: comprobar si la IP ya se repitió e imprimirla
- **[0:02:11]** El incremento array[$1]++ es imprescindible para guardar en el array

## Transcript

[Raw transcript](../raw/cmdchallenge-34.md)
