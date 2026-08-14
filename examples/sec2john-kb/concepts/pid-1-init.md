---
type: "concept"
title: "PID 1 (init / systemd)"
description: "El primer proceso del espacio de usuario, ancestro de todo lo que corre en la máquina; de él descienden red, montajes y entorno gráfico."
tags: [procesos, systemd]
videos: [te-explicaron-bien-lo-que-es-un-proceso-en-linux]
created: "2026-08-08"
updated: "2026-08-08"
---

# PID 1 (init / systemd)

El primer proceso del espacio de usuario, ancestro de todo lo que corre en la máquina; de él descienden red, montajes y entorno gráfico.

## Related

- [Proceso](./process.md)
- [fork → exec → wait → exit](./fork-exec-wait-exit.md)

## Sources

- [¿Te explicaron bien lo que es un proceso en Linux?](../sources/te-explicaron-bien-lo-que-es-un-proceso-en-linux.md) - "[0:03:26] el primer proceso que se carga es el proceso con PID1, conocido como INIT o sus sucesores modernos como System D. Es el proceso raíz, el ancestro de todo lo que corre en tu máquina."
