---
type: "source"
title: "Reset de la contraseña de root - Linux Explained"
description: "Sketch que explica las tres vías para resetear la contraseña de root: desde GRUB con init=/bin/bash, desde un Live CD con chroot, y la más simple, sudo passwd root desde una sesión con permisos sudo."
youtube_id: "NF0JNikTJWc"
url: "https://www.youtube.com/watch?v=NF0JNikTJWc"
slug: "reset-de-la-contrasea-de-root-linux-explained"
published: "2025-04-07"
duration: "4:21"
recency_rank: 38
raw: "../raw/reset-de-la-contrasea-de-root-linux-explained.md"
tags: [root, passwd, grub, chroot, livecd, sudo, recuperacion]
created: "2026-08-08"
updated: "2026-08-08"
---

# Reset de la contraseña de root - Linux Explained

En clave de humor (diálogo entre Ruth, user, gru y root): Ruth ha perdido la contraseña de root. Vías para recuperarla: (1) Desde GRUB: reiniciar, pulsar e para editar la entrada, añadir init=/bin/bash a la línea del kernel, arrancar a una shell, montar el sistema de ficheros como lectura-escritura (mount -o remount,rw /) y ejecutar passwd para fijar la nueva contraseña. (2) Desde un Live CD: arrancar el CD, localizar la partición del sistema, crear un directorio, montarla, hacer chroot al sistema local y ejecutar passwd. (3) La vía trivial que resuelve el sketch: si tienes permisos sudo, sudo passwd root desde la terminal; cualquier sudoer puede cambiar la contraseña de root — hay restricciones que se pueden imponer, pero no es trivial y limitar comandos suele llevar a retirar sudo a todo el mundo.

## Concepts covered

- [Reset desde GRUB con init=/bin/bash](../concepts/init-bin-bash.md)
- [chroot](../concepts/chroot.md)
- [sudo passwd root](../concepts/sudo-passwd-root.md)

## Entities

- [GRUB](../entities/tools/grub.md)
- [sudo](../entities/tools/sudo.md)

## Key moments

- **[0:00:45]** Ruth accede por SSH con certificado pero no recuerda la contraseña; user tiene sudo
- **[0:01:22]** Vía 1: desde GRUB, editar la entrada con init=/bin/bash y passwd
- **[0:02:39]** Vía 2: Live CD, montar la partición del sistema y chroot
- **[0:03:42]** Vía 3 (la sencilla): sudo passwd root; los sudoers pueden cambiar la contraseña de root

## Transcript

[Raw transcript](../raw/reset-de-la-contrasea-de-root-linux-explained.md)
