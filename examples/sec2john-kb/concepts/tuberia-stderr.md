---
type: "concept"
title: "La salida de error en las tuberías"
description: "La tubería solo pasa el stdout; para incluir el stderr del primer comando se redirige con 2>&1."
tags: [bash, tuberias, stderr, redireccion]
videos: [bash-09-tuberas]
created: "2026-08-08"
updated: "2026-08-08"
---

# La salida de error en las tuberías

La tubería solo pasa el stdout; para incluir el stderr del primer comando se redirige con 2>&1.

## Related

- [La tubería (|)](./tuberia-pipe.md)

## Sources

- [#! Bash 09 - Tuberías](../sources/bash-09-tuberas.md) - "[0:00:48] En este ejemplo quiero usar la salida del error del comando y con la tubería no me está saliendo nada: eso es porque tiene que dirigir la salida del error del primer comando a la entrada del segundo, tubería más el ampersand, tal que así."
