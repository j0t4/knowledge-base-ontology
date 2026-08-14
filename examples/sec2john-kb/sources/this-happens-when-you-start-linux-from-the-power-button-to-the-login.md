---
type: "source"
title: "This happens when you start Linux (from the power button to the login)"
description: "La secuencia de arranque de Linux es una cadena de actores que se pasan el control y desaparecen: botón → firmware (BIOS/UEFI) → gestor de arranque → kernel → initramfs → systemd → login, que devuelve el control al usuario."
youtube_id: "Xcmv2svAPyw"
url: "https://www.youtube.com/watch?v=Xcmv2svAPyw"
slug: "this-happens-when-you-start-linux-from-the-power-button-to-the-login"
published: "2026-01-13"
duration: "11:07"
recency_rank: 30
raw: "../raw/this-happens-when-you-start-linux-from-the-power-button-to-the-login.md"
tags: [arranque, boot, firmware, uefi, bios, kernel, initramfs, systemd, login]
created: "2026-08-08"
updated: "2026-08-08"
---

# This happens when you start Linux (from the power button to the login)

Explicación completa de la secuencia de arranque como cadena de relevos: el usuario pulsa el botón y cede el control al firmware (único software que existe en una máquina recién encendida, almacenado en un chip no volátil de la placa; BIOS o UEFI según la edad, frontera en 2008). El firmware hace el POST, detecta dispositivos y busca algo arrancable, y cede el control al gestor de arranque, que presenta menú (si hay más de un sistema), localiza y carga el kernel y el initramfs en memoria, y puede pasar parámetros al kernel; no monta sistemas de ficheros ni inicia servicios. El kernel (que sí es Linux, aunque no el sistema completo) inicializa la CPU, la memoria y los primeros drivers, pero no sabe dónde está su sistema raíz ni cómo llegar a él: entra el initramfs, un sistema de ficheros mínimo en memoria (cargado junto al kernel, vive en /boot) que carga drivers adicionales, detecta discos, localiza y monta la raíz en / y desaparece; si algo falla aquí se ve un kernel panic. Luego llega el init (PID 1, hoy systemd), que organiza el arranque en paralelo con targets (multi-user.target, graphical.target) hasta alcanzar el objetivo; si falla, los logs (journalctl) ayudan a depurar. Al final, el control vuelve al humano: login en TTY de texto (Alt+F1-F6) o en gestor de pantalla gráfico, que valida credenciales y crea la sesión.

## Concepts covered

- [Secuencia de arranque completa](../concepts/secuencia-arranque.md)
- [El firmware: BIOS y UEFI](../concepts/firmware-bios-uefi.md)
- [Kernel panic y fallos del initramfs](../concepts/kernel-panic.md)
- [Targets de systemd](../concepts/targets-systemd.md)
- [Login: TTYs de texto y gestor de pantalla](../concepts/tty-login.md)

## Entities

- [systemd](../entities/tools/systemd.md)
- [GRUB](../entities/tools/grub.md)

## Key moments

- **[0:00:17]** La secuencia de arranque como cadena de actores que se pasan el control
- **[0:01:26]** El firmware: el único software en una máquina recién encendida; BIOS vs UEFI
- **[0:02:22]** El gestor de arranque: menú, carga de kernel e initramfs, parámetros al kernel
- **[0:04:08]** El kernel: gestiona CPU, RAM y hardware, pero no sabe dónde está su raíz
- **[0:05:23]** El initramfs: entorno temporal que carga drivers, monta la raíz y desaparece; kernel panic
- **[0:07:31]** El init (PID 1, systemd): targets, servicios en paralelo, journalctl para depurar
- **[0:09:26]** El login: TTYs de texto o gestor de pantalla; el control vuelve al usuario

## Transcript

[Raw transcript](../raw/this-happens-when-you-start-linux-from-the-power-button-to-the-login.md)
