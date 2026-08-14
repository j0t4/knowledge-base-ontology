---
type: "concept"
title: "Inmutabilidad como paradigma"
description: "Arquitectura de sistema de archivos donde el sistema base (especialmente /usr) está montado como solo lectura, separando los archivos críticos de los datos personales."
tags: [inmutabilidad, arquitectura, filesystem]
videos: [unchanging-distros-are-they-for-you-with-proofs]
created: "2026-08-08"
updated: "2026-08-08"
---

# Inmutabilidad como paradigma

Arquitectura de sistema de archivos donde el sistema base (especialmente /usr) está montado como solo lectura, separando los archivos críticos de los datos personales.

## Related

- [OSTree](./ostree.md)
- [Actualizaciones atómicas](./actualizaciones-atomicas.md)

## Sources

- [Unchanging distros: Are they for you? (with proofs)](../sources/unchanging-distros-are-they-for-you-with-proofs.md) - "[0:00:46] La inmutabilidad en Linux se refiere a la arquitectura del sistema de archivos. En una distro tradicional como Devian o Arch. El sistema de archivos es un conjunto de ficheros que tú como usuario root puedes modificar, mover o borrar a..." · "[0:01:21] Técnicamente esto se logra montando el directorio raíz, específicamente el directorio/user, como solo lectura. Esto crea una separación real entre los archivos críticos del sistema y tus datos personales."
