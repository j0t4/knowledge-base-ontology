---
type: "concept"
title: "Partición XBOOTLDR"
description: "Partición de arranque extendida de al menos 1 GB desarrollada por Systemd para alojar kernels e initramfs cuando la ESP es demasiado pequeña (ej. 100 MB de Windows)."
tags: [particiones, uefi, multiboot]
videos: [systemd-boot-gua-total]
created: "2026-08-08"
updated: "2026-08-08"
---

# Partición XBOOTLDR

Partición de arranque extendida de al menos 1 GB desarrollada por Systemd para alojar kernels e initramfs cuando la ESP es demasiado pequeña (ej. 100 MB de Windows).

## Related

- [systemd-boot, el velocista](./systemd-boot.md)

## Tools

- [systemd-boot](../entities/tools/systemd-boot.md)

## Sources

- [Systemd-boot Guía Total](../sources/systemd-boot-gua-total.md) - "[0:06:56] Creamos una segunda partición de arranque, una partición extendida llamada Xboot LDR Xboot Loader. Esa partición de 1 GB nos va a permitir funcionar como una partición extendida de la I original y ahí sí vamos a poder incluir nuestros..." · "[0:15:20] Le damos el tipo o el alias y aquí lo va a entender cuando le pongamos Xboot LDR, porque no es un nombre que me he inventado, sino que existe como tal. Ha transformado Microsoft Basic Data a Linux Extended Boot."
