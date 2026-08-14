---
type: "concept"
title: "Sockets de dominio Unix"
description: "Comunicación interna entre programas del mismo sistema mediante un fichero de tipo socket: más rápidos que los de red y controlables con permisos de fichero."
tags: [ipc, sockets]
videos: [almost-nobody-understands-them-and-theyre-actually-very-simple]
created: "2026-08-08"
updated: "2026-08-08"
---

# Sockets de dominio Unix

Comunicación interna entre programas del mismo sistema mediante un fichero de tipo socket: más rápidos que los de red y controlables con permisos de fichero.

## Related

- [Sockets](./sockets.md)
- [Sockets de internet](./internet-sockets.md)

## Sources

- [Almost nobody understands them and they’re actually very simple](../sources/almost-nobody-understands-them-and-theyre-actually-very-simple.md) - "[0:08:40] Sockets de dominio Unix se usan para la comunicación interna entre programas que conviven en el mismo sistema operativo. Son los Reyes de la eficiencia en Linux, mucho más rápidos que los de internet, porque no tienen que ir capa por..." · "[0:12:01] TCP y UDP no entienden de seguridad, no entienden de permisos. Para sckets de tipo red se necesitarían elementos tipo IP tablets... no siendo así entre sockets de tipo Unix que podemos controlarlos con la seguridad típica de Linux..."
