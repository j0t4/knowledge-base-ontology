---
type: "concept"
title: "La expansión aritmética $(( ))"
description: "Expansión de la shell que evalúa una expresión matemática y se expande a su resultado."
tags: [bash, expansion, aritmetica]
videos: [bash-08-expansin-aritmtica, ordenar-por-fecha-en-nombre-del-fichero]
created: "2026-08-08"
updated: "2026-08-08"
---

# La expansión aritmética $(( ))

Expansión de la shell que evalúa una expresión matemática y se expande a su resultado.

## Related

- [Anidar expansiones](./anidar-expansiones.md)
- [sort con -t y -k](./sort-keys.md)

## Sources

- [#! Bash 08 - Expansión aritmética $(( ... ))](../sources/bash-08-expansin-aritmtica.md) - "[0:00:15] No seas zoquete, usa una expansión aritmética de la shell: eso se hace con un dólar y dos paréntesis; la expresión se expande correctamente dando cinco, pero cinco no es ningún comando del sistema, por eso te da un error: hazle un echo..." · "[0:00:57] ¿Qué expresiones matemáticas se pueden utilizar? Pues sumas, restas, exponentes, multiplicaciones, divisiones y resto de una división, entre otras: ya tengo mi propia calculadora en la línea de comandos."
- [Ordenar por fecha en nombre del fichero](../sources/ordenar-por-fecha-en-nombre-del-fichero.md) - "[0:02:01] Vamos a las n menos uno primeras líneas del listado: con esto estamos eliminando la última, que era el fichero más reciente, y usamos la expansión aritmética de la shell para restarle uno a la variable n."
