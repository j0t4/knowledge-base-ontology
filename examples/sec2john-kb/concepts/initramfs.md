---
type: "concept"
title: "initrd/initramfs"
description: "Sistema de ficheros temporal montado como raíz para cargar drivers mínimos hasta que el kernel tiene su espacio raíz."
tags: [initramfs, initrd, drivers]
videos: [linux-boot-sequence-linux-explained, why-the-linux-kernel-needs-a-backpack]
created: "2026-08-08"
updated: "2026-08-08"
---

# initrd/initramfs

Sistema de ficheros temporal montado como raíz para cargar drivers mínimos hasta que el kernel tiene su espacio raíz.

## Related

- [Secuencia de arranque completa](./secuencia-arranque.md)
- [Kernel de Linux](./kernel-linux.md)
- [Gestor de arranque (bootloader)](./boot-manager.md)

## Sources

- [Linux Boot Sequence - Linux Explained](../sources/linux-boot-sequence-linux-explained.md) - "[0:02:44] Justo después del kernel me cargan a mí, el initrd, el initramfs: soy un sistema de ficheros temporal montado como un directorio raíz desde el que se pueden correr programas y cargar un número mínimo de drivers precompilados; el kernel..."
- [Why the Linux kernel needs a "backpack"](../sources/why-the-linux-kernel-needs-a-backpack.md) - "[0:02:50] El initramfs es un sistema de ficheros mínimo que se carga en memoria, una mochila con los drivers y herramientas que el kernel necesita para poder llegar a su sistema real." · "[0:06:15] Con lsinitramfs podemos ver dentro de esa mochila: hay carpetas de drivers, herramientas de montaje, y todo lo necesario para levantar el sistema."
