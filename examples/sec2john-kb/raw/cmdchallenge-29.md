---
type: raw-transcript
title: "CmdChallenge 29"
youtube_id: RHzTbMsa05A
url: https://www.youtube.com/watch?v=RHzTbMsa05A
slug: cmdchallenge-29
published: "2024-11-19"
duration: "2:59"
fetched_at: 2026-08-08
immutable: true
---

## Transcript

**[0:00:00]** resolvemos command challenge 29 nivel vaca hay una mezcla de ficheros en este directorio que empiezan con letras y números imprime los nombres del fichero solo los nombres de Todos Los ficheros que empiezan con un número recursivamente en el directorio actual voy a hacer un ls - r que no nos

**[0:00:19]** soluciona el ejercicio pero nos permite ver qué es lo que hay ahí para explicarlo mejor vemos que hay un directorio padre con dos directorios hijos y que tienen ficheros que empiezan por números y por letras vale lo que nos pide el ejercicio es que solamente hagamos un listado con aquellos ficheros

**[0:00:34]** de todos los que hay aquí que empiezan por un número vale veo dos formas de hacerlo la primera tiene tres variantes podemos resolverlo con find find del directorio actual le indicamos que solamente nos interesan ficheros y aquí la primera variante utilizamos menos exec y le decimos que Solamente

**[0:00:52]** necesitamos el nombre del fichero no el path recordar que F nos devuelve PS le hacemos un base y le tenemos Abre llave cierra llave que dentro de exec ya sabéis que esto representa todo el p que nos ha pasado fine Vale y cerramos punto y coma voy a darle al intro no está completo

**[0:01:11]** pero para que veamos lo que vamos haciendo veis que hemos ya hecho un primer filtrado bastante decente añadimos una tubería y decimos que conrep y una expresión regular y utilizo expresiones regulares extendidas circunflejo que indica el primer carácter que nos vamos a encontrar de ese String solamente puede pertenecer al

**[0:01:28]** grupo del o al nu que es una cifra que es justo lo que nos pide el ejercicio y con esto ya funcionando de vaca a cerdo no voy a hacer ruidos de cerdos segunda variante si queremos evitar utilizar el comando exec podemos utilizar otro operando de fine que es

**[0:01:46]** print F como hemos visto de otros ejercicios si le decimos esto tanto por cento F y un salto de línea como le estamos aplicando el mismo filtrado después pues también funciona y una tercera variante podemos condensar todo esto exclusivamente utilizando find y La respuesta es sí find tiene un operando

**[0:02:04]** menos name en el que podemos indicarle ya directamente la expresión regular de cer a nu el primer carácter y luego un asterisco para lo que venga menos print F y con esto hemos condensado todo en un único Comando find y la segunda forma que es de pros podemos utilizar una

**[0:02:21]** expansión de la cell en la cell si yo utilizo barra barra asterisco barra doc por ejemplo me va a devolver ficheros exclusivamente ficheros hacia abajo desde el directorio en el que estoy que tengan una extensión punto Doc de acuerdo bas name bas name Y si le digo asterisco asterisco barra y aquí le

**[0:02:40]** decimos que tiene que empezar de 0 a nu y después otro asterisco si hago esto no va a funcionar nos da un problema hay que indicá selo con un parámetro el que funciona es menos s vale Y esto funciona y es el comando Pro el siguiente el número 30 vamos a hacer jamón con ese

**[0:02:56]** cerdito un abrazo chao

