---
type: "concept"
title: "systemd-homed"
description: "Servicio de Systemd que gestiona los directorios home como volúmenes autónomos cifrados (LUKS2), con cifrado en reposo e invisibilidad ante root."
tags: [systemd, cifrado, home, privacidad]
videos: [gnome-50-is-here]
created: "2026-08-08"
updated: "2026-08-08"
---

# systemd-homed

Servicio de Systemd que gestiona los directorios home como volúmenes autónomos cifrados (LUKS2), con cifrado en reposo e invisibilidad ante root.

## Related

- [Glycin y el sandboxing de imágenes](./glycin-sandboxing.md)

## Sources

- [GNOME 50 is here](../sources/gnome-50-is-here.md) - "[0:06:41] Es un servicio de system D que gestiona los directorios personales en home como volúmenes autónomos. En lugar de que tus datos de home sean un directorio en el disco, System de Home los empaqueta en un volumen cifrado, generalmente Lux 2." · "[0:09:36] La información del usuario cuando no se está utilizando, cuando el usuario no está logado, está cifrada. El sistema utiliza el password del usuario como la llave decifrado. Sin esa contraseña, el kernel no es capaz de descifrar el volumen."
