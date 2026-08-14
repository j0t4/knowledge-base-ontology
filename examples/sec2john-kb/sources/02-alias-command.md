---
type: "source"
title: "02 ALIAS Command"
description: "El comando alias, un builtin de la shell, sustituye un comando por una única palabra: se define en formato clave-valor, se lista con alias o alias -p, se salta temporalmente con backslash, y se elimina con unalias o unalias -a."
youtube_id: "uq0poe4VS7k"
url: "https://www.youtube.com/watch?v=uq0poe4VS7k"
slug: "02-alias-command"
published: "2023-08-04"
duration: "1:29"
recency_rank: 127
raw: "../raw/02-alias-command.md"
tags: [alias, builtin, shell, personalizacion]
created: "2026-08-08"
updated: "2026-08-08"
---

# 02 ALIAS Command

Resumen del comando alias: es un comando interno o builtin de la shell y sirve para sustituir un comando relativamente simple por una única palabra. Para ver un listado de los alias definidos en tu shell utiliza alias o alias -p. Para definir un alias simplemente escribe alias en formato clave-valor: el nombre igual al comando por el que será sustituido. El nombre del alias no puede contener metacaracteres especiales de la shell, sin embargo el texto del comando asignado sí. La principal utilidad del comando alias es personalizar órdenes no demasiado complejas bajo un único identificador que resulta más descriptivo, o bien nos evita escribir una orden larga a la que recurrimos con cierta frecuencia y que nos consume tiempo ejecutarla. Ejemplos de usos: contar ficheros recursivamente en un directorio, buscar un comando en el histórico, buscar un tipo de archivo entre los existentes en un directorio. Para dejar de usar un alias temporalmente usa backslash + alias: esto permite usar el comando base durante una ejecución sin tener que eliminar el alias y volver a crearlo posteriormente. unalias y el alias elimina el alias de esta sesión, y unalias -a elimina todos los alias de la lista de alias definidos. El nombre real del autor es Juan, pero su alias es sec2john.

## Concepts covered

- [El comando alias](../concepts/alias.md)
- [Eliminar alias](../concepts/unalias.md)

## Entities


## Key moments

- **[0:00:01]** alias sustituye un comando por una única palabra; se lista con alias o alias -p
- **[0:00:18]** Se define en formato clave-valor; el nombre no admite metacaracteres
- **[0:00:36]** Utilidades: contar ficheros, buscar en el histórico, buscar tipos de archivo
- **[0:01:02]** Backslash + alias para usarlo temporalmente; unalias y unalias -a para eliminarlo

## Transcript

[Raw transcript](../raw/02-alias-command.md)
