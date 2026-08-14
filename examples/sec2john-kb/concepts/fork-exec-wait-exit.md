---
type: "concept"
title: "fork → exec → wait → exit"
description: "El ciclo de vida canónico de un proceso: el kernel clona al padre (fork), el hijo carga el nuevo programa (execve), el padre espera (wait) y el hijo termina (exit)."
tags: [procesos, syscalls]
videos: [te-explicaron-bien-lo-que-es-un-proceso-en-linux]
created: "2026-08-08"
updated: "2026-08-08"
---

# fork → exec → wait → exit

El ciclo de vida canónico de un proceso: el kernel clona al padre (fork), el hijo carga el nuevo programa (execve), el padre espera (wait) y el hijo termina (exit).

## Related

- [Proceso](./process.md)
- [System calls (syscalls)](./system-calls.md)

## Sources

- [¿Te explicaron bien lo que es un proceso en Linux?](../sources/te-explicaron-bien-lo-que-es-un-proceso-en-linux.md) - "[0:04:36] fork. El proceso padre le pide al kernel, 'Duplícame.' El kernel crea un clon exacto del padre asinándole un nuevo PID." · "[0:04:52] Con ese v, el proceso hijo carga el código del nuevo programa sobre su propio espacio de memoria, borrando todo su pasado." · "[0:05:08] El padre se pone en pausa esperando a que el hijo termine. Si el padre no hiciera esto, el sistema se llenaría de procesos zombies."
