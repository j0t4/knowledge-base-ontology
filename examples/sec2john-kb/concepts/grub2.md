---
type: "concept"
title: "GRUB2 (GRand Unified Bootloader)"
description: "El gestor de arranque estándar de Linux: navaja suiza que arranca casi cualquier sistema, con consola propia de rescate y configuración por capas."
tags: [grub, bootloader, boot]
videos: [grub2-gua-total, linux-does-not-need-a-boot-manager-but-why-should-you-use-one]
created: "2026-08-08"
updated: "2026-08-08"
---

# GRUB2 (GRand Unified Bootloader)

El gestor de arranque estándar de Linux: navaja suiza que arranca casi cualquier sistema, con consola propia de rescate y configuración por capas.

## Related

- [systemd-boot, el velocista](./systemd-boot.md)
- [EFI Stub: el kernel como aplicación EFI](./efi-stub.md)
- [initrd/initramfs](./initramfs.md)
- [Gestor de arranque (bootloader)](./boot-manager.md)

## Tools

- [systemd-boot](../entities/tools/systemd-boot.md)

## Sources

- [GRUB2 Guía Total](../sources/grub2-gua-total.md) - "[0:00:25] GRUB se ha convertido en el estándar de facto, el que viene por defecto en la mayoría de las distribuciones de Linux." · "[0:04:20] Nosotros no vamos a tocar nunca el grub.cfg, lo que vamos a tocar va a ser el default y los scripts que van a generar el grub.cfg."
- [Linux does NOT need a boot manager (But why should you use one?)](../sources/linux-does-not-need-a-boot-manager-but-why-should-you-use-one.md) - "[0:04:23] GRUB nació en 1995 como GRUB Legacy y GRUB 2, la versión actual, se estandarizó entre 2002 y 2005: es el más antiguo y el más probado." · "[0:05:01] GRUB es tan potente que incluye su propia consola de comandos: si el arranque falla, puedes ejecutar ls, identificar tus discos y cargar el kernel a mano."
