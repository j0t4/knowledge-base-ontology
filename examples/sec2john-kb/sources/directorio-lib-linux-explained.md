---
type: "source"
title: "Directorio /lib - Linux Explained"
description: "Sketch que explica /lib: el directorio de las librerías del sistema, con el loader ld-linux (ld.so) que enlaza dependencias estáticas (.a, en compilación) o dinámicas (.so, en ejecución) de los ejecutables ELF; en sistemas modernos /lib enlaza a /usr/lib."
youtube_id: "Kl47qL5OYCI"
url: "https://www.youtube.com/watch?v=Kl47qL5OYCI"
slug: "directorio-lib-linux-explained"
published: "2025-02-19"
duration: "3:53"
recency_rank: 56
raw: "../raw/directorio-lib-linux-explained.md"
tags: [lib, librerias, ld.so, elf, directorios, dinamicas, estaticas]
created: "2026-08-08"
updated: "2026-08-08"
---

# Directorio /lib - Linux Explained

El usuario visita /lib, el directorio donde se almacenan las librerías del sistema. El bibliotecario es ld-linux (LD.so, el loader), que se encarga de encontrar las librerías necesarias para que los procesos clientes puedan ejecutarse, ya que tienen dependencia de ellas: sin él, el 90% de los clientes no podría ni empezar. Dos tipos de librerías: estáticas (extensión .a, contenedores de objetos .o) y dinámicas (extensión .so, shared objects, las más comunes, se cargan en memoria antes de que el proceso haga uso de ellas y si más de un proceso las requiere ya están en memoria). Ambos objetos son considerados ELF (Executable and Linkable Format). Dependencias estáticas: se enlazan en tiempo de compilación — el ejecutable se lleva una copia, es autónomo, pero es un fichero de mayor tamaño y no puede actualizarse de forma sencilla. Dependencias dinámicas: se enlazan en tiempo de ejecución, recurso compartido por varios procesos y actualizable en tiempo real. En sistemas Linux modernos /lib enlaza a /usr/lib. ld.so busca en los directorios de /etc/ld.so.conf; también hay librerías en /usr/local/lib, /lib, /usr/lib32 y /usr/lib64 (arquitectura).

## Concepts covered

- [/lib y el loader ld.so](../concepts/directorio-lib.md)
- [Librerías estáticas (.a) y dinámicas (.so)](../concepts/librerias-estaticas-dinamicas.md)
- [ELF (Executable and Linkable Format)](../concepts/elf.md)
- [Búsqueda de librerías con /etc/ld.so.conf](../concepts/ld-so-conf.md)

## Entities

- [ld-linux (ld.so)](../entities/tools/ld-linux.md)

## Key moments

- **[0:00:30]** /lib: las librerías del sistema; ld-linux (ld.so) como loader que enlaza a los clientes
- **[0:01:19]** Dos tipos: estáticas (.a, objetos .o) y dinámicas (.so, shared objects)
- **[0:01:37]** ELF: Executable and Linkable Format
- **[0:01:56]** Estáticas: copia en compilación, autónomo, más grande, difícil de actualizar
- **[0:02:13]** Dinámicas: enlazadas en ejecución, compartidas y actualizables en tiempo real
- **[0:02:55]** /lib enlaza a /usr/lib; búsqueda según /etc/ld.so.conf; /usr/local/lib, /usr/lib32, /usr/lib64

## Transcript

[Raw transcript](../raw/directorio-lib-linux-explained.md)
