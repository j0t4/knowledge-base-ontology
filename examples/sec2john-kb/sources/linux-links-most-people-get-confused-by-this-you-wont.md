---
type: "source"
title: "Linux Links. Most people get confused by this (you won't)"
description: "La diferencia real entre hard links y soft links se entiende desde el inodo: los primeros apuntan a los datos, los segundos a una ruta."
youtube_id: "Fe2I22mv1cE"
url: "https://www.youtube.com/watch?v=Fe2I22mv1cE"
slug: "linux-links-most-people-get-confused-by-this-you-wont"
published: "2026-07-28"
duration: "12:27"
recency_rank: 2
raw: "../raw/linux-links-most-people-get-confused-by-this-you-wont.md"
tags: [filesystem, inodo, enlaces, terminal]
created: "2026-08-08"
updated: "2026-08-08"
---

# Linux Links. Most people get confused by this (you won't)

Explicación de fondo sobre enlaces en Linux partiendo del concepto de inodo: el nombre de un fichero es solo una etiqueta que apunta al inodo, donde viven los metadatos y la ubicación de los datos en disco. Un hard link es otra etiqueta al mismo inodo (mismo número de inodo, resiste el borrado, no cruza sistemas de ficheros, no enlaza directorios, ahorra espacio). Un soft link es un archivo especial cuyo contenido es una ruta (inodo distinto, puede cruzar discos y apuntar a directorios, pero se rompe si el destino desaparece). Casos prácticos: gestión de versiones con ln -sf, atajos a rutas profundas, versiones de python en /usr/bin, ahorro de espacio con hard links. Detalles finos: rutas absolutas vs relativas (enlace roto al mover), cd -P y pwd -P, cp (sigue el enlace por defecto, -P/--no-dereference lo copia), chown/chmod (-h), rm y readlink -f para borrar el destino, realpath para resolver cadenas. Los permisos de un symlink se ignoran: lo que importa son los del directorio y el destino.

## Concepts covered

- [El inode](../concepts/inode.md)
- [Hard links](../concepts/hard-links.md)
- [Soft links (symlinks)](../concepts/soft-links.md)
- [Rutas relativas vs absolutas en enlaces](../concepts/relative-vs-absolute-paths.md)

## Entities


## Key moments

- **[0:00:28]** Concepto clave: el inodo, identificador real del fichero; el nombre es solo una etiqueta
- **[0:01:36]** Hard links: mismo inodo, cambios compartidos, resisten borrado, ahorran espacio
- **[0:02:43]** Soft links: archivo especial con una ruta, pueden cruzar dispositivos, se rompen
- **[0:03:45]** Caso de uso: gestión de versiones con ln -sf
- **[0:06:54]** Cuatro detalles finos: enlaces rotos, rutas relativas vs absolutas, cd -P, cp, chmod -h, rm + readlink
- **[0:11:27]** Tabla comparativa hard vs soft link

## Transcript

[Raw transcript](../raw/linux-links-most-people-get-confused-by-this-you-wont.md)
