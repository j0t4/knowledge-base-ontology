---
type: "concept"
title: "Fuerza bruta paralelizada con parallel"
description: "Probar contraseñas en varios cores a la vez con parallel, cortando en cuanto una acierta para no perder tiempo."
tags: [parallel, fuerza-bruta, ctf]
videos: [hackmyvm-venus-level-18]
created: "2026-08-08"
updated: "2026-08-08"
---

# Fuerza bruta paralelizada con parallel

Probar contraseñas en varios cores a la vez con parallel, cortando en cuanto una acierta para no perder tiempo.

## Related

- [zip2john + john (John the Ripper)](./zip2john.md)

## Sources

- [HackMyVM - Venus - Level 18](../sources/hackmyvm-venus-level-18.md) - "[0:01:50] Vamos a utilizar parallel -j3, el número de cores que quiero indicarle, con --halt now,success=1 para que en cuanto uno de los procesos obtenga un resultado correcto, paremos todo." · "[0:02:27] Con line-buffer le indicamos el comando: unzip con -P, que es esa contraseña en ese momento del diccionario."
