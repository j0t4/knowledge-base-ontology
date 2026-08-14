---
type: "source"
title: "Directorio /lost+found - Linux Explained"
description: "Sketch que explica /lost+found: el directorio donde fsck deja los ficheros recuperados de un sistema de ficheros con inconsistencias (ext2/3/4), cuyo contenido se salva pero no sus metadatos originales."
youtube_id: "FI45t23UOvc"
url: "https://www.youtube.com/watch?v=FI45t23UOvc"
slug: "directorio-lostfound-linux-explained"
published: "2025-03-22"
duration: "3:48"
recency_rank: 44
raw: "../raw/directorio-lostfound-linux-explained.md"
tags: [lostfound, fsck, directorios, recuperacion, ext4]
created: "2026-08-08"
updated: "2026-08-08"
---

# Directorio /lost+found - Linux Explained

El usuario se encuentra en /lost+found, el directorio donde se recuperan única y exclusivamente ficheros. Lo explica fsck (fsck.ext), la autoridad de Linux que hace chequeos del sistema de ficheros y encuentra inconsistencias: bloques de datos que quedan corruptos, incompletos o sin referencia por fallos de hardware, bugs del software, apagados incorrectos o procesos no finalizados de forma conveniente. fsck trabaja en sistemas de ficheros Linux tipo ext2, ext3 y ext4, y se ejecuta con privilegios sobre una unidad no montada (mejor no montada para evitar problemas) o se configura al inicio del sistema. Cuando encuentra algo, crea el directorio lost+found en la raíz del sistema de ficheros y deja ahí lo recuperado: se recupera el contenido, no los metadatos originales (incluido el nombre), por lo que crea un nombre nuevo. La trama: los ficheros recuperados no pueden ejecutar la shell robada porque son ficheros, no procesos, y quieren pasar a la memoria RAM para ejecutarse.

## Concepts covered

- [/lost+found](../concepts/directorio-lostfound.md)
- [fsck](../concepts/fsck.md)

## Entities

- [ext4](../entities/tools/ext4.md)

## Key moments

- **[0:00:00]** /lost+found: aquí se recuperan única y exclusivamente ficheros
- **[0:00:40]** fsck: chequeo del sistema de ficheros y detección de inconsistencias
- **[0:00:58]** Causas: fallos de hardware, bugs, apagados incorrectos, procesos no finalizados; ext2/3/4
- **[0:01:14]** Se ejecuta con privilegios en unidad no montada o al inicio; crea lost+found en la raíz
- **[0:01:29]** Solo se recupera el contenido, no los metadatos ni el nombre original

## Transcript

[Raw transcript](../raw/directorio-lostfound-linux-explained.md)
