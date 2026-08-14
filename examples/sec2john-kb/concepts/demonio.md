---
type: "concept"
title: "Demonio (daemon)"
description: "Proceso en background, independiente de la sesión, con cwd en la raíz y los descriptores 0, 1 y 2 redirigidos a /dev/null."
tags: [demonio, daemon, procesos]
videos: [es-fcil-crear-un-demonio-de-linux]
created: "2026-08-08"
updated: "2026-08-08"
---

# Demonio (daemon)

Proceso en background, independiente de la sesión, con cwd en la raíz y los descriptores 0, 1 y 2 redirigidos a /dev/null.

## Related

- [disown: desligar un proceso de la consola](./disown.md)
- [Adopción de huérfanos por init](./adopcion-init.md)

## Sources

- [¿Es fácil crear un demonio de Linux?](../sources/es-fcil-crear-un-demonio-de-linux.md) - "[0:01:47] Según Wikipedia, un demonio técnicamente hablando debe ejecutarse como tarea de background, independizarse de la sesión actual, tener el directorio de trabajo en la raíz y redireccionar los file descriptors 0, 1 y 2 a /dev/null."
