---
type: "concept"
title: "Funciones de shell"
description: "Agrupación de comandos bajo un nombre, invocable como un comando regular, que se ejecuta en el contexto de la shell."
tags: [bash, funciones, shell-functions]
videos: [bash-29-shell-functions, bash-shell-plantilla-para-scripts]
created: "2026-08-08"
updated: "2026-08-08"
---

# Funciones de shell

Agrupación de comandos bajo un nombre, invocable como un comando regular, que se ejecuta en el contexto de la shell.

## Related

- [Variables locales y shadowing](./variable-local.md)
- [Función frente a script](./funcion-vs-script.md)
- [Heredoc (cat << EOF)](./heredoc.md)
- [Agrupación de comandos con llaves](./agrupacion-comandos.md)

## Sources

- [#! Bash 29 - Shell Functions](../sources/bash-29-shell-functions.md) - "[0:00:13] Una shell function es una agrupación de comandos reunidos bajo un mismo nombre: cuando se invocan, se invocan por ese nombre y se ejecutan en lista como un comando regular." · "[0:00:27] Se crean con un nombre arbitrario seguido de paréntesis abierto y cerrado; puede llevar la palabra reservada function antes pero es opcional, y si la lleva los paréntesis son opcionales; la lista de comandos se envuelve normalmente..."
- [Bash Shell: Plantilla para scripts](../sources/bash-shell-plantilla-para-scripts.md) - "[0:00:14] Vamos a crear un comando que al ejecutarlo me haga todos estos pasos de una sola vez, y lo vamos a hacer con una función de la shell que siempre se activa en nuestra sesión de usuario."
