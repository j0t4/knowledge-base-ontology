---
type: "source"
title: "Reset a password in Linux"
description: "Tres formas de restablecer una contraseña olvidada en Linux, de menor a mayor dificultad: con sudo passwd si existe un sudoer, desde GRUB con init=/bin/bash (requiere acceso físico), o desde un Live CD/USB con chroot."
youtube_id: "zVgcO7mmJOs"
url: "https://www.youtube.com/watch?v=zVgcO7mmJOs"
slug: "reset-a-password-in-linux"
published: "2025-01-17"
duration: "5:06"
recency_rank: 63
raw: "../raw/reset-a-password-in-linux.md"
tags: [passwd, root, sudo, grub, chroot, livecd, recuperacion]
created: "2026-08-08"
updated: "2026-08-08"
---

# Reset a password in Linux

Tutorial de restablecimiento de contraseña, usando el ejemplo de root. Contexto: en sistemas modernos (Fedora, Debian, Ubuntu) el usuario root viene deshabilitado por defecto por seguridad, delegando en sudo. Forma 1 (la más sencilla): si existe un usuario con permisos sudo — se comprueba con el comando groups (grupo sudo) o mirando /etc/group — se ejecuta sudo passwd root; aunque el sudoers pueda tener restricciones, casi siempre un sudoer podrá copiar el binario passwd y ejecutarlo en otro sitio. Forma 2: desde GRUB — requisitos: GRUB como gestor, menú abierto (no restringido por contraseña) y acceso físico (no vale por SSH). Pasos: reiniciar con acceso físico, pulsar shift para el menú de GRUB, pulsar e para editar, buscar la línea que empieza por 'linux', añadir init=/bin/bash al final, guardar con Ctrl+X o F10; tras arrancar a la shell, montar la raíz en lectura-escritura con mount -o remount,rw / y ejecutar passwd. Forma 3: Live CD o USB con otra distribución — requisitos: medio de arranque, acceso físico y acceso a la BIOS para cambiar el orden de arranque. Pasos: arrancar desde el medio, abrir una shell, identificar la partición del sistema local con sudo fdisk -l, crear un directorio, montarla, ejecutar sudo chroot al directorio montado, ejecutar passwd, salir, desmontar y reiniciar.

## Concepts covered

- [Reset con sudo passwd](../concepts/sudo-passwd.md)
- [Reset desde GRUB con init=/bin/bash](../concepts/init-bin-bash.md)
- [Reset desde Live CD con chroot](../concepts/livecd-chroot.md)

## Entities

- [GRUB](../entities/tools/grub.md)
- [sudo](../entities/tools/sudo.md)

## Key moments

- **[0:00:14]** Root deshabilitado por defecto en Fedora, Debian, Ubuntu; la seguridad delega en sudo
- **[0:00:31]** Forma 1: sudo passwd root; comprobar sudo con groups o /etc/group
- **[0:01:35]** Forma 2: GRUB — requisitos: GRUB, menú abierto y acceso físico
- **[0:02:05]** Editar entrada con init=/bin/bash, mount -o remount,rw / y passwd
- **[0:02:59]** Forma 3: Live CD/USB — fdisk -l, montar partición y chroot
- **[0:04:29]** passwd dentro del chroot, desmontar y reiniciar

## Transcript

[Raw transcript](../raw/reset-a-password-in-linux.md)
