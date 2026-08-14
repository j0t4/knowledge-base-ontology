---
type: "concept"
title: "rsyslogd y /var/log"
description: "El demonio de logging clásico que recopila mensajes del sistema a través del socket /dev/log y los reparte en ficheros."
tags: [rsyslog, logs, dev-log]
videos: [directorio-var-linux-explained]
created: "2026-08-08"
updated: "2026-08-08"
---

# rsyslogd y /var/log

El demonio de logging clásico que recopila mensajes del sistema a través del socket /dev/log y los reparte en ficheros.

## Related

- [/var: datos variables](./directorio-var.md)
- [journald y journalctl](./journald.md)

## Sources

- [Directorio /var - Linux Explained](../sources/directorio-var-linux-explained.md) - "[0:00:52] Soy rsyslogd, el demonio que se encarga de recopilar información del sistema y alimentar a mis chicos: auth.log es información de seguridad, intentos de login y de sudo; daemon.log la traza de los demonios; wtmp el registro de cada..." · "[0:01:27] Estoy conectado a un socket del sistema en /dev/log: en él escriben los procesos en ejecución, yo monitoreo ese socket y transfiero la información al log destino correspondiente."
