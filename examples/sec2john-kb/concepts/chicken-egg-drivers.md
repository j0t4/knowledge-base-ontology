---
type: "concept"
title: "El problema del huevo y la gallina de los drivers"
description: "El kernel no puede leer el disco para cargar los drivers de disco porque necesita esos drivers para leer el disco."
tags: [kernel, drivers, boot]
videos: [why-the-linux-kernel-needs-a-backpack]
created: "2026-08-08"
updated: "2026-08-08"
---

# El problema del huevo y la gallina de los drivers

El kernel no puede leer el disco para cargar los drivers de disco porque necesita esos drivers para leer el disco.

## Related

- [initrd/initramfs](./initramfs.md)

## Sources

- [Why the Linux kernel needs a "backpack"](../sources/why-the-linux-kernel-needs-a-backpack.md) - "[0:00:40] El kernel necesita drivers para leer el disco, pero los drivers están en el disco: es el clásico problema del huevo y la gallina."
