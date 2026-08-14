---
type: "source"
title: "#! Bash 04 - Lenguaje NO tipado"
description: "Bash es un lenguaje no tipado: todas las variables se tratan por igual, el contexto de la operación importa, una variable no declarada vale 0 en aritmética, y la ausencia de tipos da flexibilidad pero también permite más errores."
youtube_id: "W6d60oM9B9U"
url: "https://www.youtube.com/watch?v=W6d60oM9B9U"
slug: "bash-04-lenguaje-no-tipado"
published: "2024-10-07"
duration: "1:28"
recency_rank: 101
raw: "../raw/bash-04-lenguaje-no-tipado.md"
tags: [bash, variables, tipos, lenguaje]
created: "2026-08-08"
updated: "2026-08-08"
---

# #! Bash 04 - Lenguaje NO tipado

Lección sobre el lenguaje no tipado de bash. En la sociedad de bash no se segregan las variables por pertenecer a un tipo u otro: se consideran todas las variables iguales a ojos del sistema; una variable puede ser dígitos, caracteres o cadenas de texto, todo a la vez. El factor determinante es si el valor de una variable contiene solamente dígitos o no: entonces el contexto de la operación importa (por ejemplo, sumar 1 al string ABC). Varias formas de inicializar una variable a la nada o a null: en esta sociedad nadie existe hasta que se le usa; si no eres útil, para qué existir. Se puede operar directamente con variables no declaradas: generalmente una variable no declarada es cero en una operación aritmética; ojo con las divisiones por cero. No tener tipado es a la vez una bendición y una maldición: permite flexibilidad y rapidez a la hora de codificar, pero también se pueden cometer más errores, sobre todo si se es un programador mediocre que introduce bugs en sus scripts sin saber muy bien lo que está haciendo.

## Concepts covered

- [El lenguaje no tipado de bash](../concepts/no-tipado.md)
- [Variables no declaradas](../concepts/variable-no-declarada.md)

## Entities


## Key moments

- **[0:00:15]** Todas las variables son iguales: dígitos, caracteres y cadenas a la vez
- **[0:00:32]** El factor determinante: si el valor contiene solo dígitos; el contexto de la operación importa
- **[0:00:52]** Inicializar a la nada o null; una variable no declarada es cero en aritmética; ojo con dividir por cero
- **[0:01:12]** Sin tipado: flexibilidad y rapidez, pero también más errores

## Transcript

[Raw transcript](../raw/bash-04-lenguaje-no-tipado.md)
