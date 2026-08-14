---
type: "concept"
title: "Cadenas PAM con fallback"
description: "Con 'auth sufficient' un módulo PAM concede acceso si tiene éxito pero deja pasar a la siguiente forma de autenticación (la contraseña) si falla."
tags: [pam, autenticacion]
videos: [how-to-unlock-sudo-on-your-linux-pc-using-your-mobile-fingerprint-termux-pam]
created: "2026-08-08"
updated: "2026-08-08"
---

# Cadenas PAM con fallback

Con 'auth sufficient' un módulo PAM concede acceso si tiene éxito pero deja pasar a la siguiente forma de autenticación (la contraseña) si falla.

## Related

- [PAM (Pluggable Authentication Modules)](./pam.md)

## Tools

- [PAM](../entities/tools/pam.md)

## Sources

- [How to Unlock SUDO on Your Linux PC Using Your Mobile Fingerprint (Termux + PAM)](../sources/how-to-unlock-sudo-on-your-linux-pc-using-your-mobile-fingerprint-termux-pam.md) - "[0:12:08] Out suficient panxec.sso So que es el módulo que hemos escogido... Es importante utilizar la palabra suficient porque cuando tengamos el okay de la huella de dactilar te va a dar el acceso directamente." · "[0:12:23] si el script falla porque cancelamos, porque no lo hacemos bien, no ponemos bien la huella, entonces hacemos un fall back a la siguiente forma de autenticación, que es proporcionar la contraseña de sudo de toda la vida."
