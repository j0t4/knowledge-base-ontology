---
type: "concept"
title: "Variantes de creación de procesos"
description: "clone (elige qué compartir con el hijo), vfork (el hijo toma prestada la memoria del padre, sistemas embebidos) y posix_spawn (la forma moderna eficiente)."
tags: [procesos, syscalls]
videos: [te-explicaron-bien-lo-que-es-un-proceso-en-linux]
created: "2026-08-08"
updated: "2026-08-08"
---

# Variantes de creación de procesos

clone (elige qué compartir con el hijo), vfork (el hijo toma prestada la memoria del padre, sistemas embebidos) y posix_spawn (la forma moderna eficiente).

## Related

- [fork → exec → wait → exit](./fork-exec-wait-exit.md)

## Sources

- [¿Te explicaron bien lo que es un proceso en Linux?](../sources/te-explicaron-bien-lo-que-es-un-proceso-en-linux.md) - "[0:05:56] Clone es una llamada al sistema más moderna y de bajo nivel que permite al proceso padre elegir qué compartir con el hijo." · "[0:06:34] VFK no copia nada. El hijo toma prestado el espacio de memoria del padre. Se usa en sistemas embebidos donde la RAM es crítica." · "[0:06:34] Posi spawn es una función de biblioteca que el sistema operativo puede optimizar para lanzar el nuevo proceso sin tener que hacer una copia completa de la memoria del padre."
