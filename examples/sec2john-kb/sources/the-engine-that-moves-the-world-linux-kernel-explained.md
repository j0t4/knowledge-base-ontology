---
type: "source"
title: "The engine that moves the world (Linux Kernel Explained)"
description: "Linux es solo el kernel: el sistema operativo completo es la combinación del kernel con las herramientas GNU; el kernel es el gestor de recursos que media entre las aplicaciones y el hardware, y una distribución es todo el ecosistema que lo envuelve."
youtube_id: "bsBux7dFQbs"
url: "https://www.youtube.com/watch?v=bsBux7dFQbs"
slug: "the-engine-that-moves-the-world-linux-kernel-explained"
published: "2026-02-05"
duration: "16:07"
recency_rank: 25
raw: "../raw/the-engine-that-moves-the-world-linux-kernel-explained.md"
tags: [kernel, linux, gnu, sistema-operativo, syscalls, distribuciones]
created: "2026-08-08"
updated: "2026-08-08"
---

# The engine that moves the world (Linux Kernel Explained)

Aclaración conceptual del kernel: Linux es únicamente el núcleo, no el sistema operativo completo; la expresión correcta sería GNU/Linux. El kernel se ejecuta en el modo privilegiado del procesador (ring 0) y es el único componente que habla directamente con el hardware, gestionando CPU, memoria, dispositivos y el sistema de ficheros. Los programas normales viven en el espacio de usuario y, para acceder al hardware, deben pedírselo al kernel mediante llamadas al sistema (syscalls). Esta separación protege la estabilidad: una aplicación no puede tumbar la máquina directamente. El kernel tiene tres grandes responsabilidades: gestión de procesos, gestión de memoria y gestión de dispositivos. El sistema operativo completo = kernel + herramientas de usuario (GNU coreutils, shells, compiladores). Las distribuciones son el conjunto de kernel + herramientas + gestor de paquetes + entornos, que hacen usable Linux para cada perfil de usuario.

## Concepts covered

- [Kernel de Linux](../concepts/kernel-linux.md)
- [Llamadas al sistema (syscalls)](../concepts/syscalls.md)
- [Espacio de usuario (userspace)](../concepts/espacio-de-usuario.md)
- [GNU/Linux como sistema operativo](../concepts/gnu-linux.md)
- [Distribución Linux](../concepts/distribucion-linux.md)

## Entities

- [Linus Torvalds](../entities/people/linus-torvalds.md)
- [Proyecto GNU](../entities/organizations/gnu-project.md)

## Key moments

- **[0:00:15]** Linux es solo el kernel, no el sistema operativo completo
- **[0:02:00]** El kernel es el intermediario entre aplicaciones y hardware
- **[0:04:10]** Espacio de usuario vs kernel: llamadas al sistema (syscalls)
- **[0:06:40]** Las tres responsabilidades del kernel: procesos, memoria y dispositivos
- **[0:10:00]** GNU/Linux: kernel + herramientas GNU; qué es una distribución

## Transcript

[Raw transcript](../raw/the-engine-that-moves-the-world-linux-kernel-explained.md)
