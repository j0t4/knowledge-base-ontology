---
type: "concept"
title: "Directorio por PID"
description: "Cada proceso tiene un directorio en /proc con su PID: cmdline, cwd, environ, exe, fd, maps, status..."
tags: [proc, pid, procesos]
videos: [directorio-proc-linux-explained, es-fcil-crear-un-demonio-de-linux]
created: "2026-08-08"
updated: "2026-08-08"
---

# Directorio por PID

Cada proceso tiene un directorio en /proc con su PID: cmdline, cwd, environ, exe, fd, maps, status.

## Related

- [/proc (procfs)](./procfs.md)
- [Demonio (daemon)](./demonio.md)

## Sources

- [Directorio /proc - Linux Explained](../sources/directorio-proc-linux-explained.md) - "[0:02:44] Todos los procesos actualmente corriendo tienen un directorio aquí cuyo nombre es el ID del proceso, el PID; cada directorio tiene la misma estructura con mucha información del proceso: cmdline, cwd, environ, exe, fd, maps, mem, root,..." · "[0:03:54] status contiene mucha más información de estado en formato legible por humanos: es un resumen de muchos datos vistos hasta ahora."
- [¿Es fácil crear un demonio de Linux?](../sources/es-fcil-crear-un-demonio-de-linux.md) - "[0:02:04] En /proc se reflejan todos los procesos que están corriendo en el kernel, y ahí nos vamos a cwd y vemos que efectivamente apunta al directorio en el que estaba el script, cuando debería ser el directorio raíz." · "[0:02:38] Hacemos un ls de /proc/PID/fd y vemos los descriptores de fichero: el uno lo redireccioné a /dev/null, el cero y el dos no están redireccionados a nada."
