---
type: "concept"
title: "Glycin y el sandboxing de imágenes"
description: "Biblioteca de cargadores de imágenes que separa el proceso de decodificación del resto del sistema usando Bubblewrap, aislando los códecs de la imagen."
tags: [seguridad, sandboxing, bubblewrap, rust]
videos: [gnome-50-is-here]
created: "2026-08-08"
updated: "2026-08-08"
---

# Glycin y el sandboxing de imágenes

Biblioteca de cargadores de imágenes que separa el proceso de decodificación del resto del sistema usando Bubblewrap, aislando los códecs de la imagen.

## Related

- [Mutter como compositor Wayland puro](./mutter-wayland-puro.md)

## Sources

- [GNOME 50 is here](../sources/gnome-50-is-here.md) - "[0:03:10] ¿Qué es Glycing? Es una biblioteca de cargadores de imágenes que separa el proceso de decodificación del resto del sistema. Utiliza una tecnología de sandboxing llamada Babble Grap, que por cierto también se utiliza en el instalador de..." · "[0:03:47] Con esto le está diciendo, 'No compartas nada, ni la red, ni otros archivos, ni la identidad del usuario.' Vemos que hace un read only bind a user, user adep para que sean directorios que no puedan ser sobreescritos o escritos."
