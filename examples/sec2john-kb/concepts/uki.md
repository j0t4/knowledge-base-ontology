---
type: "concept"
title: "Unified Kernel Images (UKI)"
description: "Un único ejecutable .efi que empaqueta el cargador UEFI stub, el kernel, el initramfs y la cmdline; más seguro, limpio y con menos configuración."
tags: [uki, uefi, kernel]
videos: [systemd-boot-gua-total]
created: "2026-08-08"
updated: "2026-08-08"
---

# Unified Kernel Images (UKI)

Un único ejecutable .efi que empaqueta el cargador UEFI stub, el kernel, el initramfs y la cmdline; más seguro, limpio y con menos configuración.

## Related

- [systemd-boot, el velocista](./systemd-boot.md)

## Tools

- [systemd-boot](../entities/tools/systemd-boot.md)

## Sources

- [Systemd-boot Guía Total](../sources/systemd-boot-gua-total.md) - "[0:38:09] Si pudiéramos empaquetar todo esto que hemos visto en un único fichero, así no necesitaríamos tantos ficheros de configuración diseminados por ahí para configurar nuestras entradas del arranque... utilizando Uki o Unified Kernel Images." · "[0:38:27] El cargador de arranque simplemente ve estos archivos pun ejecutables en la partición de arranque y nos los ofrece en el menú. Es una integración grácil, amable, entre el hardware del sistema y el software."
