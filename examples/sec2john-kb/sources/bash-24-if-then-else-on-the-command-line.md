---
type: "source"
title: "#! Bash 24 - if-then-else on the command line"
description: "Examen práctico de condicionales if/then/else en la línea de comandos: sintaxis en una línea con puntos y coma, comparaciones con corchetes, el operador =~ para regex, y la condición ternaria con && y ||."
youtube_id: "5nnvgdxsMw8"
url: "https://www.youtube.com/watch?v=5nnvgdxsMw8"
slug: "bash-24-if-then-else-on-the-command-line"
published: "2025-01-17"
duration: "4:11"
recency_rank: 64
raw: "../raw/bash-24-if-then-else-on-the-command-line.md"
tags: [bash, if, condicionales, corchetes, ternario, regex]
created: "2026-08-08"
updated: "2026-08-08"
---

# #! Bash 24 - if-then-else on the command line

Clase-examen sobre condicionales en la línea de comandos de bash. Regla clave: en una línea, los puntos y coma sustituyen a los saltos de línea (if ...; then ...; fi). Ejercicios: (1) if x < 10 con [ $x -lt 10 ]; then echo... — cuidado con los espacios antes y después de los corchetes; (2) else para el caso contrario; (3) múltiples condiciones con elif (menor que 10 → A, menor que 50 → B, menor que 100 → C, resto → fuera de rango); (4) detectar un asterisco en un string con dobles corchetes y el operando =~ (regex), escapando el asterisco; (5) contar ficheros en /etc con $(ls /etc | wc -l) y comparar con -lt 200; (6) la condición ternaria o if-then-else one-liner: con && y ||, si la condición se cumple se ejecuta lo que sigue al &&, si no, lo que sigue al ||. Estructura del if: if [ condición ]; then ... elif [ otra condición ]; then ... else ...; fi. El fi es obligatorio al final.

## Concepts covered

- [if/then/else en una línea](../concepts/if-command-line.md)
- [Condición ternaria (&& / ||)](../concepts/condicion-ternaria.md)
- [El operando =~ para expresiones regulares](../concepts/regex-igual-virgulilla.md)

## Entities


## Key moments

- **[0:00:51]** Puntos y coma en lugar de saltos de línea; espacios en los corchetes
- **[0:01:16]** Múltiples condiciones con elif
- **[0:01:59]** Detectar un asterisco con dobles corchetes y el operando =~
- **[0:02:51]** Contar ficheros en /etc con sustitución de comandos
- **[0:03:18]** Condición ternaria con && y ||; estructura if/elif/else/fi

## Transcript

[Raw transcript](../raw/bash-24-if-then-else-on-the-command-line.md)
