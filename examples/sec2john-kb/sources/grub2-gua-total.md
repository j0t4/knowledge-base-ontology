---
type: "source"
title: "GRUB2 Guía Total"
description: "Guía total de GRUB2 en cuatro bloques: conocer el entorno y la configuración, reinstalación en distintos escenarios (UEFI/BIOS, LVM+cifrado), recuperación de emergencia y personalización con temas."
youtube_id: "DPuJogG09ak"
url: "https://www.youtube.com/watch?v=DPuJogG09ak"
slug: "grub2-gua-total"
published: "2026-02-26"
duration: "1:12:41"
recency_rank: 21
raw: "../raw/grub2-gua-total.md"
tags: [grub, bootloader, uefi, bios, lvm, luks, recuperacion, cifrado]
created: "2026-08-08"
updated: "2026-08-08"
---

# GRUB2 Guía Total

Primera entrega de la serie de gestores de arranque. Bloque 1: BIOS Legacy (MBR) vs UEFI (partición ESP), particionado tradicional vs LVM, cifrado LUKS; ficheros: /etc/default/grub (el usuario), /etc/grub.d (scripts 00-40), /boot/grub/grub.cfg (generado, no tocar); flujo update-grub/grub-mkconfig. Bloque 2: reinstalación — secuestro por Windows en triple boot (recuperar con boot menu UEFI o USB+chroot, grub-install, efibootmgr), BIOS clásico (grub-install /dev/sda), UEFI+LVM+LUKS (Alpine dentro de volumen cifrado, bajar Argon2id a PBKDF2, recrear initramfs, entrada manual en 40_custom con cryptdevice/UUID). Bloque 3: emergencias — grupo A (consola grub>, arranque manual con set root/linux/initrd/boot, error 22) y grupo B (error 17, tablas corruptas, USB+chroot+fsck+grub-install). Bloque 4: personalización — fondos, gfxmode, temas (Tela, CyberEXS), ocultar menú, arrancar ISO GParted con loopback y contraseña con grub-mkpasswd-pbkdf2 + superusers.

## Concepts covered

- [GRUB2 (GRand Unified Bootloader)](../concepts/grub2.md)
- [grub-mkconfig / update-grub](../concepts/grub-mkconfig.md)
- [efibootmgr](../concepts/efibootmgr.md)
- [Partición ESP (EFI System Partition)](../concepts/esp-uefi.md)
- [LVM (Logical Volume Manager)](../concepts/lvm.md)
- [LUKS (Linux Unified Key Setup)](../concepts/luks.md)
- [Consola de rescate de GRUB (grub> / grub rescue)](../concepts/grub-rescue.md)
- [Personalización de GRUB (temas y fondos)](../concepts/grub-themes.md)
- [Protección con contraseña de GRUB](../concepts/grub-password.md)
- [Arrancar ISO desde GRUB (loopback)](../concepts/loopback-iso.md)

## Entities

- [GRUB](../entities/tools/grub.md)
- [GParted](../entities/tools/gparted.md)
- [Alpine Linux](../entities/tools/alpine-linux.md)

## Key moments

- **[0:01:22]** Bloque 1: BIOS vs UEFI, particionado tradicional vs LVM, cifrado LUKS
- **[0:04:05]** Ficheros de configuración: /etc/default/grub, /etc/grub.d, /boot/grub/grub.cfg; update-grub
- **[0:08:27]** Escenario 1: secuestro del arranque por Windows; recuperación con boot menu UEFI o USB+chroot
- **[0:13:09]** efibootmgr para reordenar las entradas de arranque UEFI
- **[0:17:43]** Escenario 2: BIOS tradicional; grub-install escribe en el MBR
- **[0:20:25]** Escenario 3: UEFI+LVM+cifrado LUKS; Alpine dentro del volumen cifrado, Argon2id a PBKDF2
- **[0:31:15]** Crear initramfs en Alpine y entrada manual en 40_custom con cryptdevice/UUID
- **[0:35:35]** Bloque 3: emergencias grupo A — consola grub> / grub rescue, arranque manual, error 22
- **[0:42:17]** Emergencias grupo B — error 17, tablas de particiones corruptas, USB+chroot+fsck
- **[0:45:31]** Bloque 4: personalización con fondos, gfxmode y temas
- **[0:51:20]** Ocultar menú, arranque directo, GRUB_TIMEOUT, preload modules
- **[0:58:43]** Arrancar ISO de GParted con loopback desde el menú de GRUB
- **[1:02:34]** Proteger GRUB con contraseña: grub-mkpasswd-pbkdf2, superusers, --unrestricted

## Transcript

[Raw transcript](../raw/grub2-gua-total.md)
