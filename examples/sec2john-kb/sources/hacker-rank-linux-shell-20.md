---
type: "source"
title: "Hacker Rank Linux Shell #20"
description: "Resolver 'el entero solitario' de HackerRank en bash: leer dos líneas, construir un array ordenado numéricamente y recorrerlo de dos en dos hasta encontrar el entero sin pareja."
youtube_id: "eHxYQUIyVlM"
url: "https://www.youtube.com/watch?v=eHxYQUIyVlM"
slug: "hacker-rank-linux-shell-20"
published: "2025-06-27"
duration: "3:16"
recency_rank: 36
raw: "../raw/hacker-rank-linux-shell-20.md"
tags: [bash, hackerrank, arrays, sort, tr, ejercicio]
created: "2026-08-08"
updated: "2026-08-08"
---

# Hacker Rank Linux Shell #20

Ejercicio 20 de HackerRank Linux Shell: encontrar el entero que no tiene pareja. Se leen las dos líneas de entrada con read -r (la primera con el número de elementos no se usa). La segunda línea se convierte en un array con sustitución de comandos: echo de la variable entre comillas dobles, tubería a tr para sustituir espacios por saltos de línea, y sort -n para ordenar numéricamente — esto es clave porque al ordenar, todas las parejas quedan consecutivas. Después un for con índice desde 0 hasta ${#array[@]}, incrementando de dos en dos (i+=2), compara cada elemento con el siguiente (${array[i]} != ${array[i+1]}) y cuando no cuadran imprime el elemento. Se añade un break y el manejo del caso de la última posición, donde el acceso a i+1 daría problema; se devuelve entonces la última posición del array. Finalmente se imprime el entero solitario.

## Concepts covered

- [Arrays en bash](../concepts/array-bash.md)
- [Ordenar numéricamente con sort -n](../concepts/sort-n.md)

## Entities

- [HackerRank](../entities/organizations/hackerrank.md)

## Key moments

- **[0:00:00]** Planteamiento: el entero solitario; dos líneas de entrada
- **[0:00:33]** read -r de las dos líneas; convertir a array con echo + tr + sort -n
- **[0:01:26]** For de dos en dos: comparar ${array[i]} con ${array[i+1]}
- **[0:02:28]** Caso límite de la última posición: break y devolver la última posición

## Transcript

[Raw transcript](../raw/hacker-rank-linux-shell-20.md)
