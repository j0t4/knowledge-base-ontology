---
type: "source"
title: "#! Bash 05 - Comillas dobles y simples"
description: "Las comillas eliminan el significado especial de los metacaracteres de la shell: las dobles tienen excepciones (dólar, backticks y backslash limitado) mientras que las simples lo literalizan todo."
youtube_id: "SJVyvOGRM5Y"
url: "https://www.youtube.com/watch?v=SJVyvOGRM5Y"
slug: "bash-05-comillas-dobles-y-simples"
published: "2024-10-16"
duration: "1:11"
recency_rank: 96
raw: "../raw/bash-05-comillas-dobles-y-simples.md"
tags: [bash, comillas, metacaracteres, escapado]
created: "2026-08-08"
updated: "2026-08-08"
---

# #! Bash 05 - Comillas dobles y simples

Lección sobre comillas dobles y simples en bash. Hay muchos metacaracteres especiales en bash que tienen una función específica: un carácter especial es tal si tiene una interpretación diferente a su significado literal; las comillas literalizan todo o casi todo lo que envuelven. La diferencia entre comillas dobles y simples: ambas eliminan el significado especial del contenido, pero las comillas dobles tienen excepciones mientras que las simples no. Las excepciones de las comillas dobles son: el símbolo de dólar, que sirve para expansiones (más en otro vídeo); los backticks, que realizan sustitución de comandos; y el backslash o contrabarra, que permite escapar caracteres especiales, aunque entre comillas dobles solo admite los siguientes. La contrabarra es el carácter para escapar, igual que las comillas, solo que tiene efecto sobre el carácter inmediatamente continuo. Las comillas simples son más estrictas: literalizan todo lo que pongas dentro.

## Concepts covered

- [Comillas dobles](../concepts/comillas-dobles.md)
- [Comillas simples](../concepts/comillas-simples.md)

## Entities


## Key moments

- **[0:00:12]** Un carácter especial tiene una interpretación diferente a su significado literal; las comillas lo literalizan
- **[0:00:33]** Comillas dobles: excepciones — dólar, backticks y backslash limitado
- **[0:00:51]** La contrabarra escapa al carácter inmediatamente continuo; las simples literalizan todo

## Transcript

[Raw transcript](../raw/bash-05-comillas-dobles-y-simples.md)
