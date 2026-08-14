---
type: "concept"
title: "dirname + sort -u"
description: "dirname extrae el directorio de cada path y sort -u elimina los repetidos."
tags: [dirname, sort, duplicados]
videos: [cmdchallenge-28]
created: "2026-08-08"
updated: "2026-08-08"
---

# dirname + sort -u

dirname extrae el directorio de cada path y sort -u elimina los repetidos.

## Related

- [find -printf '%h' para el directorio padre](./find-printf-h.md)

## Sources

- [CmdChallenge 28](../sources/cmdchallenge-28.md) - "[0:01:06] Aquí vemos que nos lo ha hecho pero no ha funcionado porque tenemos un duplicado: entonces sencillo, viene un sort menos u, que lo que me va a hacer es ordenar eliminando duplicados, o también podríamos utilizar uniq, y esto funciona." · "[0:01:49] Una tercera forma muy rápida: seguir utilizando la expansión de la shell, pero haciéndolo al revés sin utilizar tuberías: usamos dirname asterisco asterisco barra asterisco tf y eliminamos los duplicados."
