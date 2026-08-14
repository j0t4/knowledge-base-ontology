---
type: "source"
title: "CmdChallenge 24"
description: "CmdChallenge 24: sumar todos los números de un fichero (uno por línea), con awk '{sum+=$1} END {print sum}' (forma corta) o con un bucle while read + expansión aritmética (forma larga)."
youtube_id: "yhiSg3hdvTQ"
url: "https://www.youtube.com/watch?v=yhiSg3hdvTQ"
slug: "cmdchallenge-24"
published: "2024-10-31"
duration: "2:19"
recency_rank: 90
raw: "../raw/cmdchallenge-24.md"
tags: [cmdchallenge, awk, suma, while, expansion-aritmetica]
created: "2026-08-08"
updated: "2026-08-08"
---

# CmdChallenge 24

Resolución de CmdChallenge 24 (nivel gato): el archivo sumame.txt tiene una lista de números, uno por línea; hay que imprimir la suma total. Forma corta con awk: awk permite procesar un listado y hacer algo con lo que vas procesando; por defecto lee líneas y podemos hacer algo con lo que haya en cada una: '{sum = sum + $1}' — una variable suma que va acumulando el sumatorio según vamos procesando líneas (la línea actual se indica con $1); al terminar, el último paso es imprimir el total, con 'END {print sum}' — awk trabaja por partes entre llaves. Forma larga con un bucle while: 'while read line; do sum=$((sum + line)); done < sumame.txt' — read lee las líneas del fichero en la variable line, y con una expansión aritmética (un dólar y dos grupos de paréntesis) sumamos el acumulador más la línea actual; al finalizar el bucle se imprime el valor de la variable suma.

## Concepts covered

- [Sumar con awk](../concepts/awk-suma.md)
- [Sumar con while y expansión aritmética](../concepts/while-sum.md)

## Entities

- [CmdChallenge](../entities/organizations/cmdchallenge.md)

## Key moments

- **[0:00:19]** awk '{sum=sum+$1} END {print sum}': acumular con la variable suma y imprimir al final
- **[0:01:21]** Bucle while read line con expansión aritmética $((sum+line))

## Transcript

[Raw transcript](../raw/cmdchallenge-24.md)
