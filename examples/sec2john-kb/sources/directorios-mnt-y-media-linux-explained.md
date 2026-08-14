---
type: "source"
title: "Directorios /mnt y /media  - Linux Explained"
description: "Sketch que explica /mnt y /media: /mnt es el punto de montaje temporal para sistemas de ficheros, generalmente usado por el administrador; /media contiene subdirectorios para medios extraíbles (CD, DVD, pendrives) que udev automonta con reglas."
youtube_id: "N3jTuC01LVU"
url: "https://www.youtube.com/watch?v=N3jTuC01LVU"
slug: "directorios-mnt-y-media-linux-explained"
published: "2025-03-11"
duration: "3:24"
recency_rank: 48
raw: "../raw/directorios-mnt-y-media-linux-explained.md"
tags: [mnt, media, mount, udev, dispositivos, directorios]
created: "2026-08-08"
updated: "2026-08-08"
---

# Directorios /mnt y /media  - Linux Explained

El usuario descubre dos directorios: /mnt, un punto de montaje para sistemas de ficheros temporales, generalmente empleado por usuarios con privilegios; y /media, con subdirectorios usados como puntos de montaje para medios extraíbles como CDs, DVDs, floppies o pendrives. udev (el gestor de dispositivos de bloques) explica que sus reglas se disparan con eventos y que sin él, /dev sería solo un experimento: él automonta los medios porque tiene una regla definida para discos tipo CD; si no, habría que montarlos a mano. La trama incluye a Rut, que define reglas para udev y espera que automonte su pendrive, pero al final lo monta a mano en /mnt porque necesita un punto de montaje y no quiere esperar. Conclusión: para un disco duro externo de forma permanente hay controversia: ni /mnt encaja bien; se podría montar en la raíz como /hdd o en el home — es decisión del administrador.

## Concepts covered

- [/mnt y /media](../concepts/mnt-media.md)
- [udev y el automontaje](../concepts/udev-automount.md)

## Entities

- [udev](../entities/tools/udev.md)

## Key moments

- **[0:00:35]** /mnt: punto de montaje temporal, dominio del administrador
- **[0:00:35]** /media: subdirectorios como puntos de montaje para medios extraíbles (CD, DVD, floppy)
- **[0:00:51]** udev automonta los medios con reglas definidas; si no, hay que montarlos a mano
- **[0:02:30]** Rut necesita un punto de montaje para su pendrive y lo monta a mano en /mnt
- **[0:02:45]** Disco duro externo permanente: ni /mnt encaja; raíz (/hdd) o home, decisión del administrador

## Transcript

[Raw transcript](../raw/directorios-mnt-y-media-linux-explained.md)
