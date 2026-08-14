---
type: "source"
title: "09: MKDIR/RMDIR Command"
description: "mkdir crea directorios (con -p para los intermedios y -m para el modo); rmdir elimina directorios vacíos (con -p, --ignore-fail-on-non-empty y -v), y para los no vacíos existe rm -rf."
youtube_id: "NMxP0WMwx8M"
url: "https://www.youtube.com/watch?v=NMxP0WMwx8M"
slug: "09-mkdirrmdir-command"
published: "2024-09-22"
duration: "2:05"
recency_rank: 110
raw: "../raw/09-mkdirrmdir-command.md"
tags: [mkdir, rmdir, directorios, permisos, borrado]
created: "2026-08-08"
updated: "2026-08-08"
---

# 09: MKDIR/RMDIR Command

Resumen de los comandos mkdir y rmdir. mkdir crea directorios si no existen: si le pasamos una lista de argumentos, los tomará como el nombre de cada directorio y los creará en el directorio actual. No existen restricciones sobre caracteres que se pueden utilizar en el nombre del directorio excepto la barra o slash, ya que marca la raíz, o el carácter nulo; no obstante se recomienda no usar los caracteres especiales de la shell, que se pueden incluir con el escape o la contrabarra, para evitar problemas si se opera sobre ellos más tarde. -p crea los directorios intermedios o padres necesarios si estos no existen: opción muy útil para no tener que crear cada nivel por separado. -m incluye el modo o la máscara de permisos del directorio nuevo, muy similar al comando chmod. rmdir es la operación contraria: elimina directorios vacíos. Con -p elimina directorios padre intermedios siempre que sean directorios vacíos; si alguno no estuviera vacío, rmdir devuelve un error y termina la ejecución. La opción --ignore-fail-on-non-empty permite borrar todos los directorios que cumplan la condición: para este directorio borrará todos los subdirectorios vacíos pero dejará en su sitio los no vacíos; es como podar las ramas de un árbol. -v, tanto en mkdir como en rmdir, devuelve una salida verbose o explicada de lo que el comando va haciendo. Hay otras opciones más potentes para eliminar directorios no vacíos, como rm -rf, que se verán más adelante.

## Concepts covered

- [El comando mkdir](../concepts/mkdir.md)
- [El comando rmdir](../concepts/rmdir.md)

## Entities

- [mkdir](../entities/tools/mkdir.md)

## Key moments

- **[0:00:19]** mkdir crea directorios; sin restricciones de caracteres salvo la barra o el carácter nulo
- **[0:00:35]** -p crea los directorios intermedios; -m el modo o máscara de permisos
- **[0:00:52]** rmdir elimina directorios vacíos; -p padres intermedios; --ignore-fail-on-non-empty poda
- **[0:01:43]** -v verbose en ambos; para no vacíos, rm -rf

## Transcript

[Raw transcript](../raw/09-mkdirrmdir-command.md)
