---
type: "source"
title: "#! Bash 36 - While and Until Loops"
description: "Los bucles while y until en bash: while itera mientras el estado de salida de la condición sea 0, until mientras sea distinto de 0; cuidado con las condiciones que nunca se cumplen, y control con break y continue."
youtube_id: "WE-mVnh6tHY"
url: "https://www.youtube.com/watch?v=WE-mVnh6tHY"
slug: "bash-36-while-and-until-loops"
published: "2025-02-16"
duration: "3:13"
recency_rank: 57
raw: "../raw/bash-36-while-and-until-loops.md"
tags: [bash, bucles, while, until, break, continue]
created: "2026-08-08"
updated: "2026-08-08"
---

# #! Bash 36 - While and Until Loops

Clase sobre bucles while y until en bash. El bucle while: mientras una condición se cumpla, hago algo; técnicamente, mientras el estado de salida del test de la condición sea cero, se ejecutan las instrucciones y se vuelve a comprobar en una nueva iteración; cuando la condición deja de ser cero, el bucle finaliza. Ejemplos: sumar 1 a una variable mientras sea menor que 1000; pedir números al usuario mientras la suma sea menor que 100; leer la entrada hasta que se introduzca la palabra mágica (negando la condición). El bucle until: otra forma de iterar con la misma sintaxis, pero mientras el estado de salida de la condición sea distinto de cero; cuando pasa a ser cero, el bucle finaliza — es un while a la inversa. Precaución: si la condición nunca llega a cumplirse, nunca saldrás del bucle (bucles infinitos forever and ever). break y continue: continue pasa a la siguiente iteración volviendo a testear la condición; break rompe el bucle y sale sin más. Ejemplo con ambos: sumar hasta 100, con instrucciones fast (continue) y exit (break).

## Concepts covered

- [while](../concepts/while-bucle.md)
- [until](../concepts/until-bucle.md)
- [break y continue](../concepts/break-continue.md)
- [Bucles infinitos](../concepts/bucle-infinito.md)

## Entities


## Key moments

- **[0:00:16]** Sintaxis de while: mientras el estado de salida de la condición sea 0, ejecuta y vuelve a comprobar
- **[0:00:32]** Ejemplos: sumar hasta 1000, pedir números hasta superar 100, leer hasta la palabra mágica
- **[0:01:28]** until: itera mientras el estado de salida sea distinto de 0; un while a la inversa
- **[0:02:00]** Cuidado: condiciones que nunca se cumplen = bucles infinitos
- **[0:02:31]** break rompe el bucle; continue pasa a la siguiente iteración

## Transcript

[Raw transcript](../raw/bash-36-while-and-until-loops.md)
