---
type: "concept"
title: "File descriptors"
description: "Todo es un archivo en Linux: el kernel entrega un número (fd) por cada recurso abierto (fichero, socket), visible en /proc/PID/fd."
tags: [kernel, procesos]
videos: [almost-nobody-understands-them-and-theyre-actually-very-simple]
created: "2026-08-08"
updated: "2026-08-08"
---

# File descriptors

Todo es un archivo en Linux: el kernel entrega un número (fd) por cada recurso abierto (fichero, socket), visible en /proc/PID/fd.

## Related

- [Sockets de internet](./internet-sockets.md)

## Sources

- [Almost nobody understands them and they’re actually very simple](../sources/almost-nobody-understands-them-and-theyre-actually-very-simple.md) - "[0:05:56] El kernel lo crea y aquí estamos viendo la salida y le asigna el file descriptor número tres." · "[0:07:31] Como la conexión se acepta con éxito, pues el kernel crea un nuevo descriptor de fichero que es el número cuatro... este nuevo archivo se utiliza exclusivamente para hablar con este cliente de forma que el archivo 3 queda libre."
