---
type: "concept"
title: "Opciones de seguridad de rm"
description: "--one-file-system limita el borrado recursivo al sistema de ficheros actual; --preserve-root protege la raíz."
tags: [rm, seguridad, raiz]
videos: [13-comando-rm]
created: "2026-08-08"
updated: "2026-08-08"
---

# Opciones de seguridad de rm

--one-file-system limita el borrado recursivo al sistema de ficheros actual; --preserve-root protege la raíz.

## Related

- [El comando rm](./rm.md)

## Tools

- [rm](../entities/tools/rm.md)

## Sources

- [13: Comando RM](../sources/13-comando-rm.md) - "[0:01:20] --one-file-system en un borrado recursivo no eliminará aquellos directorios que se encuentren en un sistema de ficheros diferente desde el cual se está ejecutando rm: esto es interesante para evitar borrar por descuido ficheros que..." · "[0:01:38] --preserve-root falla con cualquier intento de eliminar el directorio raíz, que está especialmente protegido; --no-preserve-root es la operación contraria, es super destructivo: no trata de especiar el directorio raíz, yo no lo voy a..."
