---
type: "concept"
title: "Binarios estáticos vs dinámicos"
description: "Un binario estático es autocontenido (no necesita librerías del sistema); uno dinámico requiere las .so que ldd muestra."
tags: [binarios, compilacion]
videos: [i-detonate-a-suspicious-binary-in-a-native-linux-container]
created: "2026-08-08"
updated: "2026-08-08"
---

# Binarios estáticos vs dinámicos

Un binario estático es autocontenido (no necesita librerías del sistema); uno dinámico requiere las .so que ldd muestra.

## Sources

- [I detonate a suspicious binary in a native Linux container](../sources/i-detonate-a-suspicious-binary-in-a-native-linux-container.md) - "[0:02:27] este binario es un compilado estático, es decir, contiene todo lo necesario para ejecutarse de forma independiente. Es un autocenido y por ello es más pesado, casi 1 MB. Si fuera dinámico, necesitaría librerías del sistema operativo."
