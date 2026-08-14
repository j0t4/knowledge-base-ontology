---
type: "source"
title: "INIT in Linux: Everything about the first process in the system"
description: "Init es el primer proceso del sistema (PID 1): el kernel lo crea al terminar su arranque y le cede el control del espacio de usuario, donde actúa como orquestador que despierta todos los demás procesos y servicios."
youtube_id: "zg0W9X90pkg"
url: "https://www.youtube.com/watch?v=zg0W9X90pkg"
slug: "init-in-linux-everything-about-the-first-process-in-the-system"
published: "2026-02-24"
duration: "17:00"
recency_rank: 22
raw: "../raw/init-in-linux-everything-about-the-first-process-in-the-system.md"
tags: [init, systemd, pid-1, procesos, arranque, kernel]
created: "2026-08-08"
updated: "2026-08-08"
---

# INIT in Linux: Everything about the first process in the system

Explicación de init como primer proceso: tras el arranque del kernel (que inicializa hardware, memoria y drivers), el PID 1 es creado por el propio kernel y recibe el control del espacio de usuario. Todo lo que no es kernel en Linux es espacio de usuario, y init lo construye: lee su configuración (units y targets en systemd), despierta servicios y procesos, y es el padre de todos (los huérfanos se reasignan a init). Historicamente init era SysVinit con niveles de arranque; hoy el estándar es systemd con unidades y objetivos (targets). Init no puede morir: si muere el PID 1, el sistema entero cae (kernel panic), porque nadie quedaría para gestionar los procesos. Se ven comandos prácticos: ps -p 1, systemctl get-default, systemctl list-units --type target, systemctl status, journalctl -b, pstree -p para ver el árbol con init en la cima.

## Concepts covered

- [Init (PID 1)](../concepts/init.md)
- [Espacio de usuario (userspace)](../concepts/espacio-de-usuario.md)
- [SysVinit y los niveles de arranque](../concepts/sysvinit.md)
- [Árbol de procesos y adopción de huérfanos](../concepts/arbol-de-procesos.md)

## Entities

- [systemd](../entities/tools/systemd.md)

## Key moments

- **[0:00:20]** Init como primer proceso; el kernel cede el control del espacio de usuario
- **[0:01:40]** Espacio de usuario vs kernel; todo lo que no es kernel es espacio de usuario
- **[0:02:40]** El kernel no puede construir el sistema solo; necesita a init como orquestador
- **[0:04:20]** SysVinit y los niveles de arranque; el cambio a systemd con units y targets
- **[0:06:15]** Init como padre de todos los procesos; adopción de huérfanos
- **[0:07:45]** Qué pasa si init muere: kernel panic, nadie gestiona los procesos
- **[0:09:10]** Comandos: ps -p 1, systemctl get-default, systemctl list-units --type target, journalctl -b, pstree

## Transcript

[Raw transcript](../raw/init-in-linux-everything-about-the-first-process-in-the-system.md)
