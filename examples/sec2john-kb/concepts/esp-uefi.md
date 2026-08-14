---
type: "concept"
title: "Partición ESP (EFI System Partition)"
description: "Partición pequeña tipo FAT32 donde el firmware UEFI busca y ejecuta los binarios .efi de los sistemas instalados."
tags: [uefi, particion, boot]
videos: [grub2-gua-total]
created: "2026-08-08"
updated: "2026-08-08"
---

# Partición ESP (EFI System Partition)

Partición pequeña tipo FAT32 donde el firmware UEFI busca y ejecuta los binarios .efi de los sistemas instalados.

## Related

- [GRUB2 (GRand Unified Bootloader)](./grub2.md)
- [EFI Stub: el kernel como aplicación EFI](./efi-stub.md)

## Sources

- [GRUB2 Guía Total](../sources/grub2-gua-total.md) - "[0:02:25] La partición ESP, la EFI System Partition, que es una partición pequeñita, normalmente de 100 o 500 megas, en formato FAT32." · "[0:05:25] En esa partición de arranque UEFI, el firmware va a buscar un fichero con extensión .efi que sea el que arranque nuestro sistema."
