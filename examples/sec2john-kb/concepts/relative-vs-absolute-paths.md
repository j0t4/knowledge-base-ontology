---
type: "concept"
title: "Rutas relativas vs absolutas en enlaces"
description: "Regla de oro: si el enlace simbólico va a vivir en una carpeta distinta de su destino, usa rutas absolutas; las relativas se resuelven desde la posición del enlace y se rompen al moverlo."
tags: [paths, filesystem]
videos: [linux-links-most-people-get-confused-by-this-you-wont]
created: "2026-08-08"
updated: "2026-08-08"
---

# Rutas relativas vs absolutas en enlaces

Regla de oro: si el enlace simbólico va a vivir en una carpeta distinta de su destino, usa rutas absolutas; las relativas se resuelven desde la posición del enlace y se rompen al moverlo.

## Related

- [Soft links (symlinks)](./soft-links.md)

## Sources

- [Linux Links. Most people get confused by this (you won't)](../sources/linux-links-most-people-get-confused-by-this-you-wont.md) - "[0:07:45] regla de oro, cuando el enlace vaya a estar en una carpeta distinta a la tuya, usamos rutas absolutas, es decir, desde la raíz del sistema."
