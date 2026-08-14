---
type: "source"
title: "Directorio /var - Linux Explained"
description: "Sketch que explica /var: el directorio de los datos variables, a menudo montado en otra partición; /var/log con rsyslogd y journald (logs binarios con journalctl), logrotate, spool, /var/lib con estado de aplicaciones y /var/tmp que persiste reinicios a diferencia de /tmp."
youtube_id: "r8w_pCy77BI"
url: "https://www.youtube.com/watch?v=r8w_pCy77BI"
slug: "directorio-var-linux-explained"
published: "2025-03-03"
duration: "5:34"
recency_rank: 50
raw: "../raw/directorio-var-linux-explained.md"
tags: [var, directorios, logs, rsyslog, journald, logrotate, spool]
created: "2026-08-08"
updated: "2026-08-08"
---

# Directorio /var - Linux Explained

El usuario visita /var, donde destinan los ficheros cuyo contenido es variable; el administrador lo monta en otra partición para no tener problemas de espacio. Contenido: /var/log, con rsyslogd, el demonio que recopila información del sistema — auth.log (seguridad: intentos de login y sudo), daemon.log (traza de los demonios), wtmp (registro de cada login), kern.log (errores y avisos del kernel), syslog (mensajes generales); rsyslogd está conectado a un socket del sistema en /dev/log donde escriben los procesos. La rotación de logs la hace logrotate según cuotas. journald, componente de systemd, recopila logs en ficheros binarios que no se leen directamente: se usa journalctl (p.ej. journalctl -b). journald presume de metadatos, mejor compresión, indexación y búsquedas más rápidas, y fuentes directas contra el kernel, aunque no puede enviar logs por red a un log centralizado como rsyslog. También hay spool (datos en espera de procesamiento, p.ej. spool de impresora), /var/lib (ficheros de estado de aplicaciones, como los de crash de Emacs), y /var/tmp, donde los ficheros persisten a un reinicio, a diferencia de /tmp que se limpia.

## Concepts covered

- [/var: datos variables](../concepts/directorio-var.md)
- [rsyslogd y /var/log](../concepts/rsyslog.md)
- [journald y journalctl](../concepts/journald.md)
- [logrotate](../concepts/logrotate.md)
- [/var/tmp vs /tmp](../concepts/var-tmp-vs-tmp.md)

## Entities

- [systemd](../entities/tools/systemd.md)
- [Emacs](../entities/tools/emacs.md)

## Key moments

- **[0:00:33]** /var: ficheros de contenido variable, montado en otra partición para no agotar el espacio
- **[0:00:52]** /var/log: rsyslogd y sus ficheros (auth.log, daemon.log, wtmp, kern.log, syslog); socket en /dev/log
- **[0:01:27]** logrotate: rotación de logs según cuota de tamaño
- **[0:02:30]** journald: logs binarios de systemd, se leen con journalctl; ventajas frente a rsyslog
- **[0:03:25]** Spool: datos en espera de procesamiento, p.ej. cola de impresora
- **[0:04:06]** /var/lib: estado de aplicaciones (ficheros de crash); /var/tmp persiste reinicios, /tmp no

## Transcript

[Raw transcript](../raw/directorio-var-linux-explained.md)
