---
type: "concept"
title: "El inode"
description: "Un fichero se representa con un inode: metadatos (permisos, tamaño, tiempos) y contenido (punteros a datos)."
tags: [inode, ficheros, filesystem]
videos: [03-ln-command, linux-links-most-people-get-confused-by-this-you-wont]
created: "2026-08-08"
updated: "2026-08-08"
---

# El inode

Un fichero se representa con un inode: metadatos (permisos, tamaño, tiempos) y contenido (punteros a datos).

## Related

- [Enlace duro (hard link)](./hard-link.md)
- [Enlace simbólico (soft link)](./soft-link.md)
- [Hard links](./hard-links.md)
- [Soft links (symlinks)](./soft-links.md)

## Sources

- [03 LN Command](../sources/03-ln-command.md) - "[0:00:18] Un fichero en el sistema de ficheros extendidos de Unix se representa mediante un inode, que es una estructura de datos compuesta por dos partes diferenciadas: los metadatos, que incluyen el número de inode, tamaño en bytes, permisos,..."
- [Linux Links. Most people get confused by this (you won't)](../sources/linux-links-most-people-get-confused-by-this-you-wont.md) - "[0:00:28] En Linux, el nombre del fichero no es más que una etiqueta vinculada al número del INODo, que es donde realmente residen los metadatos y la ubicación de sus datos en disco." · "[0:01:00] El inodo contiene todos los metadatos, el tamaño, el tipo de archivo, propietario, grupo y el número de enlaces duros."
