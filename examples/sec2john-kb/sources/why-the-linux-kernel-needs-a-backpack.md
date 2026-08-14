---
type: "source"
title: "Why the Linux kernel needs a \"backpack\""
description: "El kernel arranca en memoria pero no sabe leer el disco donde vive su sistema raíz: necesita una mochila, el initramfs, un entorno temporal con los drivers y herramientas para montar el sistema real."
youtube_id: "FriScK6b8y0"
url: "https://www.youtube.com/watch?v=FriScK6b8y0"
slug: "why-the-linux-kernel-needs-a-backpack"
published: "2026-02-13"
duration: "12:00"
recency_rank: 24
raw: "../raw/why-the-linux-kernel-needs-a-backpack.md"
tags: [kernel, initramfs, initrd, arranque, drivers, boot]
created: "2026-08-08"
updated: "2026-08-08"
---

# Why the Linux kernel needs a "backpack"

El problema: cuando el kernel empieza a ejecutarse, ya está en RAM pero aún no puede acceder a su sistema de ficheros raíz, porque los drivers de disco y de controladoras (SATA, NVMe, USB, RAID) no están cargados, y no puede leer el disco para cargarlos desde ahí: es un problema del huevo y la gallina. La solución: el initramfs (initrd), un pequeño sistema de archivos en memoria que el gestor de arranque carga junto al kernel, con los drivers y utilidades imprescindibles (mount, mdadm, cryptsetup). El kernel monta esa mochila como raíz temporal, carga los drivers que encuentra dentro, detecta el disco real, localiza la partición raíz, la monta en / y pasa el control al init del sistema real, descartando el initramfs. Se demuestra con un comando lsinitramfs o zcat del initrd viendo las carpetas con drivers. Por qué no compilar los drivers dentro del kernel: el kernel se vuelve enorme y cualquier cambio de hardware obliga a recompilarlo; el initramfs es genérico y se adapta a la máquina.

## Concepts covered

- [initrd/initramfs](../concepts/initramfs.md)
- [El problema del huevo y la gallina de los drivers](../concepts/chicken-egg-drivers.md)
- [Montaje de la raíz real (switch_root)](../concepts/montar-raiz.md)

## Entities

- [BusyBox](../entities/tools/busybox.md)

## Key moments

- **[0:00:15]** El kernel arranca en RAM pero no sabe leer el disco: el problema del huevo y la gallina
- **[0:01:30]** Por qué no compilar todos los drivers dentro del kernel
- **[0:02:50]** Qué es el initramfs: un sistema de archivos mínimo en memoria
- **[0:04:10]** Cómo funciona: el kernel monta el initramfs, carga drivers y monta la raíz real
- **[0:06:00]** Ver el contenido del initrd con lsinitramfs / unmkinitramfs
- **[0:08:40]** initramfs como puente: usa y tira, desaparece tras entregar el control al sistema real

## Transcript

[Raw transcript](../raw/why-the-linux-kernel-needs-a-backpack.md)
