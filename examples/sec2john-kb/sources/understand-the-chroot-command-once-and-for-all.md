---
type: "source"
title: "Understand the CHROOT Command Once and For All"
description: "chroot ('change root') cambia la raíz visible de un proceso para trabajar dentro de otro sistema Linux; exige el ritual de montar los directorios /dev, /proc, /sys y /run con bindings para que los comandos funcionen sin carencias."
youtube_id: "GbbzllDqTQ4"
url: "https://www.youtube.com/watch?v=GbbzllDqTQ4"
slug: "understand-the-chroot-command-once-and-for-all"
published: "2026-03-12"
duration: "7:40"
recency_rank: 19
raw: "../raw/understand-the-chroot-command-once-and-for-all.md"
tags: [chroot, terminal, sysadmin, recuperacion, arch]
created: "2026-08-08"
updated: "2026-08-08"
---

# Understand the CHROOT Command Once and For All

Tutorial breve y práctico del comando chroot. Explica qué es: cambiar la raíz, 'a partir de ahora olvídate de que tu disco principal existe, tu nuevo universo es esta carpeta'. Demuestra por qué falla el intento simple: chroot a un directorio vacío no encuentra /bin/bash, y copiar solo el binario no basta porque bash requiere librerías del sistema. El uso real cobra sentido con otro Linux en otra partición: montar SDA3 en /mnt/arch y hacer chroot para operar dentro de Arch (pacman, etc.). El 'ritual' completo: montar con --bind los directorios /dev, /dev/pts, /proc, /sys y /run desde el sistema anfitrión para compartir dispositivos, procesos e información del kernel; versión one-liner con un for. Casos de uso reales: instalar Arch, reparar el gestor de arranque GRUB, recuperar la contraseña de root perdida. Al salir: exit y umount -R del directorio.

## Concepts covered

- [chroot](../concepts/chroot.md)
- [Dependencias dinámicas de un binario](../concepts/dependencias-dinamicas.md)
- [El ritual de bindings](../concepts/ritual-de-bindings.md)
- [Casos de uso de chroot](../concepts/casos-de-uso-chroot.md)

## Entities

- [Arch Linux](../entities/organizations/arch-linux.md)
- [mount --bind](../entities/tools/mount-bind.md)

## Key moments

- **[0:00:15]** Qué es chroot: change root, cambiar la raíz; el nuevo universo es una carpeta
- **[0:00:35]** Falla al chrootear un directorio vacío: no encuentra /bin/bash; copiar el binario no basta porque requiere librerías
- **[0:01:59]** Uso real: montar SDA3 (Arch) en /mnt/arch y chroot para trabajar dentro de ese sistema
- **[0:04:13]** Sin el ritual falla lsblk: falta el contenido de /sys; hay que llevar los bindings
- **[0:04:48]** El ritual: --bind de /dev, /dev/pts, /proc, /sys y /run; versión one-liner con for
- **[0:06:37]** Al terminar: exit y umount -R; casos reales: instalar Arch, reparar GRUB, recuperar contraseña de root

## Transcript

[Raw transcript](../raw/understand-the-chroot-command-once-and-for-all.md)
