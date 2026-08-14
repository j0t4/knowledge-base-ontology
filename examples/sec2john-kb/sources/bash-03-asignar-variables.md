---
type: "source"
title: "#! Bash 03 - Asignar Variables"
description: "Tres formas de asignar variables en bash: la asignación simple (nombre=valor, con comillas si hay espacios, sin espacios en la asignación), la aritmética con let, y la asignación del resultado de un comando con backticks o con $()."
youtube_id: "9uq0wL-AGSQ"
url: "https://www.youtube.com/watch?v=9uq0wL-AGSQ"
slug: "bash-03-asignar-variables"
published: "2024-10-04"
duration: "1:30"
recency_rank: 103
raw: "../raw/bash-03-asignar-variables.md"
tags: [bash, variables, asignacion, let, sustitucion]
created: "2026-08-08"
updated: "2026-08-08"
---

# #! Bash 03 - Asignar Variables

Lección sobre la asignación de variables en bash. Una variable es un lugar en el que almacenas un valor, una caja; pero es mejor pensar que es una flecha: declaras tu flecha, la llamas caja, y le asignas un valor; cuando la apuntas a otro valor, el anterior queda sin apuntar. Para obtener el valor al que apunta la flecha en un momento determinado tienes que utilizar el símbolo de dólar. Hay tres formas de asignar una variable: (1) la asignación simple o directa: un número o un string; si tiene espacios es necesario usar comillas, porque si no no funciona; se usa un nombre arbitrario, un símbolo igual y el valor a asignar; ojo: no se permiten espacios en la asignación. (2) Si trabajamos con valores numéricos y expresiones aritméticas, se usa let, un comando propio de la shell. (3) Asignar el resultado de un comando de bash, de dos formas: usando backticks (la comilla simple para atrás) o una versión más novedosa usando el símbolo de dólar y el comando entre paréntesis.

## Concepts covered

- [Asignación simple](../concepts/asignacion-simple.md)
- [Asignación con let](../concepts/asignacion-let.md)
- [Asignar el resultado de un comando](../concepts/asignacion-comando.md)

## Entities


## Key moments

- **[0:00:31]** La variable es una flecha; para obtener el valor se usa el símbolo de dólar
- **[0:00:47]** Forma 1: asignación simple, con comillas si hay espacios y sin espacios en la asignación
- **[0:01:05]** Forma 2: let para valores numéricos y expresiones aritméticas
- **[0:01:19]** Forma 3: resultado de un comando con backticks o con $()

## Transcript

[Raw transcript](../raw/bash-03-asignar-variables.md)
