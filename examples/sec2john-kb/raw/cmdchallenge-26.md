---
type: raw-transcript
title: "CmdChallenge 26"
youtube_id: 0lp2dWxZrhY
url: https://www.youtube.com/watch?v=0lp2dWxZrhY
slug: cmdchallenge-26
published: "2024-11-07"
duration: "2:30"
fetched_at: 2026-08-08
immutable: true
---

## Transcript

**[0:00:00]** resolvemos command challenge 26 nivel tigre este es para mí el ejercicio más difícil de todos los que hemos visto hasta ahora renombra todos los ficheros eliminando la parte de la extensión del fichero del directorio actual recursivamente cuando hablamos de renombrar ficheros nos viene a la cabeza El Comando move mv sin embargo move no

**[0:00:20]** tiene la capacidad de renombrar múltiples ficheros a la vez tendríamos que inventar algo en bas un Loop algo que nos permitiera hacerlo de for recursiva en múltiples ficheros por eso es interesante utilizar otro Comando que realmente es una llamada al kernel que es el comando rename es poco conocido

**[0:00:40]** pero se puede emplear utilizamos un find asterisco menos type todos los ficheros de este directorio hacia abajo usamos una tubería y le decimos rename y rename permite una sintaxis similar a set abro una comilla simple y le digo s de sustitución la segunda parte va a ser presión regular por la que queremos

**[0:01:01]** machear que en este caso es el punto a partir del punto está la extensión y todo lo que venga después de la extensión lo vamos a eliminar para eso la tercera parte del Comando la nada y así debería funcionar efectivamente la segunda forma de hacerlo es bastante tediosa hasta

**[0:01:21]** aquí todo igual utilizamos un - sec y aquí lo que hacemos es utilizar un sh - C para poder utilizar el comando move y se lo decimos así move tiene dos partes fichero origen y fichero destino el fichero origen como estamos dentro de un find acordaros que se representa de

**[0:01:38]** esta forma esto es como si fuera una variable abre y cierra la llave y después nuestro fichero sin la extensión cómo lo podemos hacer Tenemos que abrir una expansión de la cell Y esto es una de las formas de hacerlo no la única y le decimos que haga un eco de ese nombre

**[0:01:55]** de fichero pero lo vamos a procesar de manera que eliminemos la extensión para eso utilizamos El Comando Cat con un menos d del punto es decir vamos a cortar el fichero por el punto y cogerías el campo uno que es la parte sin el punto que es justo lo que

**[0:02:12]** queremos cerramos paréntesis cerramos la comilla simple y acordaros que dentro de un fine hay que indicar el final de esta forma vale Y eso funciona como veis bastante complejo y el siguiente galop vamos con un caballo un abrazo nos vemos en el siguiente chao

