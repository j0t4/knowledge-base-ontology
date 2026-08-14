---
type: "source"
title: "Directorio /run - Linux Explained"
description: "Sketch que explica /run: un sistema de ficheros temporal (tmpfs) en memoria que almacena información de tiempo de ejecución generada desde el arranque, estandarizado para acabar con el caos de /var/run, /dev y otros parches; /var/run y /var/lock son ahora enlaces simbólicos a /run."
youtube_id: "wZ6dTniKQgA"
url: "https://www.youtube.com/watch?v=wZ6dTniKQgA"
slug: "directorio-run-linux-explained"
published: "2025-03-16"
duration: "3:29"
recency_rank: 46
raw: "../raw/directorio-run-linux-explained.md"
tags: [run, tmpfs, directorios, memoria, var-run, runtime]
created: "2026-08-08"
updated: "2026-08-08"
---

# Directorio /run - Linux Explained

El usuario aprende qué es /run y por qué es necesario. Contiene la información que describe el sistema desde que ha sido cargado: información generada en tiempo de ejecución. Antes, los programas que se iniciaban muy al principio del arranque (systemd, udev) no tenían un lugar adecuado donde escribir, porque en ese punto no está montado todo el árbol de directorios: cada uno se apañaba con /dev (cajones ocultos) o /var/run, que podía estar disponible tarde si estaba en un sistema de ficheros diferente (Ubuntu montaba /var/run como temporal, Debian /lib/init/rw). Por eso se creó /run como directorio de primer nivel: un sistema de ficheros temporal (tmpfs) residente en memoria virtual que guarda, por ejemplo, información de NetworkManager, udev, systemd, dispositivos, journald. /run/user/UID crea un subdirectorio por usuario logado para sus servicios (sockets, locks). Los ficheros .pid exponen el PID del proceso (p.ej. /run/crond.pid). /var/run y /var/lock siguen existiendo por retrocompatibilidad pero son enlaces simbólicos a /run. Al reiniciar, el tmpfs se desmonta y todo se pierde: no hay persistencia.

## Concepts covered

- [/run: información de tiempo de ejecución](../concepts/directorio-run.md)
- [tmpfs: sistema de ficheros en memoria](../concepts/tmpfs.md)
- [/var/run y /var/lock como enlaces a /run](../concepts/var-run-symlink.md)
- [/run/user/UID](../concepts/run-user.md)

## Entities

- [systemd](../entities/tools/systemd.md)
- [udev](../entities/tools/udev.md)

## Key moments

- **[0:00:21]** /run: información que describe el sistema desde que ha sido cargado
- **[0:00:36]** El problema: al inicio del arranque no está montado todo el árbol; parches con /dev y /var/run
- **[0:01:24]** Solución estandarizada: /run como tmpfs de primer nivel
- **[0:01:39]** Qué contiene: NetworkManager, udev, systemd, journald, /run/user/UID, ficheros .pid
- **[0:02:34]** /var/run y /var/lock: siguen existiendo como enlaces simbólicos a /run
- **[0:02:55]** Al reiniciar el tmpfs se desmonta: todo es volátil, no existe persistencia

## Transcript

[Raw transcript](../raw/directorio-run-linux-explained.md)
