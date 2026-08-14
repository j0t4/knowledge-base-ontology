---
type: "source"
title: "#! Bash 23 - Comparison with double brackets [[ ... ]] and Operand \" =~ \""
description: "El doble corchete [[ ]] es una extensión moderna del corchete simple: permite comparaciones con > y <, match de patrones, operadores lógicos && y ||, agrupación con paréntesis y el operador regex =~, pero no es POSIX y no garantiza portabilidad."
youtube_id: "50BZaPhpaOg"
url: "https://www.youtube.com/watch?v=50BZaPhpaOg"
slug: "bash-23-comparison-with-double-brackets-and-operand"
published: "2025-01-14"
duration: "4:14"
recency_rank: 65
raw: "../raw/bash-23-comparison-with-double-brackets-and-operand.md"
tags: [bash, corchetes, comparacion, regex, posix, portabilidad]
created: "2026-08-08"
updated: "2026-08-08"
---

# #! Bash 23 - Comparison with double brackets [[ ... ]] and Operand " =~ "

Lección sobre el doble corchete [[ ]] en bash. Todas las comparaciones que acepta el corchete simple son ejecutables por el doble; diferencias: (1) con el doble se puede usar el símbolo mayor o menor para comparar strings (con el simple, el menor se interpreta como redirección); la comparación es un ordenamiento lexicográfico ('2' es mayor que '18' como string); (2) el doble acepta match de patrones con *, ? y [ ] para comparaciones; (3) se puede usar = o == (equivalentes); (4) operadores lógicos && y || directamente en dobles corchetes (en simples hay que usar -a y -o); se pueden agrupar operaciones lógicas complejas con paréntesis; (5) el operador especial =~ (igual virgulilla): el string a la derecha es una expresión regular contra la que se matchea el string de la izquierda; para indicar principio y fin de línea se usa ^ y $, pero tienen que ir por fuera de las dobles comillas. Importante: el doble corchete no está dentro de la estandarización POSIX, así que no garantiza la portabilidad de los scripts que compartas: mejor usar el simple en scripts que vayas a compartir.

## Concepts covered

- [El doble corchete [[ ]]](../concepts/doble-corchete.md)
- [El operador =~ (regex)](../concepts/operador-regex.md)
- [POSIX y la portabilidad](../concepts/posix.md)

## Entities


## Key moments

- **[0:00:14]** El doble corchete: extensión moderna del simple; todas sus comparaciones funcionan
- **[0:00:33]** > y < para comparar strings; ordenamiento lexicográfico
- **[0:01:17]** Match de patrones (*, ?, []); = y == equivalentes
- **[0:01:54]** Operadores lógicos && y || y agrupación con paréntesis
- **[0:02:18]** El operador regex =~; ^ y $ por fuera de las comillas
- **[0:03:05]** El doble corchete no es POSIX: no garantiza portabilidad

## Transcript

[Raw transcript](../raw/bash-23-comparison-with-double-brackets-and-operand.md)
