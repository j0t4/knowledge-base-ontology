---
type: "source"
title: "#! Bash 06 - Expansión de la Shell"
description: "La expansión de llaves genera valores de la nada antes de ejecutar el comando: strings arbitrarios, llaves anidadas, rangos numéricos con incremento, rangos de letras; sirve para crear directorios con mkdir o acortar comandos como mv."
youtube_id: "DAbuTsT2eQw"
url: "https://www.youtube.com/watch?v=DAbuTsT2eQw"
slug: "bash-06-expansin-de-la-shell"
published: "2024-10-25"
duration: "2:48"
recency_rank: 92
raw: "../raw/bash-06-expansin-de-la-shell.md"
tags: [bash, expansion, llaves, rangos, mkdir, mv]
created: "2026-08-08"
updated: "2026-08-08"
---

# #! Bash 06 - Expansión de la Shell

Lección sobre la expansión de la shell, y en concreto la expansión de llaves. El gran intérprete de comandos coge la orden, la fragmenta y la ejecuta; existen órdenes especiales que crean o generan valores de la nada: son las expansiones de la shell. En bash se pueden generar strings arbitrarios utilizando las llaves: en el ejemplo se crean nombres de mujeres que empiezan por L y acaban por a. Las llaves se pueden anidar generando subexpansiones; también funcionan con rangos numéricos o secuencias (del 1 al 100), se puede indicar el incremento para dar saltos (números pares del 0 al 100) y funcionan para rangos de letras siguiendo el orden alfabético, minúsculas o mayúsculas. Usos: crear varios directorios con un único comando mkdir, o acortar un comando que tiene un origen y un destino (mover un fichero de temp a temp2): la shell primero expande todo lo necesario y después ya ejecuta el comando.

## Concepts covered

- [Expansión de llaves](../concepts/expansion-llaves.md)
- [Usos de la expansión de llaves](../concepts/expansion-aplicaciones.md)

## Entities


## Key moments

- **[0:00:37]** Las expansiones de la shell crean valores de la nada
- **[0:00:57]** Expansión de llaves: strings arbitrarios, llaves anidadas
- **[0:01:14]** Rangos numéricos con incremento y rangos de letras
- **[0:01:32]** Usos: mkdir de varios directorios y mv acortado con llaves
- **[0:01:51]** La shell expande todo lo necesario y después ejecuta el comando

## Transcript

[Raw transcript](../raw/bash-06-expansin-de-la-shell.md)
