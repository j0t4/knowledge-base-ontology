---
type: raw-transcript
title: "CmdChallenge 32"
youtube_id: knHEI7l4WVg
url: https://www.youtube.com/watch?v=knHEI7l4WVg
slug: cmdchallenge-32
published: "2024-11-25"
duration: "2:04"
fetched_at: 2026-08-08
immutable: true
---

## Transcript

**[0:00:00]** resolvemos command challenge 32 nivel hamster imprime el archivo f.txt pero solamente imprime la primera instancia de cada línea duplicada Incluso si los duplicados no aparecen uno junto al otro ten en cuenta que el orden importa así que no ordenes las líneas antes de eliminar los duplicados una forma fácil de eliminar líneas

**[0:00:21]** duplicadas en un fichero es primero ordenarlo y después eliminarlos con un comando tipo Unique pero aquí el ejercicio nos lo está negando está pidiendo que no ordenemos y que mantengamos el orden en la salida eliminando los duplicados es decir que si la línea dos es igual a la línea seis

**[0:00:39]** vayamos recorriendo el fichero cojamos la dos la dejemos hasta que lleguemos a la seis la seis está duplicada con la dos pero eliminemos las sexas es decir no alterando el orden del fichero necesitamos de alguna forma ir almacenando lo que vamos encontrando y manteniendo Ese Conjunto de datos en una

**[0:00:56]** Ray donde podamos ir comparando contra él a medida que vamos encontrando y así mantendría a mí solo se me ocurre una forma relativamente fácil de hacerlo que es utilizando El Comando avk con awk le decimos Ya ves como suele ser la forma habitual vamos a utilizar una condición If creamos una rray que se

**[0:01:19]** llame vistos utilizamos el dólar un dentro de ese rray esto quiere decir que si la línea actual no está dentro de la Ray por eso igualamos a cero entonces la imprime Por qué Porque no está duplicada sin embargo si la línea Ya está no la va a imprimir que es justo lo

**[0:01:38]** que queremos y como procesamos secuencialmente de arriba a abajo solamente nos va a imprimir las líneas la primera de que las encuentra aquí hay que decirle en algún sitio que nos agregue esa línea a la Ray y esto se hace con un autoincremental vale le indicamos el fichero y listo nos hemos convertido en

**[0:01:55]** un oso qué osito más mono damos otro pasito hacia uno

