---
type: "concept"
title: "Por qué ls -l | wc -l es incorrecto"
description: "ls -l añade una línea de cabecera, así que el conteo de líneas no equivale al número de ficheros."
tags: [ls, wc, errores-comunes]
videos: [cmdchallenge-18]
created: "2026-08-08"
updated: "2026-08-08"
---

# Por qué ls -l | wc -l es incorrecto

ls -l añade una línea de cabecera, así que el conteo de líneas no equivale al número de ficheros.

## Related

- [Contar ficheros con find | wc -l](./find-wc.md)

## Sources

- [CmdChallenge 18](../sources/cmdchallenge-18.md) - "[0:01:07] Otra forma de hacerlo: ls -l, que me va a devolver entre uno... pero no es correcto, porque si os dais cuenta la salida del primer comando son esas dos líneas que son distintas de la salida del segundo comando; el test no está bien..."
