---
type: "source"
title: "#! Bash 30 - Sustitución de comandos"
description: "Todo comando simple se reduce a una asignación o a un comando con argumentos; antes de ejecutarse, el intérprete aplica todas las expansiones (incluida la sustitución de comandos), y resuelve la precedencia: alias, funciones, builtins, PATH y command_not_found_handle."
youtube_id: "mKplZVU5YUU"
url: "https://www.youtube.com/watch?v=mKplZVU5YUU"
slug: "bash-30-sustitucin-de-comandos"
published: "2025-02-01"
duration: "3:08"
recency_rank: 61
raw: "../raw/bash-30-sustitucin-de-comandos.md"
tags: [bash, sustitucion-comandos, expansion, precedencia, alias, builtins]
created: "2026-08-08"
updated: "2026-08-08"
---

# #! Bash 30 - Sustitución de comandos

Lección de bash: el intérprete reduce cualquier comando a dos casos — una asignación (algo = algo) o un comando (una palabra seguida de argumentos). Los comandos compuestos (tuberías, loops, condicionales, listas) se reducen a grupos de comandos simples, y estos a una asignación o a un comando al uso: una secuencia de palabras separadas por espacios cuya primera palabra es el nombre del comando. Antes de ejecutar, el intérprete realiza todas las expansiones posibles: en las asignaciones, a la derecha del igual se permite expansión de tilde, de parámetros, sustitución de comandos y expansión aritmética; en los comandos se aplican expansión de llaves, globbing y sustitución de procesos. Tras expandirse, la primera palabra se toma como nombre del comando. Orden de precedencia: (1) si el nombre no contiene slashes, busca en la lista de alias; (2) funciones de la shell; (3) builtins; (4) busca en cada ruta de PATH, usando una tabla hash para recordar rutas a ejecutables; si no se encuentra, ejecuta la función command_not_found_handle (si existe) o imprime error y devuelve estado 127. Si se indica la ruta completa, se ejecuta ese fichero si es ejecutable, o como script si no.

## Concepts covered

- [Comandos simples y compuestos](../concepts/comando-simple.md)
- [Sustitución de comandos](../concepts/sustitucion-comandos.md)
- [Orden de precedencia de comandos](../concepts/precedencia-comandos.md)

## Entities


## Key moments

- **[0:00:00]** El intérprete reduce todo a dos casos: asignación o comando con argumentos
- **[0:00:50]** Expansiones en asignaciones (tilde, parámetros, sustitución de comandos, aritmética) y en comandos (llaves, globbing)
- **[0:01:39]** Orden de precedencia: alias → funciones → builtins → PATH con tabla hash
- **[0:02:23]** command_not_found_handle, estado 127; rutas completas y scripts

## Transcript

[Raw transcript](../raw/bash-30-sustitucin-de-comandos.md)
