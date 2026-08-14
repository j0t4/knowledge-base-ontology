---
type: "source"
title: "13: Comando RM"
description: "El comando rm elimina ficheros y directorios: -d para directorios vacíos (equivalente a rmdir), -f para forzar, -i/-I para interacción (con los tres modos de --interactive: never, once, always), -r para borrado recursivo, -v verbose, y las opciones de seguridad --one-file-system y --preserve-root."
youtube_id: "jJnXAHnTNqY"
url: "https://www.youtube.com/watch?v=jJnXAHnTNqY"
slug: "13-comando-rm"
published: "2024-10-20"
duration: "2:37"
recency_rank: 95
raw: "../raw/13-comando-rm.md"
tags: [rm, borrado, ficheros, directorios, seguridad]
created: "2026-08-08"
updated: "2026-08-08"
---

# 13: Comando RM

Resumen del comando rm: elimina cada archivo pasado por parámetro; por defecto no elimina directorios. Opciones: -d elimina directorios si están vacíos, equivalente al comando rmdir; -f fuerza el borrado, ignora ficheros no existentes y nunca pregunta confirmación al usuario; -i (minúscula) pregunta si cada fichero debe ser eliminado, y si la respuesta es negativa ignora ese fichero en silencio; -I (mayúscula) pregunta por toda la operación en sí, pero solamente una vez, cuando hay más de tres ficheros como parámetro o si se trata de un borrado recursivo. rm tiene tres modos de interacción especificables con --interactive y el tipo: never, once y always (once equivale a -I mayúscula y always a -i minúscula). -r, -R o --recursive elimina todos los directorios y sus contenidos recursivamente. -v o --verbose imprime el nombre de cada fichero antes de ser eliminado. Opciones especiales: --one-file-system en un borrado recursivo no eliminará directorios que se encuentren en un sistema de ficheros diferente al desde el cual se ejecuta rm (interesante para evitar borrar por descuido ficheros que residen en otro sistema de ficheros, como un directorio que monta un disco o una carpeta home dentro de un chroot); --preserve-root falla con cualquier intento de eliminar el directorio raíz, que está especialmente protegido; --no-preserve-root es la operación contraria, super destructiva: no trata de especiar el directorio raíz.

## Concepts covered

- [El comando rm](../concepts/rm.md)
- [Modos de interacción de rm](../concepts/rm-interactivo.md)
- [Opciones de seguridad de rm](../concepts/rm-seguridad.md)

## Entities

- [rm](../entities/tools/rm.md)

## Key moments

- **[0:00:00]** rm elimina ficheros; -d para directorios vacíos (como rmdir); -f para forzar
- **[0:00:23]** Interacción: -i pregunta por cada fichero, -I pregunta una vez por la operación
- **[0:00:39]** Tres modos de --interactive: never, once, always
- **[0:00:56]** -r/-R recursivo; -v verbose
- **[0:01:20]** --one-file-system evita borrar en otros sistemas de ficheros
- **[0:01:38]** --preserve-root protege el directorio raíz; --no-preserve-root es lo contrario

## Transcript

[Raw transcript](../raw/13-comando-rm.md)
