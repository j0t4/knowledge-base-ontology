---
type: "concept"
title: "Estructura de /sys: block, bus, class, devices, module, power"
description: "Los subdirectorios esenciales de sysfs: dispositivos de bloques, buses, categorías, todos los dispositivos físicos, módulos y alimentación."
tags: [sys, directorios, dispositivos]
videos: [directorio-sys-linux-explained]
created: "2026-08-08"
updated: "2026-08-08"
---

# Estructura de /sys: block, bus, class, devices, module, power

Los subdirectorios esenciales de sysfs: dispositivos de bloques, buses, categorías, todos los dispositivos físicos, módulos y alimentación.

## Related

- [/sys (sysfs)](./sysfs.md)

## Sources

- [Directorio /sys- Linux Explained](../sources/directorio-sys-linux-explained.md) - "[0:03:14] El directorio block contiene enlaces simbólicos a cada dispositivo de bloques descubierto: ahí están los loop, donde se montan ficheros que contienen sistemas de ficheros como una ISO, sda es el disco duro y sr0 el lector de CDs." · "[0:03:32] El directorio bus contiene subdirectorios para cada tipo de bus registrado en el kernel: en nuestro sistema, siendo un PC, vemos usb, puerto serie e i2c y pci; todos tienen dos directorios: devices y drivers." · "[0:04:09] En devices se mapean todos los dispositivos físicos descubiertos en los diferentes tipos de bus, representados como componentes eléctricos; hay dos excepciones: dispositivos de plataforma y dispositivos del sistema, como la CPU."
