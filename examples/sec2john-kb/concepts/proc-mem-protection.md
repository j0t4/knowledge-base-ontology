---
type: "concept"
title: "Escribir en la memoria de un proceso (/proc/PID/mem)"
description: "El fichero mem es el mapa real de la memoria del proceso: escribir directamente está bloqueado por el kernel aunque seas root; solo herramientas como GDB vía ptrace lo permiten."
tags: [proc, memoria, seguridad, reversing]
videos: [what-the-proc-directory-hides-in-linux-and-why-you-should-know]
created: "2026-08-08"
updated: "2026-08-08"
---

# Escribir en la memoria de un proceso (/proc/PID/mem)

El fichero mem es el mapa real de la memoria del proceso: escribir directamente está bloqueado por el kernel aunque seas root; solo herramientas como GDB vía ptrace lo permiten.

## Related

- [/proc/PID: el expediente de cada proceso](./proc-process-dirs.md)

## Sources

- [What the /proc directory hides in Linux (and why you should know)](../sources/what-the-proc-directory-hides-in-linux-and-why-you-should-know.md) - "[0:14:36] Este es el fichero Dios. Realmente es el mapeo de memoria... es como una puerta trasera directa a la memoria que está ocupando este proceso." · "[0:15:24] no es porque no tenga permisos de root, sino porque Linux protege su propia memoria... el kernel detecta que estás corrompiendo la integridad de ese programa, ¿no? Y por seguridad pues lo bloquea."
