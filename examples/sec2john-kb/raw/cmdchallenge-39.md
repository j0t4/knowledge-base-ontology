---
type: raw-transcript
title: "CmdChallenge 39"
youtube_id: THD2JhXpfPg
url: https://www.youtube.com/watch?v=THD2JhXpfPg
slug: cmdchallenge-39
published: "2024-12-10"
duration: "3:10"
fetched_at: 2026-08-08
immutable: true
---

## Transcript

**[0:00:00]** volvemos command challenge 39 nivel florecilla Rosa hay archivos en este reto con diferentes extensiones elimina todos los archivos que no tengan punto txt ni punto exe como extensión recursivamente en el directorio actual de trabajo vale vamos a ejecutar un f punto para ver qué tenemos en ese directorio y vemos Que hay muchos

**[0:00:20]** ficheros con diferentes extensiones lo que nos pide el ejercicio es que eliminemos todos los que no tengan punto exe ni punto txt es decir pues la mayoría de ellos vamos a utilizar f f punto menos type F de ficheros y a esto le vamos a concatenar con una tubería

**[0:00:39]** con grep vamos a decir que utilicemos expresiones regulares extendidas V para lo contrario es como una negación de las expresiones que vienen a continuación y como tenemos Dos discriminantes punto txt y pun ex tengo que aplicar un men e por cada uno de ellos para el primero directamente le

**[0:00:56]** digo asterisco txt y no nos olvidemos del final de línea que es el dólar Y de nuevo menos e con asterisco exe lo mismo con finalización dólar esto nos devuelve el listado que queremos eliminar pero a esto le hacemos con un sharks RM y así debería funcionar por qué utilizo sarks porque de un

**[0:01:19]** listado lo que hace sarks es cogerme línea a línea Y pasarlo como parámetro al comando que viene después de sars que es RM vale Y ahí estamos y ahora ya somos una rosa el símbolo del Amor Vale otra variante confine podemos agrupar los dos menos es en uno utilizando un tipo especial de

**[0:01:40]** notación que es puntoasterisco txt dólar y le metemos una barra vertical exe y lo mismo dólar esto nos permite agruparlo es una ligera variante que hace el comando más corto también funciona podemos utilizar find exclusivamente sin andar con tuberías ni grebs ni find es un comando super completo menos

**[0:02:03]** type F permite la palabra not Y si le seguimos con un name menos name hacemos un asterisco txt y lo mismo asterisco Excel podemos utilizar el menos exec RM abro y cierro llave contra barra punto y coma esto debería funcionar y efectivamente funciona y ya por último vamos a utilizar sustitución de

**[0:02:29]** comandos de la porque estamos muy locos voy a el último Comando este de Aquí le voy a quitar la parte de eliminar lo voy a envolver entre paréntesis y le voy a indicar antes del paréntesis ó y antes de todo esto El Comando que quiero ejecutar sobre el

**[0:02:46]** resultado de ese Comando que vemos envuelto es decir si yo le digo RM de todo esto lo que va a hacer la s es primero va a resolver este Comando me va a devolver un listado Y eso lo va a utilizar de entrada para nuestro Comando anterior que en este caso es RM y ahí lo

**[0:03:01]** tenemos Si es que somos unas máquinas vamos a por esa rosa ojo nivel 40 seguir por ahí un abrazo y chao

