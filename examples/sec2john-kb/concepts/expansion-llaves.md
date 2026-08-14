---
type: "concept"
title: "Expansión de llaves"
description: "Las llaves {} generan strings, secuencias y rangos que la shell expande antes de ejecutar el comando."
tags: [bash, expansion, llaves]
videos: [bash-06-expansin-de-la-shell, bash-only-for-ethical-hackers-using-the-system-against-itself]
created: "2026-08-08"
updated: "2026-08-08"
---

# Expansión de llaves

Las llaves {} generan strings, secuencias y rangos que la shell expande antes de ejecutar el comando.

## Related

- [Usos de la expansión de llaves](./expansion-aplicaciones.md)
- [bash -c y variables de bash](./bash-c.md)

## Sources

- [#! Bash 06 - Expansión de la Shell](../sources/bash-06-expansin-de-la-shell.md) - "[0:00:57] En bash podemos generar strings arbitrarios utilizando las llaves: en este ejemplo creamos nombres de mujeres que empiezan por L y acaban por a; las llaves se pueden anidar generando subexpansiones; también funciona con rangos numéricos..."
- [Bash only for ethical hackers: using the system against itself](../sources/bash-only-for-ethical-hackers-using-the-system-against-itself.md) - "[0:40:40] La expansión de llaves crea comandos curl que tengan al final uno de los elementos de las llaves: test, admin, printenv, status. Es bastante útil para no escribirlas a mano."
