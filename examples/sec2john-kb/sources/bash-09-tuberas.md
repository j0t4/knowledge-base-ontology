---
type: "source"
title: "#! Bash 09 - Tuberías"
description: "Las tuberías (|) pasan la salida de un comando a la entrada del siguiente sin ficheros intermedios; la salida de error se redirige con 2>&1; y los comandos de una tubería no son secuenciales: cada uno corre en un proceso separado."
youtube_id: "7-fsjsT_828"
url: "https://www.youtube.com/watch?v=7-fsjsT_828"
slug: "bash-09-tuberas"
published: "2024-11-13"
duration: "1:46"
recency_rank: 84
raw: "../raw/bash-09-tuberas.md"
tags: [bash, tuberias, pipe, redireccion, stderr]
created: "2026-08-08"
updated: "2026-08-08"
---

# #! Bash 09 - Tuberías

Lección sobre tuberías en bash. Un usuario encadena tareas guardando cada salida en un fichero (head de las 10 primeras líneas, ordenar, filtrar por 'a'...), pero el experto le enseña que en bash existe la barra vertical, la tubería o pipe, que permite pasar la salida de un comando a la entrada del siguiente sin necesidad de ficheros intermedios. Si se quiere usar la salida de error del primer comando, la tubería sola no la captura: hay que dirigir la salida de error del primer comando a la entrada del segundo con 2>&1. Dos cosas más: las tuberías no se ejecutan secuencialmente — para eso se usa una lista de comandos separados por punto y coma; aunque parezcan secuenciales, los comandos de una cadena con tuberías se ejecutan cada uno en un proceso separado o subshell, y la shell espera que todos terminen para devolver el control.

## Concepts covered

- [La tubería (|)](../concepts/tuberia-pipe.md)
- [La salida de error en las tuberías](../concepts/tuberia-stderr.md)
- [Las tuberías no son secuenciales](../concepts/tuberia-no-secuencial.md)

## Entities


## Key moments

- **[0:00:30]** La tubería | pasa la salida de un comando a la entrada del siguiente, sin ficheros intermedios
- **[0:00:48]** La salida de error no entra por la tubería: hay que redirigirla con 2>&1
- **[0:01:04]** Las tuberías no son secuenciales: cada comando corre en un proceso separado o subshell
- **[0:01:29]** Para ejecución secuencial se usan listas de comandos separadas por punto y coma

## Transcript

[Raw transcript](../raw/bash-09-tuberas.md)
