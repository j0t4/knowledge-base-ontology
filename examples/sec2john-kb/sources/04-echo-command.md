---
type: "source"
title: "04: ECHO Command"
description: "El comando echo escribe cada string en la salida estándar: -n suprime el salto de línea final, -e interpreta las secuencias con barra invertida (\\b, \\n, \\r, \\t, \\v, \\\\), y sirve para vaciar ficheros, imprimir variables o visualizar una expansión sin lanzarla."
youtube_id: "InYTfFnL6z0"
url: "https://www.youtube.com/watch?v=InYTfFnL6z0"
slug: "04-echo-command"
published: "2023-09-03"
duration: "1:42"
recency_rank: 124
raw: "../raw/04-echo-command.md"
tags: [echo, salida-estandar, escape, builtin]
created: "2026-08-08"
updated: "2026-08-08"
---

# 04: ECHO Command

Resumen del comando echo: escribe cada string pasado por parámetro en la salida estándar. Tal como indica el manual, es probable que tu shell esté usando la versión builtin o integrada de echo en lugar del programa echo: aunque son prácticamente idénticos, difieren en el comportamiento por defecto de algunas opciones. Por defecto echo imprime un final de línea después de la línea de parámetros; -n sirve para no incluirlo, importante según el objetivo con el string (por ejemplo si lo vas a convertir o hackear a posteriori, probablemente querrás excluir el carácter del final de línea). Para formatear la salida usando barra invertida o backslash es necesario usar -e; -E mayúscula para no interpretar la contrabarra. Algunas opciones de formateo: contrabarra b borra un carácter hacia atrás; contrabarra n incluye una línea nueva; contrabarra r realiza un retorno de carro, como si pisara un texto sobre el otro; contrabarra t realiza tabulación horizontal; contrabarra v realiza la posición vertical; y dos contrabarras escapan el carácter de barra invertida. Utilidades de echo en la shell: echo con un asterisco como argumento tiene un comportamiento similar al listado de ficheros de ls; echo es interesante para ser concatenado mediante redirecciones o tuberías; se puede vaciar el contenido de un archivo con echo y una redirección; se pueden imprimir variables de entorno mediante echo; echo expande el carácter asterisco de la shell y permite visualizar un comando completo sin lanzarlo.

## Concepts covered

- [El comando echo](../concepts/echo.md)
- [echo -e y las secuencias de escape](../concepts/echo-escape.md)
- [Utilidades de echo](../concepts/echo-utilidades.md)

## Entities

- [echo](../entities/tools/echo.md)

## Key moments

- **[0:00:19]** echo builtin frente al programa echo: difieren en opciones por defecto
- **[0:00:33]** -n suprime el final de línea; -e interpreta la barra invertida
- **[0:00:50]** Secuencias de formateo: \b, \n, \r, \t, \v, \\
- **[0:01:08]** Utilidades: echo * como ls, vaciar ficheros, imprimir variables, ver una expansión sin lanzarla

## Transcript

[Raw transcript](../raw/04-echo-command.md)
