---
type: "source"
title: "11: Comando TOUCH"
description: "El comando touch toca los timestamps de un fichero (por defecto los pone a la hora actual): -a cambia el acceso, -m la modificación, -d un tiempo arbitrario, -r usa un fichero de referencia, y -h actúa sobre enlaces simbólicos; importante para análisis forense."
youtube_id: "Cb2IqaosGrA"
url: "https://www.youtube.com/watch?v=Cb2IqaosGrA"
slug: "11-comando-touch"
published: "2024-10-06"
duration: "2:40"
recency_rank: 102
raw: "../raw/11-comando-touch.md"
tags: [touch, timestamps, ficheros, forense]
created: "2026-08-08"
updated: "2026-08-08"
---

# 11: Comando TOUCH

Resumen del comando touch. La palabra sugiere tocar o toquetear: touch sirve para toquetear un fichero. Aunque lo más habitual es usarlo para crear un fichero nuevo vacío (comportamiento por defecto), en realidad sirve para cambiar los tiempos de acceso, modificación o timestamps de un archivo, así lo dice la descripción del comando. Por defecto, touch cambia el conjunto de timestamps al tiempo actual del sistema; eso sí, el usuario que cambia estos tiempos debe tener permisos de escritura del archivo y no necesariamente ser el propietario, depende del sistema. Con stat se ven los detalles del fichero: los tiempos change y birth, si soportado, no se pueden cambiar de forma directa con este comando. Opciones: -a (o --time=atime) cambia el tiempo de acceso a la fecha y hora actual — también se cambia el change time, porque el sistema operativo estima que cambiar metadatos del fichero es un cambio en el fichero; -m (o --time=mtime) cambia el tiempo de modificación, y también actualiza el change time. Cada sistema operativo y arquitectura tiene su propio diseño y se comporta de una manera determinada con los timestamps, especialmente importante para análisis forense. -d o --date establece un tiempo arbitrario, con muchas formas de indicarlo: fechas, horas, combinados, o timestamps relativos como hace un año, mañana, ayer o este lunes. -r o --reference igual al archivo usa un fichero como referencia; combinado con -d, el timestamp del fichero es la referencia para el tiempo especificado en -d. Para enlaces simbólicos hay que usar -h o --no-dereference (puede no ser posible, depende del sistema). -t permite indicar el timestamp de una forma concreta.

## Concepts covered

- [El comando touch](../concepts/touch.md)
- [Opciones de touch](../concepts/touch-opciones.md)

## Entities

- [touch](../entities/tools/touch.md)

## Key moments

- **[0:00:19]** touch crea un fichero vacío por defecto, pero en realidad cambia los timestamps
- **[0:00:34]** stat muestra los tiempos; change y birth no se cambian directamente
- **[0:00:50]** -a cambia el tiempo de acceso; -m el de modificación; ambos actualizan el change time
- **[0:01:24]** -d establece un tiempo arbitrario: fechas, horas o relativos (ayer, hace un año)
- **[0:01:48]** -r usa un fichero de referencia; -h para enlaces simbólicos; -t timestamp concreto

## Transcript

[Raw transcript](../raw/11-comando-touch.md)
