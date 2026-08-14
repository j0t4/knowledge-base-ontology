---
type: "concept"
title: "Escáner de puertos artesanal en bash"
description: "Barrer una subred probando puertos con /dev/tcp, paralelizando con subshells en background y filtrando por código de salida."
tags: [bash, escaneo, red, living-off-the-land]
videos: [bash-only-for-ethical-hackers-using-the-system-against-itself]
created: "2026-08-08"
updated: "2026-08-08"
---

# Escáner de puertos artesanal en bash

Barrer una subred probando puertos con /dev/tcp, paralelizando con subshells en background y filtrando por código de salida.

## Related

- [/dev/tcp: sockets TCP desde bash](./dev-tcp.md)
- [bash -c y variables de bash](./bash-c.md)
- [Paralelismo con subshells en background](./paralelismo-bash.md)

## Sources

- [Bash only for ethical hackers: using the system against itself](../sources/bash-only-for-ethical-hackers-using-the-system-against-itself.md) - "[0:12:40] Con la expansión de llaves {1..254} vamos a barrer toda la subred, comprobando en cada IP si el puerto 22 responde." · "[0:14:13] Comprobamos si el estado de salida anterior, el dólar interrogación, es cero: si es cero es que hemos tenido un hit, hemos dado con algo que está abierto."
