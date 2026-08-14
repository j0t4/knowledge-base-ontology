---
type: "concept"
title: "System calls (syscalls)"
description: "El único canal legal entre un proceso y el kernel: un binario traduce sus instrucciones en llamadas al sistema que fluyen hacia el kernel."
tags: [kernel, procesos]
videos: [i-detonate-a-suspicious-binary-in-a-native-linux-container, te-explicaron-bien-lo-que-es-un-proceso-en-linux]
created: "2026-08-08"
updated: "2026-08-08"
---

# System calls (syscalls)

El único canal legal entre un proceso y el kernel: un binario traduce sus instrucciones en llamadas al sistema que fluyen hacia el kernel.

## Related

- [Límites del sandboxing nativo](./linux-sandboxing-limits.md)
- [Proceso](./process.md)
- [fork → exec → wait → exit](./fork-exec-wait-exit.md)

## Sources

- [I detonate a suspicious binary in a native Linux container](../sources/i-detonate-a-suspicious-binary-in-a-native-linux-container.md) - "[0:01:04] las instrucciones se traducen en llamadas al sistema que fluyen hacia el kernel."
- [¿Te explicaron bien lo que es un proceso en Linux?](../sources/te-explicaron-bien-lo-que-es-un-proceso-en-linux.md) - "[0:03:57] La única forma legal de que un proceso pueda hablar con el kernel es a través de lo que se denominan llamadas al sistema o sis calls." · "[0:04:19] son en esencia las únicas ventanas que tiene el proceso para pedirle al kernel. Necesito esto. Me das permiso."
