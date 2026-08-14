---
type: "concept"
title: "Sumar con awk"
description: "awk '{sum=sum+$1} END {print sum}' acumula cada línea en una variable e imprime el total al final."
tags: [awk, suma, end]
videos: [cmdchallenge-24]
created: "2026-08-08"
updated: "2026-08-08"
---

# Sumar con awk

awk '{sum=sum+$1} END {print sum}' acumula cada línea en una variable e imprime el total al final.

## Related

- [Sumar con while y expansión aritmética](./while-sum.md)

## Sources

- [CmdChallenge 24](../sources/cmdchallenge-24.md) - "[0:00:19] Awk por defecto lee líneas y podemos hacer algo con lo que haya en cada línea: indicamos la variable suma que va a ir acumulando el sumatorio según vayamos procesando líneas, suma será igual a suma a sí misma más la línea actual, que se..."
