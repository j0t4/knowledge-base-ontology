---
type: "concept"
title: "Enlace duro (hard link)"
description: "Apunta al mismo inode; rm no elimina el fichero hasta que se borran todas las referencias."
tags: [ln, hard-link, inode]
videos: [03-ln-command]
created: "2026-08-08"
updated: "2026-08-08"
---

# Enlace duro (hard link)

Apunta al mismo inode; rm no elimina el fichero hasta que se borran todas las referencias.

## Related

- [El inode](./inode.md)
- [Enlace simbólico (soft link)](./soft-link.md)

## Sources

- [03 LN Command](../sources/03-ln-command.md) - "[0:00:32] En su forma básica, el comando ln crea un enlace con el nombre pasado por parámetro que apunta al mismo inode: cualquier acceso o modificación efectuado a través de uno u otro identificador alterará los datos del mismo inode, tanto..." · "[0:01:03] Eliminar mediante rm cualquiera de estos identificadores, incluido el original, no elimina el fichero, ya que este sigue referenciado; cuando se eliminen todas las referencias, el contenido queda huérfano y abandonado, donde acabará..."
