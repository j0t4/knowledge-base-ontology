---
type: "concept"
title: "Iterar un diccionario de nombres con xargs"
description: "Probar cada nombre candidato de dict.txt contra el directorio restringido hasta acertar el fichero que esconde la contraseña."
tags: [xargs, diccionario, ctf]
videos: [hackmyvm-venus-level-23]
created: "2026-08-08"
updated: "2026-08-08"
---

# Iterar un diccionario de nombres con xargs

Probar cada nombre candidato de dict.txt contra el directorio restringido hasta acertar el fichero que esconde la contraseña.

## Related

- [Directorio de solo ejecución (traversable)](./permiso-ejecucion-sin-lectura.md)

## Sources

- [HackMyVM - Venus - Level 23](../sources/hackmyvm-venus-level-23.md) - "[0:01:05] Ya que no podemos listar, iteramos el diccionario: con xargs pasamos cada nombre candidato y comprobamos si el fichero existe y qué contiene." · "[0:02:00] Recorremos el dict.txt, cortamos los ficheros candidatos y el que tenga la contraseña de Isabel nos lo va a decir."
