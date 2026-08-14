---
type: "concept"
title: "Enlace simbólico (soft link)"
description: "Apunta al path del fichero original, como un acceso directo; se rompe si el original se borra, traslada o renombra."
tags: [ln, soft-link, symlink]
videos: [03-ln-command]
created: "2026-08-08"
updated: "2026-08-08"
---

# Enlace simbólico (soft link)

Apunta al path del fichero original, como un acceso directo; se rompe si el original se borra, traslada o renombra.

## Related

- [El inode](./inode.md)
- [Enlace duro (hard link)](./hard-link.md)

## Sources

- [03 LN Command](../sources/03-ln-command.md) - "[0:01:22] Existe otro tipo de enlaces llamados simbólicos, enlace suave o soft link: el objeto apuntado no es el inode sino el identificador del fichero, para entendernos, el path al fichero original, y su funcionamiento es muy similar al acceso..." · "[0:01:37] También se pueden hacer enlaces simbólicos a directorios, pero olvídate de un enlace duro a directorios: están generalmente vetados por el sistema operativo."
