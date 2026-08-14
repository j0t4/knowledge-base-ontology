---
type: "concept"
title: "Librerías estáticas (.a) y dinámicas (.so)"
description: "Estáticas: se enlazan en compilación y el ejecutable se lleva una copia; dinámicas: se enlazan en ejecución y se comparten entre procesos."
tags: [librerias, estaticas, dinamicas, elf]
videos: [directorio-lib-linux-explained]
created: "2026-08-08"
updated: "2026-08-08"
---

# Librerías estáticas (.a) y dinámicas (.so)

Estáticas: se enlazan en compilación y el ejecutable se lleva una copia; dinámicas: se enlazan en ejecución y se comparten entre procesos.

## Related

- [/lib y el loader ld.so](./directorio-lib.md)

## Sources

- [Directorio /lib - Linux Explained](../sources/directorio-lib-linux-explained.md) - "[0:01:19] Hay dos tipos de librerías: estáticas, con extensión .a, que en realidad son contenedores de objetos con extensión .o; y dinámicas, con extensión .so, shared objects, las más comunes, que se cargan en memoria antes de que el proceso..." · "[0:01:56] Si las dependencias son estáticas solo hacen falta una vez: el ejecutable se lleva una fotocopia de las librerías, es autónomo para todo; la desventaja es que será un fichero de mayor tamaño y no podrá actualizarse de forma sencilla." · "[0:02:13] Si son dependencias dinámicas, vendrán a buscarlas en el momento en el que se ejecuten, solo en ese preciso momento: ventajas, recurso compartido por varios procesos y actualizable en tiempo real."
