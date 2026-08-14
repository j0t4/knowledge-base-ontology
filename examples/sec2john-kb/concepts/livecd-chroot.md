---
type: "concept"
title: "Reset desde Live CD con chroot"
description: "Arrancar una distribución desde USB/CD, montar la partición del sistema local y usar chroot para cambiar la contraseña."
tags: [chroot, livecd, recuperacion]
videos: [reset-a-password-in-linux]
created: "2026-08-08"
updated: "2026-08-08"
---

# Reset desde Live CD con chroot

Arrancar una distribución desde USB/CD, montar la partición del sistema local y usar chroot para cambiar la contraseña.

## Related

- [Reset con sudo passwd](./sudo-passwd.md)

## Sources

- [Reset a password in Linux](../sources/reset-a-password-in-linux.md) - "[0:03:43] Reiniciamos con el medio añadido, se carga la distribución en memoria, abrimos una shell, identificamos la partición del sistema Linux local con sudo fdisk -l, la montamos, y utilizamos el comando chroot para cambiar la raíz del sistema..." · "[0:04:29] Dentro del chroot ejecutamos passwd, cambiamos la contraseña de root, hacemos exit, desmontamos la partición y reiniciamos para acceder al sistema original."
