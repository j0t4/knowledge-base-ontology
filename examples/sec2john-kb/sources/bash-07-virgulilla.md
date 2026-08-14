---
type: "source"
title: "#! Bash 07 - Virgulilla!!"
description: "La virgulilla (~) es una expansión de la shell que se transforma antes de ejecutar el comando: sola equivale al home del usuario ($HOME), con un nombre de usuario da el home de ese usuario, ~+ el directorio actual (PWD) y ~- el directorio anterior (OLDPWD)."
youtube_id: "YlIKak2foQ8"
url: "https://www.youtube.com/watch?v=YlIKak2foQ8"
slug: "bash-07-virgulilla"
published: "2024-11-03"
duration: "1:32"
recency_rank: 89
raw: "../raw/bash-07-virgulilla.md"
tags: [bash, virgulilla, expansion, home, pwd, oldpwd]
created: "2026-08-08"
updated: "2026-08-08"
---

# #! Bash 07 - Virgulilla!!

Lección sobre la virgulilla o tilde en la línea de comandos: se escribe con AltGr+4 en teclado español, AltGr+ñ en teclado hispanoamericano y Option+ñ en Mac. La virgulilla es una expansión de la shell: un carácter especial que, si es posible, se convierte en otra cosa antes de ejecutar el comando completo. Sola, se transforma por el directorio home actual del usuario, equivalente a usar la variable de entorno HOME. Añadiendo algo a continuación se puede hacer referencia al home de un usuario particular: virgulilla más el nombre del usuario. Con el símbolo más (+) detrás de la virgulilla da el directorio actual en el que nos encontramos (equivalente a PWD). Con el símbolo menos (-) da el directorio anterior o del que vinimos (equivalente a OLDPWD). PWD y OLDPWD son dos variables de entorno ya definidas que se modifican en función de nuestra navegación; se puede ver el man de cd y de pwd para entenderlo en profundidad.

## Concepts covered

- [La virgulilla (~)](../concepts/virgulilla.md)
- [PWD y OLDPWD](../concepts/pwd-oldpwd.md)

## Entities


## Key moments

- **[0:00:15]** La virgulilla es una expansión de la shell: se convierte en otra cosa antes de ejecutar el comando
- **[0:00:29]** Sola equivale al home del usuario ($HOME); con nombre de usuario, el home de ese usuario
- **[0:00:47]** ~+ da el directorio actual (PWD) y ~- el directorio anterior (OLDPWD)
- **[0:01:09]** PWD y OLDPWD son variables de entorno que se modifican según la navegación

## Transcript

[Raw transcript](../raw/bash-07-virgulilla.md)
