---
type: raw-transcript
title: "11: Comando TOUCH"
youtube_id: Cb2IqaosGrA
url: https://www.youtube.com/watch?v=Cb2IqaosGrA
slug: 11-comando-touch
published: "2024-10-06"
duration: "2:40"
fetched_at: 2026-08-08
immutable: true
---

## Transcript

**[0:00:01]** Comando Touch cuando yo digo Touch qué os sugiere la palabra tocar o toquetear no pues Touch sirve para toquetear un fichero yo Honestamente he usado este Comando siempre para crear un fichero nuevo vacío que es el comportamiento que tiene por defecto pero en realidad sirve para cambiar los tiempos de acceso

**[0:00:19]** modificación o timestamps de un archivo así lo dice la descripción del Comando y efectivamente tiene opciones a tal efecto por defecto Touch cambia el conjunto de Time stamps al tiempo actual del sistema tema Eso sí el usuario que cambia estos tiempos debe tener permisos de escritura del archivo y No

**[0:00:34]** necesariamente ser el propietario del mismo depende un poco del sistema usamos El Comando stat para ver los detalles del fichero los tiempos change y birth si soportado no se pueden cambiar de forma directa con este Comando para cambiar el tiempo de acceso de un fichero a la fecha y hora actual usar

**[0:00:50]** Touch men a y el archivo hay que mencionar que también se cambia el change Time Ya que en este caso mi sistema operativo estima que cambiar metadatos del fichero es un cambio en el fichero también es posible con la opción larga menos menos Time igual a Time Access o use para cambiar el tiempo de

**[0:01:06]** modificación usa menos m o la opción larga menos menos Time igual a mtime modify en este caso también actualiza el change Time una nota cada sistema operativo arquitectura tiene su propio diseño y se comporta de una manera determinada con los timestamps de ficheros esto es especialmente importante para análisis forense Si

**[0:01:24]** queremos Establecer un tiempo arbitrario empleamos la opción menos d o menos menos date y un time stamp haí ha muchas formas de indicar un Time stamp en Linux por fechas por horas o un combinado incluso timestamps relativos Como por ejemplo hace un año mañana ayer o este [Música]

**[0:01:48]** lunes si no queremos generar un timestamp desde cero Pero tenemos un archivo que nos sirve de referencia entonces podemos usar la función menos r o menos menos reference igual al archivo si se combina con osd el Time stamp del fichero es la referencia para el tiempo especificado en

**[0:02:06]** osd para enlaces simbólicos hay que usar menos h o menos menos no reference puede que no sea posible esta acción depende del sistema existe otra opción general menos t que permite indicar el Time stamp de esta forma y con esto ya estás al día con el comando Touch ahora puedes tocar con

**[0:02:27]** conocimiento de causa el botón del like o dejarme un comentario al respecto apoyándome en crear esta librería Man Express de comandos de linus como este Muchas gracias Un abrazo cuidaros y chao

