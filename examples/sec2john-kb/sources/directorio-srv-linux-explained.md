---
type: "source"
title: "Directorio /srv - Linux Explained"
description: "Sketch que explica /srv: el directorio que contiene los datos que el sistema sirve a terceros (web, FTP, Samba, CGI), organizado por protocolo, y cómo el estándar moderno ha desplazado a /var/www."
youtube_id: "9ZU9Kt2PAfo"
url: "https://www.youtube.com/watch?v=9ZU9Kt2PAfo"
slug: "directorio-srv-linux-explained"
published: "2025-03-24"
duration: "4:55"
recency_rank: 43
raw: "../raw/directorio-srv-linux-explained.md"
tags: [srv, directorios, fhs, servidores, web, ftp]
created: "2026-08-08"
updated: "2026-08-08"
---

# Directorio /srv - Linux Explained

El usuario visita /srv, en plenas obras: es el directorio que contiene o debe contener los datos específicos que este sistema sirve a terceros — servidores web, FTP, Samba, scripts CGI. Aunque históricamente se usaba /var/www para el servidor web, el estándar actual (FHS) ordena situar en /srv los datos de todos los servicios, de solo lectura, escritura o scripts, organizados por protocolo (srv/ftp, srv/http). Los datos personales del usuario no deben quedarse en su home si son para compartir. La trama: los ficheros de /srv se sublevan, y el script que otorga o retira permisos de sudo a los usuarios privilegiados es robado por el intruso.

## Concepts covered

- [/srv: datos servidos a terceros](../concepts/directorio-srv.md)

## Entities

- [Apache](../entities/tools/apache.md)

## Key moments

- **[0:00:23]** /srv: datos que el sistema sirve a terceros (web, FTP, Samba, CGI)
- **[0:00:39]** El estándar moderno: /var/www era antes; ahora los datos de todos los servicios van en /srv
- **[0:01:02]** Organización por protocolo: /srv/ftp, /srv/http; lo compartido no debe quedarse en el home
- **[0:03:54]** El script que otorga o retira permisos de sudo es robado del directorio

## Transcript

[Raw transcript](../raw/directorio-srv-linux-explained.md)
