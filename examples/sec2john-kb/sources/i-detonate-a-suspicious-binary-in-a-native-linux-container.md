---
type: "source"
title: "I detonate a suspicious binary in a native Linux container"
description: "Puedes enjaular un binario sospechoso con solo herramientas nativas (unshare + chroot + cgroups), pero esa jaula no es 100% segura: compartes kernel y no filtras syscalls."
youtube_id: "AzzxC6Lpiw8"
url: "https://www.youtube.com/watch?v=AzzxC6Lpiw8"
slug: "i-detonate-a-suspicious-binary-in-a-native-linux-container"
published: "2026-07-07"
duration: "15:46"
recency_rank: 5
raw: "../raw/i-detonate-a-suspicious-binary-in-a-native-linux-container.md"
tags: [sandboxing, namespaces, cgroups, chroot, seguridad, malware]
created: "2026-08-08"
updated: "2026-08-08"
---

# I detonate a suspicious binary in a native Linux container

Experimento de sandboxing: ejecutar un binario 'malicioso' (compilado por el autor en C) dentro de una jaula construida solo con herramientas del sistema. Tres capas: 1) jaula física con chroot sobre un rootfs mínimo de Alpine (con busybox, 5MB); 2) namespaces vía unshare (mount, UTS, IPC, net, PID) para crear una dimensión paralela sin visibilidad del host; 3) cgroups para limitar recursos (10% CPU, 50MB RAM con oom-killer, máx 10 procesos). Monitoriza con systemd-cgtop y cpu.stat (throttling del kernel). El binario intenta exfiltrar por socket (falla: red aislada), persistir en /etc/shadow (falla) y quemar CPU con un bucle en ensamblador (limitado al 10%). Concluye con los tres límites reales: mismo kernel compartido (un exploit puede romper el chroot), sin filtrado de syscalls (seccomp, que Docker sí aplica), y fugas de file descriptors heredados. La industria usa Docker/Podman con seccomp/AppArmor o microVMs con kernel independiente.

## Concepts covered

- [Namespaces](../concepts/namespaces.md)
- [chroot](../concepts/chroot.md)
- [Cgroups (control groups)](../concepts/cgroups.md)
- [Límites del sandboxing nativo](../concepts/linux-sandboxing-limits.md)
- [System calls (syscalls)](../concepts/system-calls.md)
- [Binarios estáticos vs dinámicos](../concepts/static-vs-dynamic-binaries.md)
- [OOM Killer](../concepts/oom-killer.md)

## Entities

- [Alpine Linux](../entities/tools/alpine-linux.md)
- [BusyBox](../entities/tools/busybox.md)
- [unshare](../entities/tools/unshare.md)
- [Docker](../entities/tools/docker.md)
- [Podman](../entities/tools/podman.md)
- [seccomp](../entities/tools/seccomp.md)

## Key moments

- **[0:01:53]** Jaula física: directorio con rootfs de Alpine Linux (busybox, 5MB) y chroot
- **[0:04:10]** unshare: namespaces mount, UTS, IPC, net, PID para la dimensión paralela
- **[0:06:39]** Montar /proc dentro de la jaula y cambiar el hostname (engaño UTS)
- **[0:07:50]** cgroups: 10% CPU, 50MB RAM (oom-killer), 10 procesos máx
- **[0:10:07]** Monitorización: systemd-cgtop y cpu.stat (veces congelado por el kernel)
- **[0:10:38]** Ejecutar como nobody, no como root
- **[0:12:48]** El payload: socket de exfiltración, persistencia en /etc/shadow, bucle CPU en ensamblador
- **[0:13:04]** Por qué no es 100% seguro: mismo kernel, sin seccomp, fd leaks

## Transcript

[Raw transcript](../raw/i-detonate-a-suspicious-binary-in-a-native-linux-container.md)
