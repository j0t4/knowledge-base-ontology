---
type: "concept"
title: "Borrar también los ocultos con rm"
description: "rm -rf * no toca los ficheros ocultos; añadiendo la expansión .[^.]* se eliminan también."
tags: [rm, ocultos, globbing]
videos: [cmdchallenge-11]
created: "2026-08-08"
updated: "2026-08-08"
---

# Borrar también los ocultos con rm

rm -rf * no toca los ficheros ocultos; añadiendo la expansión .[^.]* se eliminan también.

## Related

- [find -exec rm -rf](./find-exec-rm.md)

## Sources

- [CmdChallenge 11](../sources/cmdchallenge-11.md) - "[0:01:32] Nunca te fíes de lo que pone un ejercicio: si utilizamos rm -rf va a borrar todo menos estos dos ficheros, porque empiezan por punto; pero rm permite hacer esto: le puedo indicar otra expansión, la del punto x, y con esto vamos a..."
