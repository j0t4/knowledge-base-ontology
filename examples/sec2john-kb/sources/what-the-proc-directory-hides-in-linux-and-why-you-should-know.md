---
type: "source"
title: "What the /proc directory hides in Linux (and why you should know)"
description: "/proc es un pseudo-sistema de ficheros que no ocupa espacio: una ventana en tiempo real al kernel y a cada proceso, útil para monitorizar, auditar y hasta recuperar ficheros borrados."
youtube_id: "XvTG0V9oOA8"
url: "https://www.youtube.com/watch?v=XvTG0V9oOA8"
slug: "what-the-proc-directory-hides-in-linux-and-why-you-should-know"
published: "2026-06-03"
duration: "17:19"
recency_rank: 8
raw: "../raw/what-the-proc-directory-hides-in-linux-and-why-you-should-know.md"
tags: [proc, kernel, monitorizacion, forense, procesos]
created: "2026-08-08"
updated: "2026-08-08"
---

# What the /proc directory hides in Linux (and why you should know)

Paseo completo por /proc, el pseudo-filesystem del kernel: no existe físicamente (pesa 0 bytes) y es una ventana en tiempo real a lo que 'piensa' el sistema. Ficheros globales: cpuinfo, meminfo (de donde bebe free), version, cmdline (argumentos del boot), filesystems, partitions (de donde bebe lsblk), uptime, loadavg, swaps (incluido zram), modules (lsmod), interrupts, crypto, devices. Luego la parte de procesos: /proc/PID con exe (enlace al binario), cwd, cmdline, environ, io, oom_score/oom_score_adj (el kernel mata procesos con score alto), fd (file descriptors), limits, maps y smaps (mapa de memoria virtual, para reversing), mem (la 'puerta trasera' a la memoria: escribir directamente está bloqueado aunque seas root; se necesita ptrace/GDB), task (los hilos del proceso), attr (AppArmor/SELinux), loginuid (usuario original, útil en forense). Casos de uso: recuperar un fichero borrado que un proceso aún tiene abierto (cp /proc/PID/fd/N), y entender qué puede alterarse con permisos.

## Concepts covered

- [El pseudo-filesystem /proc](../concepts/proc-filesystem.md)
- [/proc/PID: el expediente de cada proceso](../concepts/proc-process-dirs.md)
- [Recuperar ficheros borrados por /proc/PID/fd](../concepts/file-recovery-via-fd.md)
- [Escribir en la memoria de un proceso (/proc/PID/mem)](../concepts/proc-mem-protection.md)
- [OOM Killer](../concepts/oom-killer.md)

## Entities

- [GDB](../entities/tools/gdb.md)
- [zram](../entities/tools/zram.md)
- [AppArmor](../entities/tools/apparmor.md)

## Key moments

- **[0:00:46]** Dos partes en /proc: directorios numéricos (PIDs) y ficheros de métricas globales
- **[0:01:18]** cpuinfo, meminfo (free se alimenta de aquí), version, cmdline
- **[0:03:09]** filesystems, partitions (lsblk), uptime, loadavg, swaps y zram
- **[0:07:25]** self: enlace al PID del proceso que lo lee
- **[0:07:54]** Autopsia de gedit: exe, cwd, cmdline, environ, io, oom_score, fd, limits
- **[0:11:05]** maps/smaps: mapa de memoria virtual con las librerías cargadas (reversing)
- **[0:12:30]** Recuperar un fichero borrado: cp /proc/PID/fd/N
- **[0:14:22]** mem: escribir está bloqueado aunque seas root; solo vía ptrace/GDB
- **[0:16:16]** attr (AppArmor/SELinux) y loginuid para forense

## Transcript

[Raw transcript](../raw/what-the-proc-directory-hides-in-linux-and-why-you-should-know.md)
