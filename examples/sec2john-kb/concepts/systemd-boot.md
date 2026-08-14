---
type: "concept"
title: "systemd-boot, el velocista"
description: "Gestor minimalista de systemd: cada entrada es un fichero de texto plano y se limita a lanzar el kernel y quitarse de en medio."
tags: [systemd-boot, bootloader, uefi]
videos: [linux-does-not-need-a-boot-manager-but-why-should-you-use-one, systemd-boot-gua-total]
created: "2026-08-08"
updated: "2026-08-08"
---

# systemd-boot, el velocista

Gestor minimalista de systemd: cada entrada es un fichero de texto plano y se limita a lanzar el kernel y quitarse de en medio.

## Related

- [Gestor de arranque (bootloader)](./boot-manager.md)
- [GRUB2 (GRand Unified Bootloader)](./grub2.md)
- [Partición XBOOTLDR](./xbootldr.md)
- [Unified Kernel Images (UKI)](./uki.md)

## Sources

- [Linux does NOT need a boot manager (But why should you use one?)](../sources/linux-does-not-need-a-boot-manager-but-why-should-you-use-one.md) - "[0:05:37] Systemd-boot es puramente UEFI, vive como un binario muy simple en tu partición EFI y cada entrada de arranque es un fichero de texto plano: un fichero, una opción." · "[0:05:55] No intenta ser un sistema operativo previo; lo que hace es lanzar el kernel y quitarse de en medio. Solo funciona en UEFI y no lee particiones complejas."
- [Systemd-boot Guía Total](../sources/systemd-boot-gua-total.md) - "[0:03:08] System debot no es un sistema de arranque pesado, todo lo contrario. Podríamos simplificarlo diciendo que es simplemente un gestor de menús de la UEFI y es muy muy ligero." · "[0:02:34] System de Boot es un componente oficial del proyecto System D, pero originalmente era un proyecto independiente llamado Gamy Boot. En 2015 el equipo de System D lo absorbió para integrarlo completamente en su ecosistema."
