---
type: "concept"
title: "Reset desde GRUB con init=/bin/bash"
description: "Arrancar a una shell editando la entrada del kernel en GRUB y montar la raíz en rw para ejecutar passwd."
tags: [grub, init, bash, recuperacion]
videos: [reset-a-password-in-linux, reset-de-la-contrasea-de-root-linux-explained]
created: "2026-08-08"
updated: "2026-08-08"
---

# Reset desde GRUB con init=/bin/bash

Arrancar a una shell editando la entrada del kernel en GRUB y montar la raíz en rw para ejecutar passwd.

## Related

- [Reset con sudo passwd](./sudo-passwd.md)
- [chroot](./chroot.md)
- [sudo passwd root](./sudo-passwd-root.md)

## Sources

- [Reset a password in Linux](../sources/reset-a-password-in-linux.md) - "[0:01:35] Para que esto funcione se deben dar unos requisitos: que GRUB sea tu gestor de arranque, que el acceso al menú esté abierto, y no menos importante, el acceso físico al sistema: no vas a poder realizar este método a través de una shell..." · "[0:02:05] Pulsamos shift para acceder al menú de GRUB, pulsamos la tecla e para editar, buscamos la línea que comienza con linux y al final añadimos init=/bin/bash; tras guardar se accede a una shell, montamos en modo lectura y escritura la raíz..."
- [Reset de la contraseña de root - Linux Explained](../sources/reset-de-la-contrasea-de-root-linux-explained.md) - "[0:01:22] GRUB, no le pases el control al kernel todavía: pulso e para editar tu menú, agrego init=/bin/bash y guardamos una shell." · "[0:01:48] Ahora tengo que montar el sistema de ficheros como lectura y escritura: ejecutamos mount -o remount,rw / y le ponemos contraseña a root con passwd."
