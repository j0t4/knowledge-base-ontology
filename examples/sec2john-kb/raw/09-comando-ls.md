---
type: raw-transcript
title: "09: Comando LS"
youtube_id: -koyGujsJeI
url: https://www.youtube.com/watch?v=-koyGujsJeI
slug: 09-comando-ls
published: "2024-09-29"
duration: "4:15"
fetched_at: 2026-08-08
immutable: true
---

## Transcript

**[0:00:00]** Comando ls este Comando es uno de los comandos más utilizados en Linux y estoy seguro de que lo has empleado en más de una ocasión no obstante El Comando ls ha acumulado tal cantidad de opciones a lo largo de los años que es muy probable que no estés aprovechando todo su

**[0:00:13]** potencial vamos a analizarlo en detalle empleando ejemplos en la cell y planteando situaciones en la que podamos explotar todas sus opciones vamos al lío ls lista de información sobre ficheros y directorios por defecto lista el contenido del directorio pasado por parámetro o el directorio local y lo hace no recur exclusivamente y

**[0:00:30]** excluyendo ficheros ocultos además en la salida muestra solamente el nombre del fichero por otro lado dicha salida por defecto se lista en orden alfabético Y si dicha salida es en el terminal se lista en una o varias columnas como comentaba al principio del vídeo hay muchas opciones y son casi todas

**[0:00:45]** combinables con lo que vamos a dividirlas según el propósito general el primero es opciones que determinan qué ficheros son listados por ls utiliza menos a o menos all para listar todos los archivos Incluyendo los ocultos que empiezan por un punto menos a mayúscula o menos menos Almost all

**[0:01:02]** casi todos igual que menos a minúscula pero ignora los apuntadores punto y punto punto menos B mayúscula o menos menos ignore backups algunos comandos generan archivos de backup como move que ya lo hemos tratado en otro vídeo menos B mayúscula ignora archivos que finalizan con el carácter de virgulilla

**[0:01:19]** menos d minúscula menos menos directory lista el nombre de los directorios como hace con el resto de ficheros no lista sus contenidos como siempre hay que hacer mención al tratamiento de enlaces simbólicos por el comando Por cierto echa un vistazo al vídeo sobre el comando Ln si no conoces lo que es un

**[0:01:35]** enlace en Linux por defecto ls si se le pasa un link simbólico a un directorio mostrará la información asociada al enlace simbólico y no al directorio referenciado este comportamiento se puede cambiar empleando opciones como os l the reference recuerda the reference siempre significa resolver el enlace primero usa menos menos hide igual a un

**[0:01:55]** patrón para ignorar aquellos ficheros en un directorio que cumplen un patrón est es Útil para alias de la cel por cierto consulta el vídeo sobre el comando alias si aún no lo conoces ahora bien en la cell es más útil usar menos menos ignor igual al patrón por último os r

**[0:02:11]** mayúscula lista el contenido de todos los subdirectorios de forma recursiva dámelo todo papi Vamos a por el segundo grupo opciones que determinan Qué información debe ser listada os l minúscula mítico significa formato largo es decir a cada nombre de fichero se le añade el tipo los permisos número de

**[0:02:29]** link duros propietario grupo tamaño y Time stamp menos menos full time muestra el tiempo completo menos G mayúscula o menos menos no Group no muestres el grupo menos h o human readable muestra los tamaños de Los ficheros en unidades comprensibles se usan potencias de 1024 menos i o inode muestra el número del

**[0:02:50]** inode echa un vistazo al vídeo de Ln para saber qué es un in - s solamente el tamaño del fichero a la izquierda del nombre se indica en bloques de memoria y vamos a por el último grupo que son opciones que permiten Ordenar el resultado menos c minúscula ordena por c

**[0:03:07]** Time o change Time menos F salida desordenada y mostrando todo sin colores os r reverse en función del orden actual por defecto es alfabético con reverse es al contrario menos s mayúscula por tamaño más grandes primero os t minúscula por m Time o tiempo de modificación del fichero los más nuevos

**[0:03:30]** primero os u minúscula por atime o tiempo de acceso os u mayúscula sin orden o Dicho de otro modo por el orden en el que se almacenan en el directorio útil cuando hay mucho archivo y puede llevar mucho tiempo ordenarlo menos x por extensión de fichero alfabéticamente los sin extensión van primero por último

**[0:03:52]** debéis saber que hay dos grupos más sobre formateo general y de nombres de fichero de los que no voy a hablar porque se me extendería el vídeo hasta límites insospechados vamos a ir terminando por aquí podéis hacerme un ls a la cuenta y listar vídeos de otros comandos que te puedan interesar dadme

**[0:04:08]** vuestro apoyo y amor en los comentarios y nos vemos en el siguiente vídeo un abrazo chao

