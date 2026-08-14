---
type: "concept"
title: "Montaje de la raíz real (switch_root)"
description: "La última tarea del initramfs: localizar la partición raíz, montarla en / y entregar el control al init del sistema real."
tags: [initramfs, mount, rootfs]
videos: [why-the-linux-kernel-needs-a-backpack]
created: "2026-08-08"
updated: "2026-08-08"
---

# Montaje de la raíz real (switch_root)

La última tarea del initramfs: localizar la partición raíz, montarla en / y entregar el control al init del sistema real.

## Related

- [initrd/initramfs](./initramfs.md)
- [Init (PID 1)](./init.md)

## Sources

- [Why the Linux kernel needs a "backpack"](../sources/why-the-linux-kernel-needs-a-backpack.md) - "[0:05:20] Cuando el initramfs ya ha montado la partición raíz real, pasa el control al init del sistema, y la mochila ya no hace falta: se descarta."
