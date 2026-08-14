---
type: "concept"
title: "Variables locales y shadowing"
description: "Las variables creadas con local solo existen dentro de la función y sus llamadas; una redefinición ensombrece a la anterior."
tags: [bash, local, variables, shadowing]
videos: [bash-29-shell-functions]
created: "2026-08-08"
updated: "2026-08-08"
---

# Variables locales y shadowing

Las variables creadas con local solo existen dentro de la función y sus llamadas; una redefinición ensombrece a la anterior.

## Related

- [Funciones de shell](./funcion-bash.md)

## Sources

- [#! Bash 29 - Shell Functions](../sources/bash-29-shell-functions.md) - "[0:01:51] Variables locales: solo con ámbito dentro de la función y sucesivas llamadas a otras, se crean con la palabra reservada local; una variable local solo se referencia en el contexto actual de la shell." · "[0:02:29] Existe el concepto de shadowing: si una función define una variable que se llama igual que una variable local de otra, la nueva definición ensombrece a la anterior y desde ese punto en adelante es la que predomina."
