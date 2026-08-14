---
type: "source"
title: "Copia de ficheros entre máquinas linux con rsync"
description: "rsync: utilidad de copia de ficheros y directorios famosa por su transmisión delta (solo envía diferencias); se usa con SSH en modo push o pull, con opciones como -avz, -c (checksum) y -u (update), ideal para backups y mirroring."
youtube_id: "0_W-E7deuRk"
url: "https://www.youtube.com/watch?v=0_W-E7deuRk"
slug: "copia-de-ficheros-entre-mquinas-linux-con-rsync"
published: "2024-12-11"
duration: "4:56"
recency_rank: 69
raw: "../raw/copia-de-ficheros-entre-mquinas-linux-con-rsync.md"
tags: [rsync, copias, backup, ssh, sincronizacion, mirroring]
created: "2026-08-08"
updated: "2026-08-08"
---

# Copia de ficheros entre máquinas linux con rsync

Tutorial de rsync, la utilidad de copia de ficheros (generalmente directorios completos y de forma remota, aunque también local) famosa por su transmisión delta: enviar solamente las diferencias entre los ficheros de origen y de destino. Su uso más extendido: backups, sincronización de directorios o mirroring. Dos maneras de usar rsync en remoto: (1) con una shell remota SSH que permita acceder al destino, o (2) llamando al demonio rsync corriendo en la máquina de destino mediante TCP. Uso básico: rsync opciones origen destino. En remoto: pull (rsync opciones user@host:ruta → local) o push (rsync opciones local → user@host:ruta). Ejemplo de push: rsync -avz (modo archivo: -a con -r, -l, -p; -v verbose; -z compresión) del directorio origen al destino user@IP:/home/user/documentos/. Tras borrar un directorio en destino, al reejecutar solo envía lo que falta: rsync usa por defecto un check rápido (tamaño y fecha de modificación); con -c hace un checksum archivo por archivo, más preciso pero más lento por las operaciones de E/S. Ejemplo de pull: traer un fichero concreto del origen remoto al local. Otras opciones: -u (update, saltarse archivos modificados en destino), conservación de permisos, enlaces simbólicos, atributos extendidos y ACLs, eliminar ficheros extraños en destino, incluir/excluir por patrón (--exclude '*.log'), barra de progreso, etc.

## Concepts covered

- [rsync](../concepts/rsync.md)
- [Push y pull con rsync](../concepts/rsync-push-pull.md)
- [Check rápido vs -c checksum](../concepts/rsync-checksum.md)

## Entities

- [rsync](../entities/tools/rsync.md)

## Key moments

- **[0:00:00]** rsync: copia de ficheros con transmisión delta; backups y mirroring
- **[0:00:33]** Dos modos remotos: shell SSH o demonio rsync por TCP; pull vs push
- **[0:01:21]** Ejemplo de push con -avz: modo archivo, verbose y compresión
- **[0:02:25]** Check rápido (tamaño y fecha) vs -c checksum: más preciso pero más lento
- **[0:03:30]** Ejemplo de pull: traer un fichero concreto del remoto al local
- **[0:03:52]** Otras opciones: -u update, permisos, enlaces, ACLs, --exclude, progreso

## Transcript

[Raw transcript](../raw/copia-de-ficheros-entre-mquinas-linux-con-rsync.md)
