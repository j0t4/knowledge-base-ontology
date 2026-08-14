---
type: "source"
title: "Linux Boot Sequence - Linux Explained"
description: "Sketch en el que GRUB explica la secuencia de arranque de Linux: botón de encendido → firmware (BIOS/UEFI con POST) → gestor de arranque (MBR) → kernel → initramfs → init (SysV con runlevels o systemd con targets en paralelo) → login."
youtube_id: "AyLZ5tpKQfs"
url: "https://www.youtube.com/watch?v=AyLZ5tpKQfs"
slug: "linux-boot-sequence-linux-explained"
published: "2025-03-13"
duration: "4:50"
recency_rank: 47
raw: "../raw/linux-boot-sequence-linux-explained.md"
tags: [arranque, boot, grub, bios, uefi, initramfs, sysvinit, systemd, runlevels, targets]
created: "2026-08-08"
updated: "2026-08-08"
---

# Linux Boot Sequence - Linux Explained

El usuario quiere conocer la secuencia de arranque desde el botón de encendido hasta el login, y GRUB se la explica. Pasos: (1) botón de encendido; el control lo tiene el firmware preinstalado de la placa base, BIOS o UEFI según la placa; ambos hacen el chequeo de hardware, el POST (power on self test) — si faltara algo importante como la CPU o la RAM, pitaría. (2) El firmware busca el gestor de arranque: en un sistema BIOS se revisa el MBR (master boot record), que apunta al sector de la partición activa donde está el código de GRUB y lo ejecuta. (3) GRUB carga en memoria el kernel seleccionado por el usuario; el kernel se descomprime y se carga. (4) Justo después se carga el initrd/initramfs, un sistema de ficheros temporal montado como directorio raíz desde el que se pueden correr programas y cargar un número mínimo de drivers precompilados: el kernel empieza a tener un espacio raíz donde vivir. (5) Dos tipos de inicio: el tradicional SysV init lee /etc/inittab y ejecuta /sbin/init con el PID 1, luego secuencia los directorios de /etc/rc.d (runlevels) con enlaces a los scripts de /etc/init.d, ejecutando el runlevel deseado (el 5 es entorno gráfico); los sistemas modernos usan systemd, que inicia todos los servicios en paralelo y, donde SysV tiene runlevels, tiene targets: inicia el default target que por enlace simbólico lleva al verdadero target, como graphical.target (equivalente al runlevel 5), con la cadena de unidades visible y el tiempo de cada carga; se configura con systemctl. (6) Al final, la pantalla de login espera al usuario.

## Concepts covered

- [Secuencia de arranque completa](../concepts/secuencia-arranque.md)
- [SysV init vs systemd](../concepts/sysvinit-vs-systemd.md)
- [El MBR (Master Boot Record)](../concepts/mbr.md)
- [initrd/initramfs](../concepts/initramfs.md)

## Entities

- [GRUB](../entities/tools/grub.md)
- [systemd](../entities/tools/systemd.md)

## Key moments

- **[0:01:18]** Paso 1: botón de encendido; firmware BIOS/UEFI y POST
- **[0:02:09]** Paso 2: el firmware busca el gestor; BIOS revisa el MBR
- **[0:02:23]** Paso 3: GRUB carga el kernel en memoria
- **[0:02:44]** Paso 4: initrd/initramfs: sistema de ficheros temporal con drivers mínimos
- **[0:03:03]** Paso 5a: SysV init: /etc/inittab, runlevels y scripts de /etc/init.d
- **[0:03:24]** Paso 5b: systemd: servicios en paralelo, targets y graphical.target
- **[0:04:33]** Paso 6: la pantalla de login espera al usuario

## Transcript

[Raw transcript](../raw/linux-boot-sequence-linux-explained.md)
