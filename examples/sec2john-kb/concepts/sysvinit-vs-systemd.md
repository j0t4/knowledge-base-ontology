---
type: "concept"
title: "SysV init vs systemd"
description: "Los dos tipos de inicio: SysV con runlevels y scripts secuenciales, systemd con targets y servicios en paralelo."
tags: [sysvinit, systemd, runlevels, targets]
videos: [linux-boot-sequence-linux-explained]
created: "2026-08-08"
updated: "2026-08-08"
---

# SysV init vs systemd

Los dos tipos de inicio: SysV con runlevels y scripts secuenciales, systemd con targets y servicios en paralelo.

## Related

- [Secuencia de arranque completa](./secuencia-arranque.md)

## Sources

- [Linux Boot Sequence - Linux Explained](../sources/linux-boot-sequence-linux-explained.md) - "[0:03:03] El inicio tradicional, SysV init, lee la configuración de /etc/inittab y ejecuta /sbin/init con el PID 1; luego se secuencian los directorios de /etc/rc.d, los runlevels, que contienen enlaces a los scripts de /etc/init.d, y se ejecuta..." · "[0:03:43] Soy systemd, el manager de servicios, y a diferencia de SysV inicio todos los servicios en paralelo: donde SysV existen runlevels, mi equivalente son los targets, y siempre inicio el default target que por enlace simbólico lleva al..."
