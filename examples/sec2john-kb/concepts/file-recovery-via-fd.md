---
type: "concept"
title: "Recuperar ficheros borrados por /proc/PID/fd"
description: "Si un proceso mantiene abierto un fichero que se borró, su contenido sigue accesible y recuperable copiando el descriptor: cp /proc/PID/fd/N."
tags: [proc, forense, recuperacion]
videos: [what-the-proc-directory-hides-in-linux-and-why-you-should-know]
created: "2026-08-08"
updated: "2026-08-08"
---

# Recuperar ficheros borrados por /proc/PID/fd

Si un proceso mantiene abierto un fichero que se borró, su contenido sigue accesible y recuperable copiando el descriptor: cp /proc/PID/fd/N.

## Related

- [/proc/PID: el expediente de cada proceso](./proc-process-dirs.md)

## Sources

- [What the /proc directory hides in Linux (and why you should know)](../sources/what-the-proc-directory-hides-in-linux-and-why-you-should-know.md) - "[0:13:32] vemos que tenemos el file descriptor número tres que está apuntando a TMP test y ya te indica que ha sido eliminado, pero simplemente podríamos hacer lo siguiente. Podríamos hacer un CP de TR directamente tres." · "[0:14:06] si por alguna razón hay un proceso que ha leído un fichero y lo mantiene en memoria y ese fichero desaparece porque lo borramos... podemos utilizar el directorio proc a través del file descriptor que tiene abierto en memoria y..."
