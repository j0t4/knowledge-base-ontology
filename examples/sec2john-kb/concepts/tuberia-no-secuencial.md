---
type: "concept"
title: "Las tuberías no son secuenciales"
description: "Cada comando de una cadena con tuberías se ejecuta en un proceso separado o subshell; la shell espera a que terminen todos."
tags: [bash, tuberias, procesos, subshell]
videos: [bash-09-tuberas]
created: "2026-08-08"
updated: "2026-08-08"
---

# Las tuberías no son secuenciales

Cada comando de una cadena con tuberías se ejecuta en un proceso separado o subshell; la shell espera a que terminen todos.

## Related

- [La tubería (|)](./tuberia-pipe.md)

## Sources

- [#! Bash 09 - Tuberías](../sources/bash-09-tuberas.md) - "[0:01:29] Las tuberías no se ejecutan secuencialmente: los comandos de la cadena se ejecutan cada uno en un proceso separado o subshell, y la shell espera que todos terminen para devolverle el control; para ejecución secuencial usamos una lista..."
