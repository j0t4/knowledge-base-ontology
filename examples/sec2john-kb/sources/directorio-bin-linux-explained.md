---
type: "source"
title: "Directorio /bin - Linux Explained"
description: "Sketch que explica /bin: el directorio de los binarios ejecutables esenciales accesibles por todos los usuarios, enlazado a /usr/bin en sistemas modernos, junto con /sbin para utilidades de administración y la variable PATH."
youtube_id: "renE1tdQKsI"
url: "https://www.youtube.com/watch?v=renE1tdQKsI"
slug: "directorio-bin-linux-explained"
published: "2025-02-25"
duration: "3:31"
recency_rank: 52
raw: "../raw/directorio-bin-linux-explained.md"
tags: [bin, sbin, path, directorios, ejecutables]
created: "2026-08-08"
updated: "2026-08-08"
---

# Directorio /bin - Linux Explained

El usuario visita /bin, donde están todos los binarios ejecutables a los que cualquier usuario tiene acceso. En los sistemas Linux modernos /bin suele estar enlazado simbólicamente a /usr/bin por simplicidad. Allí están los programas esenciales: ls, grep, echo, y las shells (bash, zsh). Se explica /sbin (y /usr/sbin): otra sala con programas que solamente root o usuarios privilegiados pueden usar — utilidades de administración y reparación del sistema. Sobre cómo encuentra el sistema los comandos: la variable de entorno PATH contiene la ruta de los directorios en los que la shell busca los comandos. Si compilas tu propio binario: para uso de todos, lo mejor es /usr/local/bin (las distribuciones usan /bin y /sbin donde pueden pisar creaciones locales); para uso personal, crea ~/bin y el fichero .profile de tu home contiene la instrucción para agregarlo a PATH si existe. Hay unos 4153 ficheros ejecutables entre /bin y /usr/sbin.

## Concepts covered

- [/bin y /sbin](../concepts/directorio-bin.md)
- [La variable PATH](../concepts/path-variable.md)
- [Instalar binarios propios](../concepts/bin-propio.md)

## Entities

- [Bash](../entities/tools/bash.md)

## Key moments

- **[0:00:00]** /bin: los binarios ejecutables a los que todos los usuarios tienen acceso
- **[0:00:43]** En sistemas modernos /bin está enlazado a /usr/bin
- **[0:01:06]** Los programas esenciales: ls, grep, echo, shells (bash, zsh)
- **[0:01:55]** /sbin: utilidades solo para root o usuarios privilegiados
- **[0:02:30]** La variable PATH: dónde busca la shell los comandos
- **[0:02:43]** Binarios propios: /usr/local/bin para todos, ~/bin con .profile para uso personal

## Transcript

[Raw transcript](../raw/directorio-bin-linux-explained.md)
