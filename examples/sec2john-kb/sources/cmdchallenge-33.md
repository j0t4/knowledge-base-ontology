---
type: "source"
title: "CmdChallenge 33"
description: "CmdChallenge 33: contar los números primos únicos de una lista de 100 enteros, factorizando con la función factor y detectando los primos con awk NF==2, luego sort -u y wc -l."
youtube_id: "EzhcZRfPPdY"
url: "https://www.youtube.com/watch?v=EzhcZRfPPdY"
slug: "cmdchallenge-33"
published: "2024-11-26"
duration: "2:15"
recency_rank: 76
raw: "../raw/cmdchallenge-33.md"
tags: [cmdchallenge, factor, awk, nf, primos, sort]
created: "2026-08-08"
updated: "2026-08-08"
---

# CmdChallenge 33

Resolución de CmdChallenge 33 (nivel oso): el archivo random_numbers.txt contiene una lista de 100 números enteros aleatorios; hay que imprimir el número de números únicos primos contenidos en el fichero. En bash existe la función factor: haciéndola sobre un número nos indica los factores que componen ese número (por ejemplo 2, 3, 3, 13 es equivalente a multiplicar 2 * 3 * 3 * 13); un número primo, por ejemplo el 7, nos da un factor de sí mismo — aquí tenemos un discriminante. Solución: cat del fichero, tubería a factor, y detectar aquellos en los que no haya múltiples factores (solo él mismo) usando el espacio como discriminante: todas aquellas líneas en las que solo haya un espacio son números primos. Con awk usamos la variable especial NF (number of fields): si NF==2 (un campo para el número y otro para el único factor) imprimimos $1. Después sort -u elimina duplicados, y como piden el número de primos únicos, wc -l cuenta las líneas.

## Concepts covered

- [Detectar primos con factor](../concepts/factor-primos.md)
- [Contar únicos con sort -u y wc -l](../concepts/sort-u-wc.md)

## Entities

- [CmdChallenge](../entities/organizations/cmdchallenge.md)

## Key moments

- **[0:00:22]** La función factor descompone un número en sus factores; un primo solo se factoriza en sí mismo
- **[0:01:09]** awk NF==2: solo un espacio en la línea = número primo; print $1
- **[0:01:52]** sort -u para primos únicos y wc -l para contarlos

## Transcript

[Raw transcript](../raw/cmdchallenge-33.md)
