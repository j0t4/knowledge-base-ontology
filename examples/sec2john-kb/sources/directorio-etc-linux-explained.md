---
type: "source"
title: "Directorio /etc - Linux Explained"
description: "Sketch que explica /etc: el directorio de los ficheros de configuración del sistema — systemd y sus scripts de inicio, shells, servicios, mime.types, profile, cron, configuraciones de Apache y red, y los ficheros de seguridad passwd, shadow y sudoers."
youtube_id: "qFEqOcRuT7E"
url: "https://www.youtube.com/watch?v=qFEqOcRuT7E"
slug: "directorio-etc-linux-explained"
published: "2025-02-23"
duration: "4:42"
recency_rank: 54
raw: "../raw/directorio-etc-linux-explained.md"
tags: [etc, directorios, configuracion, systemd, passwd, shadow, sudoers]
created: "2026-08-08"
updated: "2026-08-08"
---

# Directorio /etc - Linux Explained

El usuario visita /etc, donde están todos los ficheros de configuración del sistema. Personajes: systemd, el demonio de inicio (manager de servicios con estructura completa que describe cómo y cuándo corren los servicios; se controla con systemctl; ejecuta servicios en paralelo, gestiona dependencias, es el primer demonio en ejecutarse y el último en irse; sus scripts están en /etc/init.d y los runlevels en /etc/rc.d). Ficheros system-wide: shells (las únicas shells confiables: /bin/sh, /bin/bash, /usr/bin/bash, zsh), services (relación entre puertos y servicios: puerto 80 tcp = http, 8140 = puppet master; unos 300 servicios definidos), mime.types (extensiones de ficheros), profile (se lee al lanzar una shell), cron (obsesionado con el tiempo), configuraciones de Apache (apache2.conf) y de red (hosts, dominios, IPs). Ficheros de seguridad: passwd (información esencial de usuarios y logins), shadow (donde se almacenan los passwords, no legible por cualquiera) y sudoers (quién puede usar sudo; los permisos están puestos así por una razón).

## Concepts covered

- [/etc: configuración del sistema](../concepts/directorio-etc.md)
- [systemd y sus scripts en /etc](../concepts/etc-init-scripts.md)
- [Ficheros system-wide: services, shells, mime.types](../concepts/etc-services.md)
- [passwd, shadow y sudoers](../concepts/etc-seguridad.md)

## Entities

- [systemd](../entities/tools/systemd.md)
- [Apache](../entities/tools/apache.md)

## Key moments

- **[0:00:00]** /etc: los ficheros de configuración del sistema; systemd como demonio de inicio
- **[0:00:52]** Los scripts de systemd en /etc/init.d y runlevels en /etc/rc.d
- **[0:01:08]** Ficheros system-wide: shells, services (puertos), mime.types, profile, cron
- **[0:02:50]** Configuraciones de Apache y de red en /etc
- **[0:03:11]** Seguridad: passwd, shadow (passwords) y sudoers; permisos por una razón

## Transcript

[Raw transcript](../raw/directorio-etc-linux-explained.md)
