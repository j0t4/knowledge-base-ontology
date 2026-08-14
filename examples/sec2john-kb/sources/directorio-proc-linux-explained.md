---
type: "source"
title: "Directorio /proc - Linux Explained"
description: "Sketch que explica /proc (procfs): un sistema de ficheros virtual en memoria que expone información de los procesos (un directorio por PID) y del kernel (cpuinfo, meminfo, mounts, net...), con algunos ficheros de escritura para ajustar parámetros del kernel como root."
youtube_id: "oFg_1FFA3-M"
url: "https://www.youtube.com/watch?v=oFg_1FFA3-M"
slug: "directorio-proc-linux-explained"
published: "2025-03-08"
duration: "7:10"
recency_rank: 49
raw: "../raw/directorio-proc-linux-explained.md"
tags: [proc, procfs, directorios, kernel, procesos, pid]
created: "2026-08-08"
updated: "2026-08-08"
---

# Directorio /proc - Linux Explained

El usuario visita /proc, presentado por el propio procfs. /proc es un directorio virtual que expone información sobre procesos y otros recursos del kernel para aplicaciones y usuarios: los ficheros y directorios son un mapeo de objetos que se encuentran en el kernel, y residen en memoria. Dos grandes grupos: (1) Procesos corriendo actualmente: cada proceso tiene un directorio con su PID, con una estructura común — attrs (información para módulos de seguridad, creado para SELinux), cgroup (grupo de control al que pertenece), cmdline (la línea de comando completa), cwd (enlace al directorio de trabajo actual), environ (entorno original), exe (enlace a la ruta del comando ejecutado), fd (enlaces a descriptores de fichero y sockets abiertos), maps (zonas de memoria mapeadas), mem (acceso a páginas de memoria del proceso), root (enlace al directorio raíz del proceso), task (subdirectorios por hilo), stat (estado del proceso, usado por ps) y status (resumen legible). (2) Información útil del kernel en la raíz de /proc: cmdline (argumentos pasados al kernel al inicio, por el gestor de arranque), cpuinfo (CPU: cores, modelo), crypto (cifrados soportados), diskstats, filesystems, kmsg (mensajes de log del kernel, usado por dmesg), locks (bloqueos de ficheros, mejor lslocks), meminfo (memoria física y swap, usado por free), modules (módulos cargados, mejor lsmod), mounts (puntos de montaje, lo mismo que fstab), net (capa de red: arp, dev, tcp, udp, route, snmp, sockstat; mejor netstat), self (cualquier proceso que acceda ve su PID, útil para scripts), sys (permite cambiar parámetros del kernel escribiendo con echo, pero requiere ser root y optimizar puede llevar a un crash).

## Concepts covered

- [/proc (procfs)](../concepts/procfs.md)
- [Directorio por PID](../concepts/proc-pid.md)
- [/proc/sys: parámetros del kernel](../concepts/proc-sys.md)

## Entities

- [SELinux](../entities/tools/selinux.md)

## Key moments

- **[0:01:16]** /proc: directorio virtual que expone procesos y recursos del kernel; mapeo de objetos del kernel en memoria
- **[0:02:26]** Grupo 1: directorios por PID con attrs, cmdline, cwd, environ, exe, fd, maps, mem, root, task, stat, status
- **[0:04:12]** Grupo 2: ficheros del kernel: cmdline, cpuinfo, crypto, diskstats, filesystems, kmsg, locks, meminfo, modules, mounts
- **[0:05:40]** Red: /proc/net con arp, dev, tcp, udp, route; mejor con netstat
- **[0:06:19]** Escribir en /proc/sys para cambiar parámetros del kernel como root; optimizar puede llevar a un crash

## Transcript

[Raw transcript](../raw/directorio-proc-linux-explained.md)
