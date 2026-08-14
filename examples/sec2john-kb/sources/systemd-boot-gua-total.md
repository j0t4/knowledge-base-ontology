---
type: "source"
title: "Systemd-boot Guía Total"
description: "Guía total de systemd-boot en cuatro bloques: instalación desde cero en triple boot (Windows+Arch+Debian), migración desde GRUB, personalización mínima y funciones avanzadas (UKI, autodescubrimiento de particiones, XBOOTLDR y cifrado LUKS)."
youtube_id: "hIcwbHWp_bc"
url: "https://www.youtube.com/watch?v=hIcwbHWp_bc"
slug: "systemd-boot-gua-total"
published: "2026-03-10"
duration: "1:16:13"
recency_rank: 20
raw: "../raw/systemd-boot-gua-total.md"
tags: [systemd-boot, uefi, bootloader, uki, multiboot, lUKS]
created: "2026-08-08"
updated: "2026-08-08"
---

# Systemd-boot Guía Total

Tutorial profundo de systemd-boot, el gestor de arranque UEFI de Systemd (originalmente Gummiboot, absorbido en 2015), comparado con GRUB como un 'ascensor' frente a una 'grúa'. Estructura: config en la partición EFI (loader.conf mínimo, entradas .conf de 5 líneas por sistema, UKI). Bloque 1: instalación desde cero en triple boot Windows 10 + Debian (Expert Install sin GRUB) + Arch; partición XBOOTLDR extendida de 1GB para kernels; chroot desde el instalador de Debian, bootctl install, entradas a mano con UUID. Segundo ejercicio: migración desde GRUB (bootctl install sin tocar GRUB, copia de kernels, entradas, purge de GRUB y limpieza de NVRAM con bootctl unlink). UKI (Unified Kernel Images): ukify build que empaqueta kernel + initramfs + cmdline en un solo .efi, eliminando las entradas .conf. Bloque 2: tres niveles de error (BIOS/UEFI: bootctl --esp-path install desde Linux Mint en memoria; bootloader: entradas desaparecidas, reparar renombrando .conf; kernel: UUID mal en la entrada, kernel panic). Bloque 3: personalización (timeout, console-mode, default, editor, opciones por entrada, iconos; cero personalización estética). Bloque 4: autodescubrimiento con systemd-gpt-auto-generator y GUID 8304 (choca con initramfs-tools de Debian, requiere dracut con módulo systemd), y systemd-boot con LUKS: cryptsetup, crypttab, initramfs con módulo crypt, ukify con rd.luks.name, passphrase en el arranque.

## Concepts covered

- [systemd-boot, el velocista](../concepts/systemd-boot.md)
- [Partición XBOOTLDR](../concepts/xbootldr.md)
- [Unified Kernel Images (UKI)](../concepts/uki.md)
- [Tres niveles de error en systemd-boot](../concepts/niveles-de-error-boot.md)
- [bootctl](../concepts/bootctl.md)
- [Autodescubrimiento de particiones (systemd-gpt-auto-generator)](../concepts/autodescubrimiento-gpt.md)
- [dracut vs initramfs-tools](../concepts/dracut.md)
- [systemd-boot con cifrado LUKS](../concepts/systemd-boot-y-luks.md)

## Entities

- [systemd-boot](../entities/tools/systemd-boot.md)
- [GRUB](../entities/tools/grub.md)
- [ukify](../entities/tools/ukify.md)
- [Gummiboot](../entities/tools/gummiboot.md)
- [sgdisk](../entities/tools/sgdisk.md)
- [cryptsetup](../entities/tools/cryptsetup.md)

## Key moments

- **[0:00:16]** Qué es systemd-boot: ascensor vs grúa; componente oficial de Systemd (antes Gummiboot, absorbido en 2015)
- **[0:03:27]** Vive en la partición EFI (ESP FAT32); solo UEFI; loader.conf y entradas .conf; UKI
- **[0:04:35]** Triple boot desde cero: Windows 10 + partición XBOOTLDR extendida de 1GB (opción oficial para kernels)
- **[0:12:08]** Chroot en el instalador de Debian: binds, bootctl install, crear entrada Debian con UUID, loader.conf
- **[0:21:45]** Instalar Arch en la última partición; entrada manual arch.conf con su UUID
- **[0:27:11]** Migración desde GRUB: bootctl install sin tocar GRUB, copiar kernels, purgar GRUB, bootctl unlink en NVRAM
- **[0:38:09]** UKI con ukify: kernel + initramfs + cmdline en un .efi; borrar entradas .conf
- **[0:44:54]** Nivel 1 de error (BIOS): bootctl --esp-path install desde Linux Mint en memoria
- **[0:47:57]** Nivel 2 (bootloader): entrada desaparecida por .conf renombrado; mv para reparar
- **[0:50:47]** Nivel 3 (kernel): UUID mal en la entrada = kernel panic en initramfs
- **[0:53:00]** Personalización: timeout, console-mode, default, editor (seguridad), version, options por entrada
- **[0:58:10]** Funciones avanzadas: UKI, XBOOTLDR, autodescubrimiento con GUID 8304 (sgdisk) y systemd-gpt-auto-generator
- **[1:03:40]** Debian choca con el autodescubrimiento (initramfs-tools); solución: dracut con módulo systemd
- **[1:06:56]** systemd-boot y LUKS: cryptsetup, crypttab, initramfs con módulo crypt, ukify con rd.luks.name

## Transcript

[Raw transcript](../raw/systemd-boot-gua-total.md)
