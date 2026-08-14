---
type: "concept"
title: "Push y pull con rsync"
description: "En remoto, rsync se usa en dos direcciones: pull (traer del destino) o push (enviar al destino), sobre SSH."
tags: [rsync, ssh, push, pull]
videos: [copia-de-ficheros-entre-mquinas-linux-con-rsync]
created: "2026-08-08"
updated: "2026-08-08"
---

# Push y pull con rsync

En remoto, rsync se usa en dos direcciones: pull (traer del destino) o push (enviar al destino), sobre SSH.

## Related

- [rsync](./rsync.md)

## Tools

- [rsync](../entities/tools/rsync.md)

## Sources

- [Copia de ficheros entre máquinas linux con rsync](../sources/copia-de-ficheros-entre-mquinas-linux-con-rsync.md) - "[0:00:49] Cuando utilizamos rsync en remoto lo podemos hacer de dos formas: el pull lo realizamos especificando un usuario de la máquina destino arroba host, dos puntos y el path hacia el destino; y para el push lo contrario: el origen en nuestra..." · "[0:01:37] Utilizamos -a, que es un acceso rápido para utilizar muchas subopciones de golpe: -l, -r, -p, que lo que hacen es enviarnos en modo archivo todo lo que haya dentro del directorio; -v como verbose; y por último le ponemos un -z para que..."
