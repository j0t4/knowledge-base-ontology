---
type: "concept"
title: "chroot"
description: "Cambia la raíz del sistema de ficheros de un proceso: crea la ilusión de un sistema Linux completo dentro de un directorio controlado."
tags: [filesystem, aislamiento]
videos: [i-detonate-a-suspicious-binary-in-a-native-linux-container, reset-de-la-contrasea-de-root-linux-explained, understand-the-chroot-command-once-and-for-all]
created: "2026-08-08"
updated: "2026-08-08"
---

# chroot

Cambia la raíz del sistema de ficheros de un proceso: crea la ilusión de un sistema Linux completo dentro de un directorio controlado.

## Related

- [Namespaces](./namespaces.md)
- [Límites del sandboxing nativo](./linux-sandboxing-limits.md)
- [Reset desde GRUB con init=/bin/bash](./init-bin-bash.md)
- [El ritual de bindings](./ritual-de-bindings.md)
- [Dependencias dinámicas de un binario](./dependencias-dinamicas.md)

## Sources

- [I detonate a suspicious binary in a native Linux container](../sources/i-detonate-a-suspicious-binary-in-a-native-linux-container.md) - "[0:01:53] vamos a indicarle que TMP jaula va a ser la raíz del sistema ficticio. Para eso utilizaremos el comando ch root." · "[0:03:24] vamos a descargar una imagen de Alpine Linux. Es una especie de ruta FS que es simplemente una caja de herramientas prefabricada... una CEL, una BIN SH, un LS, un CP, comandos mínimos que ocupan solo 5 megas."
- [Reset de la contraseña de root - Linux Explained](../sources/reset-de-la-contrasea-de-root-linux-explained.md) - "[0:03:01] Abrimos un ls para localizar la partición de nuestro sistema local, creamos un directorio y lo montamos en él, y ahora usamos chroot para indicar que el nuevo directorio raíz es el sistema local, no el del Live CD."
- [Understand the CHROOT Command Once and For All](../sources/understand-the-chroot-command-once-and-for-all.md) - "[0:00:29] Chi root viene de change root, cambiar la raíz. Es como si le dijeras a tu ordenador, 'A partir de ahora, olvídate de que tu disco principal existe. Tu nuevo universo es esta carpeta.'" · "[0:03:08] En resumidas cuentas, tengo que hacer un ch root. Podemos hacerlo así directamente. C root mnt arch. No hace falta que le especifique el tipo de cell porque me lo va a hacer por defecto."
