---
type: "concept"
title: "Espacio de usuario (userspace)"
description: "Todo lo que no es kernel: procesos, programas, servicios; init es quien lo construye y lo mantiene vivo."
tags: [userspace, kernel, procesos]
videos: [init-in-linux-everything-about-the-first-process-in-the-system, the-engine-that-moves-the-world-linux-kernel-explained]
created: "2026-08-08"
updated: "2026-08-08"
---

# Espacio de usuario (userspace)

Todo lo que no es kernel: procesos, programas, servicios; init es quien lo construye y lo mantiene vivo.

## Related

- [Init (PID 1)](./init.md)
- [Kernel de Linux](./kernel-linux.md)
- [Llamadas al sistema (syscalls)](./syscalls.md)

## Sources

- [INIT in Linux: Everything about the first process in the system](../sources/init-in-linux-everything-about-the-first-process-in-the-system.md) - "[0:01:40] Todo lo que no es kernel, todo lo que son programas, procesos, servicios, todo eso vive en el espacio de usuario."
- [The engine that moves the world (Linux Kernel Explained)](../sources/the-engine-that-moves-the-world-linux-kernel-explained.md) - "[0:05:00] Esta separación entre espacio de usuario y kernel es lo que hace estable el sistema: una aplicación que falla no tumba la máquina, solo su proceso."
