---
type: "source"
title: "Directorio /home - Linux Explained"
description: "Sketch narrativo en el que /home es el directorio personal de cada usuario: el lugar propio del usuario, donde un intruso (demonio rogue) secuestra el sistema aprovechando la pérdida de privilegios sudo."
youtube_id: "m7EN95mMlOA"
url: "https://www.youtube.com/watch?v=m7EN95mMlOA"
slug: "directorio-home-linux-explained"
published: "2025-03-30"
duration: "6:57"
recency_rank: 41
raw: "../raw/directorio-home-linux-explained.md"
tags: [home, directorios, sudo, procesos, sketch]
created: "2026-08-08"
updated: "2026-08-08"
---

# Directorio /home - Linux Explained

El usuario (user) visita por fin su directorio personal /home, el último del recorrido. El sketch desarrolla una historia: un usuario sin sudo puede reiniciar el sistema; luego se descubre que un proceso intruso (un demonio) ha tomado el control, ha anulado a los usuarios con privilegios (Rut, cool), ha silenciado a journald y ha robado la shell. El usuario, sin privilegios, debe entrar en la memoria RAM con ayuda y neutralizar al intruso. Temas técnicos de fondo: /home como directorio personal por usuario, el permiso sudo como capacidad privilegiada, journald como registro del sistema, y los procesos que viven en memoria.

## Concepts covered

- [/home: el directorio personal](../concepts/directorio-home.md)
- [El permiso sudo](../concepts/sudo-permisos.md)
- [journald como registro del sistema](../concepts/journald-log.md)

## Entities

- [systemd](../entities/tools/systemd.md)

## Key moments

- **[0:00:00]** /home: el directorio personal, la casa del usuario; el último del recorrido
- **[0:00:26]** Un usuario sin sudo sí puede reiniciar el sistema
- **[0:01:21]** El demonio intruso: ha anulado a Rut y a cool, silenciado a journald y robado la shell
- **[0:02:13]** udev: el proceso intruso ha tomado el control; el usuario debe neutralizarlo
- **[0:05:09]** El intruso deja un cabo suelto: el script sudoers.sh que creó Rut
- **[0:05:32]** Desenlace: el usuario recupera el sistema y su lugar

## Transcript

[Raw transcript](../raw/directorio-home-linux-explained.md)
