---
type: "concept"
title: "Cgroups (control groups)"
description: "Mecanismo del kernel que agrupa procesos y les asigna límites estrictos de recursos: CPU, memoria y número de procesos."
tags: [kernel, recursos, aislamiento]
videos: [i-detonate-a-suspicious-binary-in-a-native-linux-container]
created: "2026-08-08"
updated: "2026-08-08"
---

# Cgroups (control groups)

Mecanismo del kernel que agrupa procesos y les asigna límites estrictos de recursos: CPU, memoria y número de procesos.

## Related

- [Namespaces](./namespaces.md)
- [Límites del sandboxing nativo](./linux-sandboxing-limits.md)
- [OOM Killer](./oom-killer.md)

## Sources

- [I detonate a suspicious binary in a native Linux container](../sources/i-detonate-a-suspicious-binary-in-a-native-linux-container.md) - "[0:07:50] Los C groups o control groups son los grilletes físicos, controlan lo que el binario puede consumir. Control Groups es una característica nativa de il kernel de Linux que permite agrupar procesos y asignarles límites estrictos de..." · "[0:08:42] estoy definiendo que para nuestra jaula binario de este grupo solamente podrá utilizar 10 milsegundos por cada ciclo de 100 milisegundos. Es decir, que el rendimiento va a ir al 10%." · "[0:08:59] si se pasa de los 50 meg de RAM por cualquier razón, nuestro asesino de procesos, el OM Killer, lo va a matar."
