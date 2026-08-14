---
type: "concept"
title: "Reset con sudo passwd"
description: "La vía más simple: un usuario con permisos sudo cambia la contraseña de root con sudo passwd root."
tags: [sudo, passwd, root]
videos: [reset-a-password-in-linux]
created: "2026-08-08"
updated: "2026-08-08"
---

# Reset con sudo passwd

La vía más simple: un usuario con permisos sudo cambia la contraseña de root con sudo passwd root.

## Related

- [Reset desde GRUB con init=/bin/bash](./init-bin-bash.md)
- [Reset desde Live CD con chroot](./livecd-chroot.md)

## Sources

- [Reset a password in Linux](../sources/reset-a-password-in-linux.md) - "[0:00:31] Si existe algún usuario que tenga permisos de sudo en el sistema, tan sencillo será utilizar su cuenta para resetear o cambiar la contraseña de root: ejecutamos sudo passwd root." · "[0:01:04] Puede haber restricciones en la configuración del sudoers, sin embargo, siempre o casi siempre un usuario sudoer va a poder copiarse el binario passwd y llevárselo a un sitio donde pueda ejecutarlo."
