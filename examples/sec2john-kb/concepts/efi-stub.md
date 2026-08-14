---
type: "concept"
title: "EFI Stub: el kernel como aplicación EFI"
description: "Opción de compilación que permite al kernel de Linux arrancar directamente desde el firmware UEFI, sin gestor de arranque."
tags: [efi-stub, kernel, uefi, boot]
videos: [linux-does-not-need-a-boot-manager-but-why-should-you-use-one]
created: "2026-08-08"
updated: "2026-08-08"
---

# EFI Stub: el kernel como aplicación EFI

Opción de compilación que permite al kernel de Linux arrancar directamente desde el firmware UEFI, sin gestor de arranque.

## Related

- [Gestor de arranque (bootloader)](./boot-manager.md)
- [Partición ESP (EFI System Partition)](./esp-uefi.md)

## Sources

- [Linux does NOT need a boot manager (But why should you use one?)](../sources/linux-does-not-need-a-boot-manager-but-why-should-you-use-one.md) - "[0:02:25] El kernel moderno tiene una especie de superpoder que permite ejecutarse sin gestor de arranque: se llama EFI Stub, y adopta la forma y el comportamiento de una aplicación EFI." · "[0:02:41] La placa base a través del firmware puede leer ese kernel desde la partición EFI como si fuera un gestor de arranque: sin GRUB, sin menús y sin esperas."
