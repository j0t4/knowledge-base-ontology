---
type: "concept"
title: "Ciclo de vida de un socket (syscalls)"
description: "socket() crea el fd, bind() lo asocia a IP:puerto, listen() lo pone en escucha con una cola, accept() crea un fd nuevo por cliente."
tags: [sockets, syscalls]
videos: [almost-nobody-understands-them-and-theyre-actually-very-simple]
created: "2026-08-08"
updated: "2026-08-08"
---

# Ciclo de vida de un socket (syscalls)

socket() crea el fd, bind() lo asocia a IP:puerto, listen() lo pone en escucha con una cola, accept() crea un fd nuevo por cliente.

## Related

- [Sockets de internet](./internet-sockets.md)
- [File descriptors](./file-descriptors.md)

## Sources

- [Almost nobody understands them and they’re actually very simple](../sources/almost-nobody-understands-them-and-theyre-actually-very-simple.md) - "[0:06:30] Aquí tenemos el bind que lo que está haciendo es asociar al file descriptor 3 la dirección local 127001 y asociándolo al puerto 8080. Y finalmente, lisen 31 se pone oficialmente en modo escucha y este uno es el tamaño de la cola."
