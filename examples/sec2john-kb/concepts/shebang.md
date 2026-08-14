---
type: "concept"
title: "El shebang (#!)"
description: "La primera línea de un script indica qué intérprete debe ejecutarlo; es un magic number de dos bytes."
tags: [bash, shebang, scripts]
videos: [bash-02-shebang]
created: "2026-08-08"
updated: "2026-08-08"
---

# El shebang (#!)

La primera línea de un script indica qué intérprete debe ejecutarlo; es un magic number de dos bytes.

## Related

- [/usr/bin/env bash y la portabilidad](./env-shebang.md)

## Sources

- [#! Bash 02 - Shebang!](../sources/bash-02-shebang.md) - "[0:00:12] Se trata de la línea especial en la cabecera que indica qué comando del sistema debe interpretar el propio script; técnicamente es un magic number, es decir, dos bytes al inicio del fichero que ayudan a identificar el tipo del mismo; va..." · "[0:00:29] Si escribimos bin more en lugar de bin bash lo que obtenemos es un script autopaginable; algo más: si indicamos bin rm en lugar de bin bash, dará igual lo que escribamos después, porque este script será autodestructivo: en cuanto lo..."
