---
type: "source"
title: "Ordenar por fecha en nombre del fichero"
description: "Ordenar ficheros por la fecha y hora incrustada en su nombre usando sort con delimitador -t y claves de ordenación -k, y manipular el resultado con head/tac y expansión aritmética."
youtube_id: "Jzy-qbtv-jE"
url: "https://www.youtube.com/watch?v=Jzy-qbtv-jE"
slug: "ordenar-por-fecha-en-nombre-del-fichero"
published: "2025-06-17"
duration: "3:03"
recency_rank: 37
raw: "../raw/ordenar-por-fecha-en-nombre-del-fichero.md"
tags: [bash, sort, ls, head, tac, expansion-aritmetica, ficheros]
created: "2026-08-08"
updated: "2026-08-08"
---

# Ordenar por fecha en nombre del fichero

Solución a cómo ordenar ficheros del más reciente al más antiguo basándose en el nombre, que contiene día_mes_año_hora_minuto_segundo. Se usa ls de los ficheros con patrón y una tubería a sort: -t _ fija la barra baja como separador de campos, y -k define las claves por las que ordenar — año (posición 5-8, numérica), mes (3-4), día (1-2), y en caso necesario las horas. Con esto sort ordena de más antiguo a más reciente. Para eliminar el más reciente (el último) se guarda el número de líneas en una variable n con sustitución de comandos y se usa head -n $((n-1)) con expansión aritmética. Para invertir el orden y dejar el más reciente primero, se usa tac. La lista resultante puede alimentar otros comandos (grep, procesamiento).

## Concepts covered

- [sort con -t y -k](../concepts/sort-keys.md)
- [La expansión aritmética $(( ))](../concepts/expansion-aritmetica.md)
- [tac: cat al revés](../concepts/tac.md)

## Entities


## Key moments

- **[0:00:00]** El problema: ordenar por fecha/hora en el nombre del fichero
- **[0:00:34]** sort con -t (separador) y -k (claves): año, mes, día, horas
- **[0:01:42]** Eliminar el más reciente: variable n y head con expansión aritmética $((n-1))
- **[0:02:38]** Invertir el orden con tac; la lista lista para otros comandos

## Transcript

[Raw transcript](../raw/ordenar-por-fecha-en-nombre-del-fichero.md)
