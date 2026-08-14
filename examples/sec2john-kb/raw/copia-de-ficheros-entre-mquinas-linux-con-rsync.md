---
type: raw-transcript
title: "Copia de ficheros entre máquinas linux con rsync"
youtube_id: 0_W-E7deuRk
url: https://www.youtube.com/watch?v=0_W-E7deuRk
slug: copia-de-ficheros-entre-mquinas-linux-con-rsync
published: "2024-12-11"
duration: "4:56"
fetched_at: 2026-08-08
immutable: true
---

## Transcript

**[0:00:00]** Comando rsnc seguro que te suena porque es una utilidad de copia de ficheros Generalmente directorios completos y de forma remota aunque también se puede realizar de forma local es famoso por su transmisión Delta es decir enviar solamente las diferencias que hay entre Los ficheros de origen y de destino su

**[0:00:16]** uso más extendido es para realización de backups en el sistema y sincronización de directorios o Mirroring hay dos maneras de utilizar rsnc en remoto la primera es empleando una sel remota ssh que nos permita Acceder al destino y poder realizarla copia o bien Llamando al demonio rsnc que debe estar corriendo

**[0:00:33]** en la máquina de destino mediante tcp el uso básico de rsnc es rsnc opciones que las veremos después y especificamos un origen y un destino cuando utilizamos rsnc en remoto lo podemos hacer de dos formas una es hacer un Pull del destino hacia el origen y otra es hacer un Push

**[0:00:49]** desde el origen hacia el destino el Pull lo realizamos con rsn y las opciones concretas y especificamos un usuario de la máquina destino @el Host dos punos y el Paz hacia el destino y para el Push lo contrario utilizamos R5 opciones y el origen en nuestra máquina local y user @

**[0:01:08]** Host + do el paz en el destino de la máquina destino vamos a hacer un ejemplo de Push desde la máquina origen que es la que tenéis arriba el Cali y abajo el parrot que es la máquina de destino Este es el directorio que vamos a enviar que

**[0:01:21]** tiene una serie de subdirectorios y ficheros anidados hacia dentro vamos a enviar toda esta estructura a nuestra máquina de destino utilizamos menosa que es un acceso rápida utilizar muchas sub opciones de golpe por ejemplo menos l men r menos p que lo que hacen es enviarnos en modo archivo todo lo que

**[0:01:37]** haya dentro de este directorio utilizamos V como verbose para obtener más información en pantalla de lo que está ocurriendo Y por último le pemos inclu un Z para que comprima todo este directorio lo envíe por red de una forma más reducida luego especificamos toda la ruta del directorio que queremos enviar

**[0:01:52]** Sin poner el barra al final y ahora especificamos el destino user @ la IP dos puntos y el directorio final de destino que en mi caso va a ser el que vemos aquí home user documentos con un Slash al final aquí nos sale una conexión ssh nos pide el

**[0:02:10]** password ni que decir tiene que ssh debe estar funcionando nuestra máquina de destino nos ha hecho un resumen de todo lo que ha enviado lo comprobamos en destino vemos Que efectivamente se ha creado la carpeta bas Y si le hacemos un Tri vemos que es exactamente una réplica

**[0:02:25]** de lo que teníamos en el origen vamos a eliminar por ejemplo el directorio Bass 9 Vale y vamos a ejecutar en origen el mismo Comando de antes veis que no nos lo ha enviado todo simplemente lo concerniente al directorio Bass 9 que es el que falta en destino pero cómo sabe ring qué tiene

**[0:02:45]** que enviar y que no porque ya existe rsin utiliza por defecto una función de check rápido es decir comprueba que no haya cambiado el tamaño del fichero ni la fecha de modificación esté por delante o por detrás a veces Esto no es suficiente entonces podemos hacer uso de

**[0:02:57]** la opción menos c que lo que va a hacer es un un check samam o una suma de verificación de archivo por archivo en el origen y en el destino y va a compararlas la desventaja es que se van a generar muchas operaciones de entrada y salida tanto en el origen como el

**[0:03:09]** destino el envío va a ser más lento la comprobación sin embargo será más precisa ahora hacemos un ejemplo de un pool especificamos el origen que va a ser todo este home user documentos y vamos a especificar el archivo myfile TX en este caso solamente este fichero y ahora especificamos el destino

**[0:03:30]** que es nuestra máquina local le decimos home commands bas sin más tener en cuenta que aquí nos pide el password para en la conexión ssh del usuario user en la máquina 138 de nuestra red local que es el parrot vale hemos recibido ese fichero haciendo un Pull Y

**[0:03:52]** es que las opciones que tenemos con este Comando son enormes tenemos un Man page lleno de ellas la opción menos c que la hemos utilizado la opción menos V de verbose Sin embargo la opción update es interesante porque permite saltarse archivos que estén modificados en destino es decir no los machacamos desde

**[0:04:08]** el origen muchas opciones para especificar permisos o conservación de permisos Cómo tratamos los enlaces simbólicos en origen en destino Cómo tratamos los atributos extendidos listas acl en caso de que existan de Los ficheros usuario y grupo de los nuevos ficheros creados en destino qué debemos hacer a la hora de eliminar ficheros

**[0:04:27]** eliminar ficheros extraños en destino destino Cómo hacer una comprobación rápida solamente por el tamaño utilizar compresión Cómo incluir o excluir ficheros siguiendo un patrón tipo lael asterisco con ciertas extensiones mostrar una barra de Progreso etcétera esto por lo menos da para varios tutoriales dejadme en los comentarios si

**[0:04:47]** os gustaría ver la otra opción la de conectar con un demonio rsnc en destino para ello habría que configurarlo acordem y permitir las llamadas desde el exterior

