---
type: "concept"
title: "/dev/tcp: sockets TCP desde bash"
description: "Pseudo-dispositivo de bash que permite abrir conexiones TCP (y UDP) sin ninguna herramienta de red, la base del escáner artesanal."
tags: [bash, dev-tcp, sockets, escaneo]
videos: [bash-only-for-ethical-hackers-using-the-system-against-itself]
created: "2026-08-08"
updated: "2026-08-08"
---

# /dev/tcp: sockets TCP desde bash

Pseudo-dispositivo de bash que permite abrir conexiones TCP (y UDP) sin ninguna herramienta de red, la base del escáner artesanal.

## Related

- [Escáner de puertos artesanal en bash](./escaneo-puertos-bash.md)
- [bash -c y variables de bash](./bash-c.md)

## Sources

- [Bash only for ethical hackers: using the system against itself](../sources/bash-only-for-ethical-hackers-using-the-system-against-itself.md) - "[0:10:55] Hacemos un echo y con una redirección de salida estándar mandándole un salto de línea a /dev/tcp, le estamos indicando al kernel que establezca una conexión TCP entre una IP y un puerto." · "[0:11:32] La conexión TCP siempre va de una IP y puerto a otra IP y puerto, no podemos omitir el puerto."
