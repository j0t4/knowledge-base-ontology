---
type: "concept"
title: "Orden de precedencia de comandos"
description: "Alias → funciones → builtins → rutas de PATH (con tabla hash); si nada coincide, command_not_found_handle o error 127."
tags: [bash, precedencia, alias, builtins, path]
videos: [bash-30-sustitucin-de-comandos]
created: "2026-08-08"
updated: "2026-08-08"
---

# Orden de precedencia de comandos

Alias → funciones → builtins → rutas de PATH (con tabla hash); si nada coincide, command_not_found_handle o error 127.

## Related

- [Comandos simples y compuestos](./comando-simple.md)

## Sources

- [#! Bash 30 - Sustitución de comandos](../sources/bash-30-sustitucin-de-comandos.md) - "[0:01:39] El intérprete comienza buscando en este orden: primero, si el nombre no contiene barras, busca en la lista de alias; segundo, en la lista de funciones; tercero, en la lista de comandos integrados o builtins; cuarto, busca en cada ruta..." · "[0:02:08] Para evitar búsquedas recursivas en todos los directorios de PATH, bash utiliza una tabla hash para recordar las rutas a ficheros ejecutables." · "[0:02:23] Si no se encuentra en ninguno de los sitios anteriores, la shell ejecuta una función llamada command_not_found_handle; si no existe, imprime un mensaje de error y devuelve un estado 127."
