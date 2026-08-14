---
type: "concept"
title: "basename: el nombre sin el path"
description: "basename procesa una ruta y extrae solo el nombre del fichero; con -a acepta varios parámetros."
tags: [basename, paths, xargs]
videos: [cmdchallenge-25]
created: "2026-08-08"
updated: "2026-08-08"
---

# basename: el nombre sin el path

basename procesa una ruta y extrae solo el nombre del fichero; con -a acepta varios parámetros.

## Related

- [Quitar el path con sed](./sed-quitar-path.md)

## Sources

- [CmdChallenge 25](../sources/cmdchallenge-25.md) - "[0:00:36] Voy a ejecutar un exec, y con exec podemos indicarle un comando que es el que vamos a aplicar a cada uno de ellos: en este caso le voy a aplicar basename, que nos procesa cada ruta y nos extrae el nombre, que es justo lo que queremos." · "[0:01:11] Si lo dejamos así nos va a dar un error: nos dice que hay un operando extra, porque le estamos pasando todos separados por un espacio; para eso lo que tenemos que hacer es habilitar la opción -a de basename, que te permite incluir una..."
