---
type: "concept"
title: "Paralelismo con subshells en background"
description: "Lanzar comprobaciones en procesos hijo con ( ) & y esperar a todos con wait para acelerar el escaneo."
tags: [bash, paralelismo, background, subshell]
videos: [bash-only-for-ethical-hackers-using-the-system-against-itself]
created: "2026-08-08"
updated: "2026-08-08"
---

# Paralelismo con subshells en background

Lanzar comprobaciones en procesos hijo con ( ) & y esperar a todos con wait para acelerar el escaneo.

## Related

- [Escáner de puertos artesanal en bash](./escaneo-puertos-bash.md)

## Sources

- [Bash only for ethical hackers: using the system against itself](../sources/bash-only-for-ethical-hackers-using-the-system-against-itself.md) - "[0:16:20] Hacemos una agrupación de comandos con paréntesis, que crea una subshell, y lo mandamos al background con el ampersand: no me va a molestar, queda trabajando a su bola." · "[0:16:56] Si lanzamos 254 procesos al background, el script no va a esperar a que acaben: con wait le indicamos que no siga hasta que acaben todos sus hijos."
