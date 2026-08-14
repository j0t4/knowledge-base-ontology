---
type: "source"
title: "Directorio /sys- Linux Explained"
description: "Sketch que explica /sys (sysfs): un sistema de ficheros virtual en memoria conectado al kernel que expone al espacio de usuario los dispositivos de hardware, sus controladores y atributos, a través del modelo de dispositivos del kernel."
youtube_id: "tcabny2S4Qg"
url: "https://www.youtube.com/watch?v=tcabny2S4Qg"
slug: "directorio-sys-linux-explained"
published: "2025-02-28"
duration: "5:08"
recency_rank: 51
raw: "../raw/directorio-sys-linux-explained.md"
tags: [sys, sysfs, kernel, hardware, drivers, udev, directorios]
created: "2026-08-08"
updated: "2026-08-08"
---

# Directorio /sys- Linux Explained

El usuario visita /sys, presentado por sysfs, el sistema de ficheros virtual que habita el directorio. Está directamente conectado con el kernel y su propósito es exponer información de dispositivos de hardware y sus controladores al espacio de usuario, mediante el modelo de dispositivos que ofrece el kernel: objetos, atributos y relaciones, representados como directorios, ficheros regulares y enlaces simbólicos. Al ser virtual reside enteramente en memoria; se monta en /sys durante el boot según /etc/fstab, aunque técnicamente se podría montar en cualquier lugar. Consumidores: procesos, aplicaciones, demonios; udev es el más frecuente — busca información del hardware para crear lo necesario en /dev según sus reglas. Estructura: /sys/block (enlaces a dispositivos de bloques: loop, sda, sr0), /sys/bus (por tipo de bus: usb, pci, i2c, con devices y drivers), /sys/class (categorización por tipo: gráficos, input, impresoras, temperatura), /sys/devices (todos los dispositivos físicos descubiertos, como componentes eléctricos, con excepciones como plataforma y sistema: la CPU), /sys/module (módulos cargados) y /sys/power (alimentación, estados de suspensión). Algunos ficheros de parámetros de drivers pueden alterarse escribiendo en ellos.

## Concepts covered

- [/sys (sysfs)](../concepts/sysfs.md)
- [El modelo de dispositivos del kernel](../concepts/modelo-dispositivos.md)
- [Estructura de /sys: block, bus, class, devices, module, power](../concepts/sys-bus-class.md)
- [udev como consumidor de /sys](../concepts/udev.md)

## Entities

- [udev](../entities/tools/udev.md)

## Key moments

- **[0:00:41]** sysfs: sistema de ficheros virtual conectado al kernel; expone hardware y controladores
- **[0:01:15]** Virtual y en memoria; se monta en /sys según /etc/fstab
- **[0:01:42]** udev como consumidor principal: crea lo necesario en /dev desde esta información
- **[0:02:56]** Modelo de dispositivos: objetos, atributos y relaciones → directorios, ficheros y enlaces
- **[0:03:14]** /sys/block (loop, sda, sr0) y /sys/bus (usb, pci) con devices y drivers
- **[0:03:48]** /sys/class, /sys/devices, /sys/module y /sys/power; parámetros alterables

## Transcript

[Raw transcript](../raw/directorio-sys-linux-explained.md)
