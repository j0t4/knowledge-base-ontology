---
type: "concept"
title: "Tres niveles de error en systemd-boot"
description: "Diagnóstico de fallos de arranque: nivel BIOS/UEFI (no aparece el menú, NVRAM), nivel bootloader (faltan entradas, /loader/entries) y nivel kernel (panic, UUID mal)."
tags: [diagnostico, recuperacion, uefi, kernel]
videos: [systemd-boot-gua-total]
created: "2026-08-08"
updated: "2026-08-08"
---

# Tres niveles de error en systemd-boot

Diagnóstico de fallos de arranque: nivel BIOS/UEFI (no aparece el menú, NVRAM), nivel bootloader (faltan entradas, /loader/entries) y nivel kernel (panic, UUID mal).

## Related

- [systemd-boot, el velocista](./systemd-boot.md)

## Tools

- [systemd-boot](../entities/tools/systemd-boot.md)

## Sources

- [Systemd-boot Guía Total](../sources/systemd-boot-gua-total.md) - "[0:44:54] Existen tres niveles de error en system debut, el nivel de BIOS o Wi-Fi. No veo el menú. El error está en la NV RAM o en el orden de la placa base." · "[0:45:11] El segundo nivel es nivel bootloader. Veo el menú, pero me faltan entradas... Y por tercero y último el error a nivel de kernel. Elige una opción y sale un kernel panic."
