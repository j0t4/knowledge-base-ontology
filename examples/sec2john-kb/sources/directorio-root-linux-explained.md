---
type: "source"
title: "Directorio /root - Linux Explained"
description: "Sketch que explica /root: el home del usuario root, privado y de solo acceso para él, donde guarda scripts, ficheros de trabajo y zonas de pruebas; la trama gira en torno a un demonio que planea anular a root y a los sudoers."
youtube_id: "W6rI_S6WVPs"
url: "https://www.youtube.com/watch?v=W6rI_S6WVPs"
slug: "directorio-root-linux-explained"
published: "2025-03-27"
duration: "5:03"
recency_rank: 42
raw: "../raw/directorio-root-linux-explained.md"
tags: [root, directorios, home, demonio, servicios, sketch]
created: "2026-08-08"
updated: "2026-08-08"
---

# Directorio /root - Linux Explained

El usuario (user) intenta entrar en /root y descubre que es de acceso exclusivo para root: es el home del superusuario, con sus ficheros, ejecutables y una zona de pruebas para paquetes descargados de internet. Todos los usuarios tienen su propio home, pero /root es privado. La trama: un fichero intruso se llevó el script sudoers.sh; el plan del demonio tiene tres partes — deshabilitar a root, ejecutar el script para dejar al sudoer sin esa capacidad, y convertirse en un demonio persistente con permisos periódicos, creando los ficheros para envolverse como servicio que se lanza con cada inicio del sistema, y habilitarlo. Al final se descubre que la shell perdida está en /tmp y que el demonio está programado para inmovilizar a cualquier usuario con permisos de root cada cierto tiempo.

## Concepts covered

- [/root: el home de root](../concepts/directorio-root.md)
- [Servicio persistente que se lanza al inicio](../concepts/servicio-persistente.md)

## Entities

- [root](../entities/people/root.md)

## Key moments

- **[0:00:00]** /root: acceso exclusivo para root, el home del superusuario
- **[0:00:35]** Todos los usuarios tienen un home; /root contiene scripts, ejecutables y zona de pruebas
- **[0:01:30]** El plan: deshabilitar a root, ejecutar el script contra el sudoer
- **[0:02:44]** Convertirse en demonio: permisos periódicos, ficheros de servicio persistente y habilitarlo
- **[0:04:42]** El demonio está programado para inmovilizar usuarios con permisos de root cada cierto tiempo

## Transcript

[Raw transcript](../raw/directorio-root-linux-explained.md)
