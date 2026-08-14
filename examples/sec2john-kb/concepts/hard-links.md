---
type: "concept"
title: "Hard links"
description: "Nombre adicional apuntando al mismo inodo: comparten contenido, resisten el borrado del original, no cruzan sistemas de ficheros ni enlazan directorios."
tags: [filesystem, enlaces]
videos: [linux-links-most-people-get-confused-by-this-you-wont]
created: "2026-08-08"
updated: "2026-08-08"
---

# Hard links

Nombre adicional apuntando al mismo inodo: comparten contenido, resisten el borrado del original, no cruzan sistemas de ficheros ni enlazan directorios.

## Related

- [El inode](./inode.md)
- [Soft links (symlinks)](./soft-links.md)

## Sources

- [Linux Links. Most people get confused by this (you won't)](../sources/linux-links-most-people-get-confused-by-this-you-wont.md) - "[0:02:08] si yo modifico el contenido desde cualquiera de los dos ficheros... veis que el cambio se refleja en ambos." · "[0:02:24] Los datos no se borran, no se eliminan del todo mientras tenga enlaces duros apuntando al fichero. Cuando los enlaces duros llegan a cero, entonces sí el contenido se pierde." · "[0:06:54] Esto es porque el hardlink está apuntando al inodo, no directamente ha duplicado los datos."
