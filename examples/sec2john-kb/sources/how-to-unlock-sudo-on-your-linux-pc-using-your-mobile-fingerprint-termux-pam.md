---
type: "source"
title: "How to Unlock SUDO on Your Linux PC Using Your Mobile Fingerprint (Termux + PAM)"
description: "El lector de huellas de un móvil Android viejo puede autenticar sudo en tu PC Linux enganchando un script bash cifrado al módulo PAM."
youtube_id: "gPDoHMVg14I"
url: "https://www.youtube.com/watch?v=gPDoHMVg14I"
slug: "how-to-unlock-sudo-on-your-linux-pc-using-your-mobile-fingerprint-termux-pam"
published: "2026-07-21"
duration: "15:00"
recency_rank: 3
raw: "../raw/how-to-unlock-sudo-on-your-linux-pc-using-your-mobile-fingerprint-termux-pam.md"
tags: [pam, autenticacion, termux, socat, ssl, bash]
created: "2026-08-08"
updated: "2026-08-08"
---

# How to Unlock SUDO on Your Linux PC Using Your Mobile Fingerprint (Termux + PAM)

Proyecto completo de cacharreo: usar el lector de huellas de un Xiaomi Mi A2 (2018) con Termux como segundo factor para sudo en un PC Linux (Pop!_OS). La arquitectura: un script bash en el móvil (mobile_secure.sh) escucha en un puerto vía socat con TLS y despierta el lector (termux-fingerprint) al recibir la señal 'rec'; un script en el PC (check_fingerprint.sh) se ejecuta como módulo PAM (pam_exec) en la configuración de sudo, envía la petición y espera OK/fail con timeout de 15s. La comunicación se cifra extremo a extremo con certificados OpenSSL + socat (descartando netcat por enviar texto plano). Clave: la palabra 'sufficient' en la regla PAM da acceso directo con la huella pero hace fallback a la contraseña si falla. Configuración del móvil: wakelock, pantalla siempre encendida, termux-boot para arrancar el script al reiniciar, IPs fijas por MAC en el router.

## Concepts covered

- [PAM (Pluggable Authentication Modules)](../concepts/pam.md)
- [Cadenas PAM con fallback](../concepts/pam-fallback-authentication.md)
- [Comunicación por sockets cifrada](../concepts/secure-socket-communication.md)

## Entities

- [Termux](../entities/tools/termux.md)
- [socat](../entities/tools/socat.md)
- [OpenSSL](../entities/tools/openssl.md)
- [PAM](../entities/tools/pam.md)
- [ADB (Android Debug Bridge)](../entities/tools/adb.md)

## Key moments

- **[0:00:20]** Demo: sudo pide huella, notificación en el móvil, autenticación con el dedo
- **[0:02:19]** Por qué no netcat: texto plano, cualquiera puede falsificar el OK; se usa SSL + socat
- **[0:03:05]** Generación de certificados con OpenSSL para PC y móvil
- **[0:04:32]** Script del móvil: while + socat TLS, termux-fingerprint, sendback con openssl
- **[0:09:08]** Script del PC: check_fingerprint.sh con timeout de 15s y fichero temporal en /dev/shm
- **[0:11:49]** PAM: regla 'auth sufficient pam_exec.so' en /etc/pam.d/sudo con fallback a contraseña
- **[0:13:10]** Prueba de fuego: sudo whoami con huella y caso de fallo
- **[0:14:02]** Extensible al login (GDM/SSDM/LightDM) pero no recomendado: riesgo de quedarse fuera

## Transcript

[Raw transcript](../raw/how-to-unlock-sudo-on-your-linux-pc-using-your-mobile-fingerprint-termux-pam.md)
