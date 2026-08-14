---
type: raw-transcript
title: "CmdChallenge 35"
youtube_id: d3RU1-YwEfY
url: https://www.youtube.com/watch?v=d3RU1-YwEfY
slug: cmdchallenge-35
published: "2024-11-30"
duration: "1:59"
fetched_at: 2026-08-08
immutable: true
---

## Transcript

**[0:00:00]** resolvemos command challenge 35 nivel pollito imprime todas las líneas coincidentes sin el nombre del archivo o el p hacia el mismo en todos los archivos bajo el directorio actual que empiezan con access.log donde la siguiente línea contiene el Stream 404 ten en cuenta que tienes que buscar recursivamente básicamente lo que nos

**[0:00:21]** piden es que cuando encontremos la línea que machea con un 404 imprimamos la anterior voy a utilizar find directorio actual le digo para ficheros que sean access.log asterisco le hacemos un nexe que vamos a utilizar awk Decimos lo primero que hay que detectar el patrón 404 eso se le dice

**[0:00:43]** así tenemos que ir acumulando la línea anterior en una variable para eso lo que voy a hacer es lo siguiente voy a definir una variable Que guarde la línea anterior la voy a llamar anterior igual y le digo que almacene la línea actual cuando encuentre 404 en el fichero yo ya

**[0:01:00]** tengo guardado la línea anterior y aquí antes de reasignar la lo que tengo que decir es que la imprima anterior y nos hemos convertido en un pavo real otra opción muy chula utilizando la expansión de la s del Comando anterior nos vamos a quedar con awk en lugar de utilizar un f lo que yo

**[0:01:23]** hago es ejecutar el mismo Comando awk explicado de antes utilizamos asterisco asterisco barra y decimos Access punto log asterisco aquí la cel va a expandir esto primero antes de ejecutar awk En qué se va a expandir esto en todos los ficheros en este directorio y hacia abajo que empiecen

**[0:01:44]** por access.log y después Tengan algo 1 2s 3 cu los que sean tal como nos pide el ejercicio y así funciona Aquí vemos que hemos obtenido el mismo resultado otro ejercicio que nos ventilamos seguir por ahí nos vemos en el siguiente un abrazo y chao

