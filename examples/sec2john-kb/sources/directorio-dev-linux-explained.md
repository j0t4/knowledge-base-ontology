---
type: "source"
title: "Directorio /dev - Linux Explained"
description: "Sketch que explica /dev: el directorio de los archivos de dispositivo — representaciones en forma de fichero de los dispositivos del sistema, divididos en dispositivos de caracteres (chorro de bits) y de bloques (con caché), creados por udev, con clásicos virtuales como /dev/zero, /dev/random y /dev/null."
youtube_id: "MynfW5mQ4ZY"
url: "https://www.youtube.com/watch?v=MynfW5mQ4ZY"
slug: "directorio-dev-linux-explained"
published: "2025-02-15"
duration: "3:56"
recency_rank: 58
raw: "../raw/directorio-dev-linux-explained.md"
tags: [dev, dispositivos, udev, caracter, bloques, null, random, directorios]
created: "2026-08-08"
updated: "2026-08-08"
---

# Directorio /dev - Linux Explained

El usuario aclara que /dev no es donde están los drivers, sino la representación de los dispositivos en forma de fichero: las interfaces que enlazan con los drivers del kernel. Son archivos denominados especiales o archivos de dispositivo, no regulares. Dos grandes grupos: dispositivos de caracteres (mangueras siempre enchufadas donde la información va y viene en forma de chorro de bits nonstop: tarjeta de sonido, puertos paralelos, puertos serie, TTYs para consolas y emuladores) y dispositivos de bloques (usan un caché o buffer temporal antes de enviar o recibir la información: almacenamiento SCSI, SATA, pendrives). udev, el demonio en continua comunicación con el kernel, recibe las señales físicas externas (dispositivos que se conectan o desconectan), las mapea a /dev y ejecuta sus reglas: al conectar un USB crea el dispositivo de bloques (p.ej. sdb1) y lo deja enganchado. Archivos virtuales clásicos: /dev/zero (te llena de ceros), /dev/random (genera datos aleatorios) y /dev/null (el gran agujero negro donde cae lo que se pierde para siempre).

## Concepts covered

- [Archivos de dispositivo](../concepts/archivos-dispositivo.md)
- [Dispositivos de caracteres y de bloques](../concepts/caracter-vs-bloques.md)
- [udev y la creación de nodos](../concepts/udev-dev.md)
- [/dev/zero, /dev/random y /dev/null](../concepts/dev-virtuales.md)

## Entities

- [udev](../entities/tools/udev.md)

## Key moments

- **[0:00:51]** /dev: representación de los dispositivos en forma de fichero, interfaces con los drivers del kernel
- **[0:01:28]** Dispositivos de caracteres: chorro de bits nonstop (sonido, puertos, TTYs)
- **[0:02:06]** Dispositivos de bloques: con caché o buffer (SCSI, SATA, pendrives)
- **[0:02:24]** udev: recibe señales del kernel, mapea a /dev y ejecuta reglas (p.ej. sdb1 al conectar USB)
- **[0:03:04]** Virtuales clásicos: /dev/zero, /dev/random y /dev/null (el agujero negro)

## Transcript

[Raw transcript](../raw/directorio-dev-linux-explained.md)
