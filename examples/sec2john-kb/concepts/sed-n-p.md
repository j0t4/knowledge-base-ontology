---
type: "concept"
title: "sed -n '/get/p'"
description: "-n suprime la impresión por defecto y el patrón con p imprime solo las líneas que lo contienen."
tags: [sed, patrones, opciones]
videos: [cmdchallenge-13, cmdchallenge-30]
created: "2026-08-08"
updated: "2026-08-08"
---

# sed -n '/get/p'

-n suprime la impresión por defecto y el patrón con p imprime solo las líneas que lo contienen.

## Related

- [grep para patrones en ficheros](./grep-patron.md)
- [Línea concreta con head + tail](./head-tail-linea.md)

## Sources

- [CmdChallenge 13](../sources/cmdchallenge-13.md) - "[0:00:46] Con sed: hay que indicarle -n para que no imprima por defecto todas las líneas, ya que solo queremos las que contengan la palabra get; le indicamos el patrón, que se hace de esta forma, y le decimos que nos lo imprima: sintaxis de sed..."
- [CmdChallenge 30](../sources/cmdchallenge-30.md) - "[0:00:58] Con sed le tenemos que indicar -n: por qué, porque sed por defecto siempre te va a imprimir las líneas de un fichero según las va recorriendo, aunque no queramos, y en este caso no queremos; y luego internamente le indicamos 25 p, es..."
