---
type: "concept"
title: "Detectar repeticiones con un array en awk"
description: "Añadir cada campo a un array y comprobar si ya estaba dentro para detectar duplicados."
tags: [awk, arrays, duplicados]
videos: [cmdchallenge-34]
created: "2026-08-08"
updated: "2026-08-08"
---

# Detectar repeticiones con un array en awk

Añadir cada campo a un array y comprobar si ya estaba dentro para detectar duplicados.

## Related

- [uniq -d: duplicados contiguos](./uniq-d.md)

## Sources

- [CmdChallenge 34](../sources/cmdchallenge-34.md) - "[0:01:22] Awk es casi en sí mismo un bucle que va procesando líneas: lo que tenemos que hacer es ir recorriendo todas las líneas, añadir el primer campo, la IP, a un array, y al ir añadiéndolo ir comprobando si esa IP se ha repetido previamente;..." · "[0:02:11] Esto no funciona porque no estamos guardando nada en el array de cada pasada, el array sigue vacío; lo que tenemos que hacer es utilizar un incremental para incluir esa línea dentro del array: array dólar uno más más."
