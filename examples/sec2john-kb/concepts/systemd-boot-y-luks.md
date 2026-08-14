---
type: "concept"
title: "systemd-boot con cifrado LUKS"
description: "systemd-boot no sabe desencriptar discos; el kernel e initramfs deben estar en una partición sin cifrar y el initramfs con módulo crypt pide la passphrase al arrancar."
tags: [luks, cifrado, systemd-boot, cryptsetup]
videos: [systemd-boot-gua-total]
created: "2026-08-08"
updated: "2026-08-08"
---

# systemd-boot con cifrado LUKS

systemd-boot no sabe desencriptar discos; el kernel e initramfs deben estar en una partición sin cifrar y el initramfs con módulo crypt pide la passphrase al arrancar.

## Related

- [dracut vs initramfs-tools](./dracut.md)

## Sources

- [Systemd-boot Guía Total](../sources/systemd-boot-gua-total.md) - "[1:06:56] System de Boot es extremadamente simple y no sabe desencriptar discos. A diferencia de group, que sí que puede leer particiones encriptadas, aunque eso sí, lentamente, system debot necesita que el kernel y init RAM FS estén en una..." · "[1:13:47] Vamos a ponerle root, pero sí hay que indicarle rd.lux. Name igual uid de SDA6. El nombre que le dimos, Devian Crypt."
