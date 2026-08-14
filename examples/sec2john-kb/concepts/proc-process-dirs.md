---
type: "concept"
title: "/proc/PID: el expediente de cada proceso"
description: "Cada proceso vivo tiene un directorio en /proc con su binario (exe), cwd, argumentos (cmdline), entorno, fds, límites, mapa de memoria y más."
tags: [proc, procesos, forense]
videos: [what-the-proc-directory-hides-in-linux-and-why-you-should-know]
created: "2026-08-08"
updated: "2026-08-08"
---

# /proc/PID: el expediente de cada proceso

Cada proceso vivo tiene un directorio en /proc con su binario (exe), cwd, argumentos (cmdline), entorno, fds, límites, mapa de memoria y más.

## Related

- [El pseudo-filesystem /proc](./proc-filesystem.md)
- [Recuperar ficheros borrados por /proc/PID/fd](./file-recovery-via-fd.md)

## Sources

- [What the /proc directory hides in Linux (and why you should know)](../sources/what-the-proc-directory-hides-in-linux-and-why-you-should-know.md) - "[0:08:41] Si hacemos un ls- L de Excel, vemos que es un enlace y está apuntando a user bein headit... si no sabemos de dónde ha salido un programa, pues podemos utilizar este fichero o este enlace para averiguar cuál fue el proceso que se lanzó." · "[0:11:05] se ve un mapa de las direcciones de memoria virtual del proceso y muestra en qué dirección exacta de memoria están cargadas las librerías."
