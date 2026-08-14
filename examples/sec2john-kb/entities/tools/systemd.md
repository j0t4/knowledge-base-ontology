---
type: "entity"
subtype: "tools"
title: "systemd"
description: "El demonio de inicio y manager de servicios cuyo entorno vive en /etc."
tags: []
videos: [directorio-etc-linux-explained, directorio-home-linux-explained, directorio-run-linux-explained, directorio-var-linux-explained, init-in-linux-everything-about-the-first-process-in-the-system, ive-seen-the-systemd-code-its-been-deleted, linux-boot-sequence-linux-explained, linux-does-not-need-a-boot-manager-but-why-should-you-use-one, network-configuration-in-linux-from-scratch-networkmanager-netplan-systemd-ifupdown-ip-command, this-happens-when-you-start-linux-from-the-power-button-to-the-login]
created: "2026-08-08"
updated: "2026-08-08"
resource: "https://systemd.io/"
---

# systemd

El demonio de inicio y manager de servicios cuyo entorno vive en /etc.

## Related

- [Árbol de procesos y adopción de huérfanos](../../concepts/arbol-de-procesos.md)
- [Init (PID 1)](../../concepts/init.md)
- [systemd-networkd](../../concepts/systemd-networkd.md)
- [SysVinit y los niveles de arranque](../../concepts/sysvinit.md)

## Sources

- [Directorio /etc - Linux Explained](../../sources/directorio-etc-linux-explained.md) - "[0:00:20] Soy systemd, el demonio de inicio: reemplacé al tradicional init con controversia, y soy más que un demonio de inicio, soy un manager de servicios."
- [Directorio /home - Linux Explained](../../sources/directorio-home-linux-explained.md) - "[0:01:21] Alguien está limitando al usuario: es un demonio del sistema que se ha ido de madre."
- [Directorio /run - Linux Explained](../../sources/directorio-run-linux-explained.md) - "[0:00:36] Los programas que se inician muy al principio del arranque, como systemd o udev, necesitamos un sitio donde escribir algunas cosas, pero en ese punto del arranque no está montado todo el árbol de directorios para escritura."
- [Directorio /var - Linux Explained](../../sources/directorio-var-linux-explained.md) - "[0:02:30] Soy systemd journald, un componente de systemd."
- [INIT in Linux: Everything about the first process in the system](../../sources/init-in-linux-everything-about-the-first-process-in-the-system.md) - "[0:05:10] Hoy en día la mayoría de las distribuciones usan systemd como init, con sus unidades y sus targets, pero la idea de fondo es la misma: construir el espacio de usuario."
- [I've seen the Systemd code (It's been deleted)](../../sources/ive-seen-the-systemd-code-its-been-deleted.md) - "[0:04:01] Recientemente, System D, el gestor de servicios moderno que incluyen las distribuciones más comunes, ha decidido mover ficha e incluirlo en su código."
- [Linux Boot Sequence - Linux Explained](../../sources/linux-boot-sequence-linux-explained.md) - "[0:03:24] Los sistemas Linux modernos utilizan systemd, que es nuestro caso: soy systemd, el manager de servicios."
- [Linux does NOT need a boot manager (But why should you use one?)](../../sources/linux-does-not-need-a-boot-manager-but-why-should-you-use-one.md) - "[0:05:37] Systemd-boot originalmente se llamaba Gummiboot en 2012 y en 2015 se acabó integrando al gestor de procesos systemd."
- [Network configuration in Linux from scratch (NetworkManager, Netplan, systemd, ifupdown, ip command)](../../sources/network-configuration-in-linux-from-scratch-networkmanager-netplan-systemd-ifupdown-ip-command.md) - "[0:13:02] Systemd es un sistema de gestión de procesos del arranque y de otra serie de demonios y servicios que se ha popularizado mucho últimamente."
- [This happens when you start Linux (from the power button to the login)](../../sources/this-happens-when-you-start-linux-from-the-power-button-to-the-login.md) - "[0:07:52] Históricamente se le ha llamado init; hoy en la mayoría de sistemas se llama systemd, y su responsabilidad es organizar el arranque del sistema hasta llevarlo a un estado usable."
