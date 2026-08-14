---
type: "concept"
title: "Línea concreta con head + tail"
description: "head -25 f | tail -1 devuelve la línea 25 sin conocer sed ni awk."
tags: [head, tail, tuberias]
videos: [cmdchallenge-30]
created: "2026-08-08"
updated: "2026-08-08"
---

# Línea concreta con head + tail

head -25 f | tail -1 devuelve la línea 25 sin conocer sed ni awk.

## Related

- [sed -n '/get/p'](./sed-n-p.md)
- [awk NR==25](./awk-nr.md)

## Sources

- [CmdChallenge 30](../sources/cmdchallenge-30.md) - "[0:00:19] Si no conocemos ni sed ni awk, que son los dos lenguajes en línea principales que se utilizan para procesar ficheros, podemos utilizar una combinación entre head y tail: head -25 del fichero me devuelve las 25 primeras líneas, pero lo..."
