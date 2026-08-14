---
type: "source"
title: "#! Bash 08 - Expansión aritmética $(( ... ))"
description: "La expansión aritmética $(( ... )) permite hacer operaciones matemáticas en la línea de comandos: la expresión se expande a su resultado, se puede anidar con otras expansiones y soporta suma, resta, exponentes, multiplicación, división y resto."
youtube_id: "4oA1a7O_Ijw"
url: "https://www.youtube.com/watch?v=4oA1a7O_Ijw"
slug: "bash-08-expansin-aritmtica"
published: "2024-11-07"
duration: "1:17"
recency_rank: 87
raw: "../raw/bash-08-expansin-aritmtica.md"
tags: [bash, expansion, aritmetica, calculadora]
created: "2026-08-08"
updated: "2026-08-08"
---

# #! Bash 08 - Expansión aritmética $(( ... ))

Lección sobre la expansión aritmética en bash. Escribir 2 + 3 sin más da un error porque la shell no sabe sumar así: hace falta una expansión aritmética de la shell, que se hace con un dólar y dos paréntesis: $((2 + 3)). Eso expande la expresión a 5, pero 5 no es ningún comando del sistema, por eso sigue dando error: hay que hacerle un echo o asignarlo a una variable. Se pueden anidar expresiones y otras expansiones ya vistas (sustitución de comandos, expansión de variables) dentro de la expansión aritmética original; las expansiones entre comillas dobles funcionan, pero solo las permitidas. Operadores matemáticos: sumas, restas, exponentes, multiplicaciones, divisiones y resto de una división, entre otras. Con esto se tiene una calculadora en la línea de comandos.

## Concepts covered

- [La expansión aritmética $(( ))](../concepts/expansion-aritmetica.md)
- [Anidar expansiones](../concepts/anidar-expansiones.md)

## Entities


## Key moments

- **[0:00:15]** $(( ... )): la expansión aritmética se expande al resultado de la operación
- **[0:00:37]** La expresión necesita un echo o una asignación: el resultado no es un comando
- **[0:00:57]** Anidar otras expansiones y operadores: sumas, restas, exponentes, multiplicación, división y resto

## Transcript

[Raw transcript](../raw/bash-08-expansin-aritmtica.md)
