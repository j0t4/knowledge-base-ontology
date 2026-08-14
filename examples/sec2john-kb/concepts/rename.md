---
type: "concept"
title: "El comando rename"
description: "rename renombra múltiples ficheros a la vez con una sintaxis de sustitución similar a sed."
tags: [rename, renombrar, sed]
videos: [cmdchallenge-26]
created: "2026-08-08"
updated: "2026-08-08"
---

# El comando rename

rename renombra múltiples ficheros a la vez con una sintaxis de sustitución similar a sed.

## Related

- [mv + cut para quitar la extensión](./mv-cut-extension.md)

## Sources

- [CmdChallenge 26](../sources/cmdchallenge-26.md) - "[0:00:20] Move no tiene la capacidad de renombrar múltiples ficheros a la vez, tendríamos que inventar algo en bash, un loop; por eso es interesante utilizar otro comando que realmente es una llamada al kernel, que es el comando rename: es poco..." · "[0:00:40] Le decimos rename con una sintaxis similar a sed: s de sustitución, la segunda parte va a ser la expresión regular por la que queremos matchear, que en este caso es el punto a partir del cual está la extensión y todo lo que venga..."
