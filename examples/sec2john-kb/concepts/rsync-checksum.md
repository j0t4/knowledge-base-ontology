---
type: "concept"
title: "Check rápido vs -c checksum"
description: "Por defecto rsync compara tamaño y fecha; con -c hace un checksum archivo por archivo, más preciso pero más lento."
tags: [rsync, checksum, comparacion]
videos: [copia-de-ficheros-entre-mquinas-linux-con-rsync]
created: "2026-08-08"
updated: "2026-08-08"
---

# Check rápido vs -c checksum

Por defecto rsync compara tamaño y fecha; con -c hace un checksum archivo por archivo, más preciso pero más lento.

## Related

- [rsync](./rsync.md)

## Tools

- [rsync](../entities/tools/rsync.md)

## Sources

- [Copia de ficheros entre máquinas linux con rsync](../sources/copia-de-ficheros-entre-mquinas-linux-con-rsync.md) - "[0:02:45] rsync utiliza por defecto un check rápido: comprueba que no haya cambiado el tamaño del fichero ni la fecha de modificación; a veces esto no es suficiente, entonces podemos usar -c, que hace un checksum archivo por archivo en origen y..."
