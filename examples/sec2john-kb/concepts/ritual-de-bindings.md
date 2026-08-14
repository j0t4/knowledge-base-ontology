---
type: "concept"
title: "El ritual de bindings"
description: "Montar con --bind los directorios /dev, /dev/pts, /proc, /sys y /run del sistema anfitrión dentro del objetivo para que los comandos no fallen por carencias."
tags: [mount, bind, proc, sys]
videos: [understand-the-chroot-command-once-and-for-all]
created: "2026-08-08"
updated: "2026-08-08"
---

# El ritual de bindings

Montar con --bind los directorios /dev, /dev/pts, /proc, /sys y /run del sistema anfitrión dentro del objetivo para que los comandos no fallen por carencias.

## Related

- [chroot](./chroot.md)

## Sources

- [Understand the CHROOT Command Once and For All](../sources/understand-the-chroot-command-once-and-for-all.md) - "[0:04:48] Me tengo que llevar los siguientes directorios. Deb, porque es el lugar donde están los dispositivos mapeados. Dispositivos físicos tipo discos y USBs. Mount B o menos Mind D. el directorio dev en Devian a MNT Arch dev también devpt PTS." · "[0:05:26] También lo hacemos con el directorio proc, es donde están los procesos del sistema corriendo. Así sabemos qué programas están vivos ahora mismo. El directorio SIS, otro directorio importante del sistema en el que está la información del..."
