---
type: "concept"
title: "journald y journalctl"
description: "El logger de systemd que guarda logs en binario con metadatos, se consultan con journalctl y no se leen directamente."
tags: [journald, journalctl, systemd, logs]
videos: [directorio-var-linux-explained]
created: "2026-08-08"
updated: "2026-08-08"
---

# journald y journalctl

El logger de systemd que guarda logs en binario con metadatos, se consultan con journalctl y no se leen directamente.

## Related

- [rsyslogd y /var/log](./rsyslog.md)

## Sources

- [Directorio /var - Linux Explained](../sources/directorio-var-linux-explained.md) - "[0:02:30] Soy systemd journald, me encargo de recopilar cierta información de log del sistema y agregarla a estos ficheros: son ficheros en binario, no los puedes leer directamente, utiliza el comando journalctl." · "[0:03:10] Mi información es claramente mejor: tiene metadatos, está en binario con lo cual es más segura, comprime mejor, está indexada y permite búsquedas más rápidas; mis fuentes van directamente contra el kernel, las de rsyslog dependen de un..."
