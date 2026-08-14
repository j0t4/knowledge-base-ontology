---
type: "concept"
title: "Soft links (symlinks)"
description: "Archivo especial cuyo contenido es una ruta hacia otro archivo o carpeta: pueden cruzar discos y apuntar a directorios, pero se rompen si el destino desaparece."
tags: [filesystem, enlaces]
videos: [linux-links-most-people-get-confused-by-this-you-wont]
created: "2026-08-08"
updated: "2026-08-08"
---

# Soft links (symlinks)

Archivo especial cuyo contenido es una ruta hacia otro archivo o carpeta: pueden cruzar discos y apuntar a directorios, pero se rompen si el destino desaparece.

## Related

- [El inode](./inode.md)
- [Hard links](./hard-links.md)
- [Rutas relativas vs absolutas en enlaces](./relative-vs-absolute-paths.md)

## Sources

- [Linux Links. Most people get confused by this (you won't)](../sources/linux-links-most-people-get-confused-by-this-you-wont.md) - "[0:02:43] Los soft links o enlaces simbólicos son distintos. Son archivos especiales cuyo contenido es simplemente una ruta hacia otro archivo o carpeta." · "[0:03:14] Otra diferencia es que los enlaces simbólicos sí que pueden cruzar, digamos, barreras de dispositivo... pero tienen un peligro. Como contienen interiormente una ruta, un fichero real, podemos perder esa ruta si manipulamos el enlace o..."
