---
type: "source"
title: "#! Bash 38 - Indexed and associative arrays"
description: "Los arrays de bash: cualquier variable puede ser un array en un lenguaje no tipado; los indexados se referencian por posición (empiezan en 0) y los asociativos por un string arbitrario (declare -A); verlos y expandirlos con ${arr[@]}, ${!arr[@]} y bucles."
youtube_id: "edXhBJNR0Ss"
url: "https://www.youtube.com/watch?v=edXhBJNR0Ss"
slug: "bash-38-indexed-and-associative-arrays"
published: "2025-02-21"
duration: "3:13"
recency_rank: 55
raw: "../raw/bash-38-indexed-and-associative-arrays.md"
tags: [bash, arrays, indexados, asociativos, declare]
created: "2026-08-08"
updated: "2026-08-08"
---

# #! Bash 38 - Indexed and associative arrays

Clase sobre arrays en bash. Bash es un lenguaje no tipado: cualquier variable puede ser un array. Hay dos tipos: indexados (los de toda la vida, una estructura de X posiciones) y asociativos (se referencian con un string arbitrario, como un diccionario de Python o un hashmap de Java; se crean con declare -A). Inicialización: array vacío o declaración (declare -a), definición estática de valores (posiciones 0-3), forma extendida, y arrays dispersos (índices que no son una secuencia, posiciones exactas con huecos vacíos). Se pueden llenar con bucles o con ficheros de un directorio (el asterisco se expande a todo el contenido). Ver el contenido: declare -p, printf más ${arr[@]} (hay que ponerle llaves a la variable del array para que la shell no tenga conflicto con la expansión), o un bucle for. Acceso a una posición: ${arr[i]} entre corchetes. Expandir solo los índices: ${!arr[@]} con el símbolo de admiración.

## Concepts covered

- [Arrays indexados](../concepts/arrays-indexados.md)
- [Arrays asociativos](../concepts/arrays-asociativos.md)
- [Expandir y mostrar arrays](../concepts/expandir-array.md)

## Entities


## Key moments

- **[0:00:17]** Cualquier variable puede ser un array; dos tipos: indexados y asociativos
- **[0:00:32]** Inicialización: array vacío, declare, estática; los indexados empiezan en cero
- **[0:00:53]** Arrays dispersos: índices exactos con huecos
- **[0:01:25]** Llenar con bucles o con los ficheros de un directorio (globbing)
- **[0:01:46]** Ver el contenido: declare -p, printf + ${arr[@]}, bucle for; llaves obligatorias
- **[0:02:19]** Arrays asociativos: declare -A, acceso por string; ${!arr[@]} para los índices

## Transcript

[Raw transcript](../raw/bash-38-indexed-and-associative-arrays.md)
