---
type: "concept"
title: "Parsear salida de netstat"
description: "Filtrar conexiones tcp (no tcp6) en estado LISTEN y extraer los puertos con grep, awk y cut."
tags: [netstat, grep, awk, cut]
videos: [cmdchallenge-42]
created: "2026-08-08"
updated: "2026-08-08"
---

# Parsear salida de netstat

Filtrar conexiones tcp (no tcp6) en estado LISTEN y extraer los puertos con grep, awk y cut.

## Related

- [sort -u -n -r](./sort-unico.md)

## Sources

- [CmdChallenge 42](../sources/cmdchallenge-42.md) - "[0:00:41] Utilizamos grep y le decimos que distinga de tcp espacio, para distinguir entre tcp versión 6 y tcp normales; hacemos otro grep con expresiones regulares extendidas, le indicamos la palabra LISTEN y final de línea." · "[0:01:27] Hacemos un cut con un delimitador de dos puntos y cogemos el campo dos, que es el puerto que nos interesa."
