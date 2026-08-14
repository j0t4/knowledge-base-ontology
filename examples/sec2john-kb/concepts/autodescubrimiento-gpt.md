---
type: "concept"
title: "Autodescubrimiento de particiones (systemd-gpt-auto-generator)"
description: "Systemd escanea la tabla de particiones buscando el GUID de tipo Linux root (8304) y monta la partición sin necesidad de root= en la cmdline."
tags: [gpt, guid, systemd, particiones]
videos: [systemd-boot-gua-total]
created: "2026-08-08"
updated: "2026-08-08"
---

# Autodescubrimiento de particiones (systemd-gpt-auto-generator)

Systemd escanea la tabla de particiones buscando el GUID de tipo Linux root (8304) y monta la partición sin necesidad de root= en la cmdline.

## Related

- [Unified Kernel Images (UKI)](./uki.md)
- [dracut vs initramfs-tools](./dracut.md)

## Sources

- [Systemd-boot Guía Total](../sources/systemd-boot-gua-total.md) - "[1:00:17] Esto quiere decir que si tu partición raíz tiene el GUID correcto, el gestor de arranque va a ser capaz de encontrarla, montarla y proseguir el arranque. Solamente tenemos que marcar la partición con el GUID correcto." · "[1:01:34] Vamos a hacer SG disk y vamos a decir la partición devian tiene que ser de tipo 8304. Eso nos la va a convertir en lo siguiente, Linux root. Con este identificador y este ID, system debot va a ser capaz de escanear las particiones."
