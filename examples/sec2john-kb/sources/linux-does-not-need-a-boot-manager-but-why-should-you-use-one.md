---
type: "source"
title: "Linux does NOT need a boot manager (But why should you use one?)"
description: "Linux puede arrancar sin gestor de arranque gracias al kernel con soporte EFI Stub, pero un gestor aporta convivencia (multiboot), emergencia (volver a un kernel anterior) e intermediación (parámetros al kernel); se comparan GRUB, systemd-boot, rEFInd y Limine."
youtube_id: "H9VZk1_fB00"
url: "https://www.youtube.com/watch?v=H9VZk1_fB00"
slug: "linux-does-not-need-a-boot-manager-but-why-should-you-use-one"
published: "2026-01-22"
duration: "9:20"
recency_rank: 28
raw: "../raw/linux-does-not-need-a-boot-manager-but-why-should-you-use-one.md"
tags: [bootloader, grub, systemd-boot, refind, limine, uefi, bios, efi-stub]
created: "2026-08-08"
updated: "2026-08-08"
---

# Linux does NOT need a boot manager (But why should you use one?)

El gestor de arranque es el software entre el firmware y el kernel. El firmware puede ser BIOS (lee los 512 bytes del MBR y ejecuta a ciegas) o UEFI (busca un binario .efi en la partición ESP, como ejecutar una app en el móvil). ¿Es imprescindible un gestor? No: el kernel moderno compilado con EFI Stub se comporta como una aplicación EFI y el firmware puede cargarlo directamente. Pero hay tres razones para usarlo: convivencia (multiboot, LUKS, LVM, RAID), emergencia (volver a un kernel anterior si una actualización falla) e intermediación (pasar parámetros al kernel, p.ej. desactivar drivers de la gráfica). Comparativa: GRUB2, el veterano estándar (1995/2002-2005), navaja suiza, configuración por capas (update-grub), consola de rescate propia, pero pesado y lento; systemd-boot, el velocista (Gummiboot 2012, integrado en systemd en 2015), cada entrada es un fichero de texto plano, rapidísimo, solo UEFI y solo particiones FAT32; rEFInd, el artista (2012, hijo de rEFIt), autoescaneo de discos con iconos, ratón y temas, drivers de fs independientes (p.ej. leer ext4 que el firmware no entiende), más lento por el escaneo; Limine, la joven promesa (tracción 2021-2022), fichero limine.cfg, su propio protocolo de arranque moderno, integración perfecta con snapshots de Btrfs, soporta BIOS y UEFI, pero hay que instalarlo a mano.

## Concepts covered

- [Gestor de arranque (bootloader)](../concepts/boot-manager.md)
- [EFI Stub: el kernel como aplicación EFI](../concepts/efi-stub.md)
- [GRUB2 (GRand Unified Bootloader)](../concepts/grub2.md)
- [systemd-boot, el velocista](../concepts/systemd-boot.md)
- [rEFInd, el artista](../concepts/refind.md)
- [Limine, la joven promesa](../concepts/limine.md)

## Entities

- [systemd](../entities/tools/systemd.md)
- [GRUB](../entities/tools/grub.md)

## Key moments

- **[0:00:14]** El gestor de arranque entre firmware y kernel; BIOS/MBR vs UEFI/ESP
- **[0:02:25]** ¿Se puede arrancar sin gestor? Sí: EFI Stub, el kernel como aplicación EFI
- **[0:02:58]** Tres razones para usar gestor: convivencia, emergencia e intermediación
- **[0:04:05]** GRUB2, el veterano: estándar, potente, consola de rescate; pesado y lento
- **[0:05:17]** systemd-boot, el velocista: entradas en texto plano, minimalismo, solo UEFI
- **[0:06:11]** rEFInd, el artista: autoescaneo con iconos, ratón, drivers de fs propios
- **[0:07:04]** Limine, la joven promesa: protocolo propio, snapshots Btrfs, BIOS y UEFI

## Transcript

[Raw transcript](../raw/linux-does-not-need-a-boot-manager-but-why-should-you-use-one.md)
