---
type: "concept"
title: "Namespaces"
description: "Dimensiones paralelas del kernel que aíslan recursos globales (mount, UTS, IPC, red, PID) para que un proceso vea un mundo propio."
tags: [kernel, aislamiento, contenedores]
videos: [i-detonate-a-suspicious-binary-in-a-native-linux-container]
created: "2026-08-08"
updated: "2026-08-08"
---

# Namespaces

Dimensiones paralelas del kernel que aíslan recursos globales (mount, UTS, IPC, red, PID) para que un proceso vea un mundo propio.

## Related

- [Cgroups (control groups)](./cgroups.md)
- [chroot](./chroot.md)
- [Límites del sandboxing nativo](./linux-sandboxing-limits.md)

## Sources

- [I detonate a suspicious binary in a native Linux container](../sources/i-detonate-a-suspicious-binary-in-a-native-linux-container.md) - "[0:04:10] Para que el binario no tenga visibilidad del sistema anfitrión, tenemos que pedirle al kernel que cree una dimensión paralela donde las reglas de visibilidad cambien. Esta dimensión paralela en el kernel se conoce como un namespace o..." · "[0:05:13] UTS, es el que permite cambiar el host name dentro del contenedor sin cambiar el nombre de tu máquina real."
