---
type: "concept"
title: "Límites del sandboxing nativo"
description: "Unshare+chroot no es virtualización: compartes el kernel, no filtras syscalls (seccomp) y los file descriptors se heredan, así que un exploit real puede escapar."
tags: [seguridad, sandboxing, kernel]
videos: [i-detonate-a-suspicious-binary-in-a-native-linux-container]
created: "2026-08-08"
updated: "2026-08-08"
---

# Límites del sandboxing nativo

Unshare+chroot no es virtualización: compartes el kernel, no filtras syscalls (seccomp) y los file descriptors se heredan, así que un exploit real puede escapar.

## Related

- [Namespaces](./namespaces.md)
- [Cgroups (control groups)](./cgroups.md)
- [chroot](./chroot.md)
- [System calls (syscalls)](./system-calls.md)

## Sources

- [I detonate a suspicious binary in a native Linux container](../sources/i-detonate-a-suspicious-binary-in-a-native-linux-container.md) - "[0:13:04] El primero es que compartimos el mismo kernel. Esta es la diferencia fundamental entre un contenedor, como es nuestro caso, y una máquina virtual." · "[0:13:39] Docker o Podman no se limitan a usar Anser y CH root. Aplican una capa crucial llamada SEC Comp secure comput mode." · "[0:14:13] Al hacer el ch root, si la terminalfitriona tenía un descriptor de archivo abierto hacia el sistema de ficheros real del host... este descriptor hereda dentro de la jaula."
