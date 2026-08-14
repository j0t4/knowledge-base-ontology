---
type: "concept"
title: "Comunicación por sockets cifrada"
description: "Intercambio entre procesos/máquinas sobre TLS con socat y certificados OpenSSL, en lugar de netcat en texto plano que cualquiera puede falsificar."
tags: [sockets, ssl, seguridad]
videos: [how-to-unlock-sudo-on-your-linux-pc-using-your-mobile-fingerprint-termux-pam]
created: "2026-08-08"
updated: "2026-08-08"
---

# Comunicación por sockets cifrada

Intercambio entre procesos/máquinas sobre TLS con socat y certificados OpenSSL, en lugar de netcat en texto plano que cualquiera puede falsificar.

## Sources

- [How to Unlock SUDO on Your Linux PC Using Your Mobile Fingerprint (Termux + PAM)](../sources/how-to-unlock-sudo-on-your-linux-pc-using-your-mobile-fingerprint-termux-pam.md) - "[0:02:33] Netcat no implementa ningún tipo de seguridad, inyecta los datos en texto plano por toda la red. Cualquiera que esté usmeando tu wifi o que conozca el puerto de escucha podría falsificar un paquete con la palabra OK." · "[0:02:48] Vamos a securizar y cifrar de extremo a extremo la comunicación entre los scripts utilizando certificados SSL y SOCAT."
