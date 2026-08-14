---
type: raw-transcript
title: "CmdChallenge 17"
youtube_id: iTkCjGzq_sA
url: https://www.youtube.com/watch?v=iTkCjGzq_sA
slug: cmdchallenge-17
published: "2024-10-08"
duration: "2:15"
fetched_at: 2026-08-08
immutable: true
---

## Transcript

**[0:00:00]** resolvemos command challenge 17 nivel escorpión pues me han hackeado Alguien ha entrado en mi ordenador y me ha hecho un ejercicio el 16 yo lo he dicho mientras hagas los ejercicios A mí me da igual así que adelante Bueno vamos al lío extrae todas las direcciones ip de

**[0:00:14]** los archivos que empiezan con el nombre access.log imprime una dirección IP por línea podrías hacerlo aquí tenemos que usar patrones la parte compleja del ejercicio es el patrón para la IP vamos a proceder primero utizar grep le añadimos el operando menos r para recursivamente Acceder al interior de los eh ficheros

**[0:00:36]** de acuerdo y luego le vamos a decir también que utilizamos expresiones extendidas para el matching y o en este caso el patrón va a ser sobre ips nos va a extraer las ips que es lo único que queremos si hay más strings alrededor los va a eliminar y ahora abrimos

**[0:00:51]** comillas simples una IP tiene cuatro bloques separadas por tres puntos lo que le tenemos que decir es que cada bloque puede estar formado de un a tres dígitos los dígitos están compuestos de 0 a nu y esto se va a repetir entre una y tres veces vale además hay que añadirle el

**[0:01:08]** escape y el punto Pero esto queremos que nos lo mida varias veces con lo cual le vamos a indicar con un paréntesis alrededor que esto se va a producir mínimo tres veces y hay que Añadir una cuarta vale la cuarta que es exactamente lo mismo y sin punto al final vale ese

**[0:01:24]** sería nuestro patrón para ips Ahí está nos hemos convertido en una mosca otra opción find pun log asterisco y ahora tenemos dos variantes la más fácil que es utilizar una tubería un sarks realmente es la que mejor se recuerda vale la única diferencia aquí es que no estoy utilizando El men r

**[0:01:49]** porque no necesito ir recursivamente ahí estamos os explico la siguiente variante sobre este mismo tramo que es en vez de un shars con tubería lo que le decimos es un menos exec y recordar que grep necesita abre y cierra llave que escape.to coma esto es sintaxis que que saber vale Y esto

**[0:02:09]** también funciona nos vemos en el siguiente si no me hackean vamos a por la mosca un abrazo

