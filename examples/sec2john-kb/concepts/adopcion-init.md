---
type: "concept"
title: "Adopción de huérfanos por init"
description: "Cuando un proceso pierde a su padre, es adoptado por el proceso 1 (init), que pasa a ser su nuevo padre."
tags: [init, procesos, huérfanos]
videos: [es-fcil-crear-un-demonio-de-linux]
created: "2026-08-08"
updated: "2026-08-08"
---

# Adopción de huérfanos por init

Cuando un proceso pierde a su padre, es adoptado por el proceso 1 (init), que pasa a ser su nuevo padre.

## Related

- [disown: desligar un proceso de la consola](./disown.md)

## Sources

- [¿Es fácil crear un demonio de Linux?](../sources/es-fcil-crear-un-demonio-de-linux.md) - "[0:01:27] Todos los procesos que van quedando sin un padre acaban siempre al amparo de init."
