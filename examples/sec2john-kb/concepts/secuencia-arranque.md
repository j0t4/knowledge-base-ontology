---
type: "concept"
title: "Secuencia de arranque completa"
description: "La cadena botón → firmware (POST) → gestor de arranque → kernel → initramfs → init → login."
tags: [arranque, boot, secuencia]
videos: [linux-boot-sequence-linux-explained, this-happens-when-you-start-linux-from-the-power-button-to-the-login]
created: "2026-08-08"
updated: "2026-08-08"
---

# Secuencia de arranque completa

La cadena botón → firmware (POST) → gestor de arranque → kernel → initramfs → init → login.

## Related

- [SysV init vs systemd](./sysvinit-vs-systemd.md)
- [initrd/initramfs](./initramfs.md)
- [El firmware: BIOS y UEFI](./firmware-bios-uefi.md)
- [Gestor de arranque (bootloader)](./boot-manager.md)
- [Kernel de Linux](./kernel-linux.md)
- [Init (PID 1)](./init.md)

## Sources

- [Linux Boot Sequence - Linux Explained](../sources/linux-boot-sequence-linux-explained.md) - "[0:00:56] Botón de encendido, BIOS/UEFI, carga del gestor de arranque, carga del kernel, carga del sistema operativo, login, fin."
- [This happens when you start Linux (from the power button to the login)](../sources/this-happens-when-you-start-linux-from-the-power-button-to-the-login.md) - "[0:00:50] El arranque de un sistema está gobernado por diferentes actores en diferentes etapas: cada uno completa su tarea, le cede el control al siguiente y nunca vuelve a tener el control."
