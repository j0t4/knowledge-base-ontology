---
type: raw-transcript
title: "HackMyVM - Venus - Level 23"
youtube_id: BFG2-OCon9M
url: https://www.youtube.com/watch?v=BFG2-OCon9M
slug: hackmyvm-venus-level-23
published: "2026-01-24"
duration: "3:32"
fetched_at: 2026-08-07
immutable: true
---

## Transcript

**[0:00:00]** La usuaria Isabel ha dejado su password en un fichero en la carpeta etcd, pero no recuerda el nombre. Sin embargo, tiene dict.txt que puede ayudarle a recordar. Bueno, lo primero vamos a ver qué contiene este dict.txt. Vale, vemos que son pues nombres de ficheros en una lista y alguna cosa más

**[0:00:17]** por lo que veo. Y bueno, vamos a viajar a nuestro directorio destino que es etcd. Vale, estoy ahí y hacemos un LS. Pero, ¿qué ocurre aquí? LS no puede abrir el directorio actual XDG porque no tiene permisos. Vemos los permisos de este directorio, no somos root, con lo cual

**[0:00:35]** somos un usuario externo. Nos aplica el último grupo de permisos y aquí vemos que tenemos solamente el permiso de ejecución, no tenemos ni de escritura ni de lectura y LS necesita el permiso de lectura para poder hacer un listado de los contenidos de este directorio. El permiso de ejecución en directorio

**[0:00:52]** significa que yo puedo atravesar, puedo navegar ese directorio. Entonces, en este directorio estamos a ciegas. Sabemos que contienen ficheros, al menos uno, que es el que tiene nuestra contraseña, pero no sabemos su nombre, no podemos acceder a él. ¿Cómo lo averiguamos? En el fichero dict.txt habrá alguno de ellos que sí que existe.

**[0:01:10]** Tenemos que iterar ese fichero para intentar encontrarlo dentro de este directorio. Hackma bien. Venus ejercicio 23. Isabel. Si a su vez le unimos con una tubería con el comando Sharks, lo que me va a hacer es unirlos todos como si fueran los parámetros de otro comando. La idea es que si yo hago un

**[0:01:27]** cut del fichero A, del fichero B, del fichero C, lo que me va a hacer es unir los contenidos de cada uno de ellos y me los va a mostrar por salida estándar, ¿no? Englobo esto dentro de dólar y paréntesis y por delante le hago un cut. Lo que estoy haciendo es un cut de la

**[0:01:39]** primera línea del fichero más la segunda línea del fichero más la tercera línea del fichero, etcétera. Y me va a intentar mostrar el contenido por pantalla. Y aquí que vemos que la mayoría de ellos no existe dentro de ese directorio, pero hay uno que sí y ya nos

**[0:01:50]** está mostrando la contraseña. Otra forma de hacerlo con AWK es la operación system para poder ejecutar un comando del sistema. En este caso va a ser CAT, del directorio en el que estamos buscando y dólar un y del fichero nuestro home dict.txt. ¿Qué ocurre? Tenemos la misma salida.

**[0:02:07]** Veamos la contraseña y una última manera, utilizamos el constructo nativo while para leer ese fichero de diccionario. Read line. Y lo mismo, hacemos un cut, le indicamos dolline punto y coma tan y le inyectamos nuestro dict.txt. misma salida de antes. Ahí está la contraseña, pero podemos mejorarlo un

**[0:02:27]** poco. Si aquí hacemos un dos y lo derivamos a dep nul, vamos a prescendir de toda la salida de errores que no nos interesa. Aquí directamente nos va a sacar la contraseña y podríamos hacer alguna cosa más. Por ejemplo, abrimos y cerramos corchetes para indicarle un condicional y le decimos que si la

**[0:02:42]** salida del comando anterior es igual a cer, la mayoría va a ser uno con un a continuación eco file dos puntos y por ejemplo line, ¿vale? Y con un a continuación le indicamos la palabra especial break que me va a sacar de este bucle. ¿Por qué? Porque ya lo hemos

**[0:02:58]** encontrado y vamos a evitar procesar el resto de líneas del fichero diccionario. Punto y coma. Done. Y aquí tendríamos nuestra salida. Nos sale el password y además nos dice qué fichero es al que tenemos acceso. De modo que si yo ahora hago un cut de RMI, es que no funciona

**[0:03:16]** el tabulador. Tengo que escribirlo entero porque no tengo permisos para leer este directorio. Entonces sí me lo muestra. Todo esto para encontrar el fichero del cual no sabíamos el nombre y no podíamos revisarlo haciendo un LS del directorio. Te veo en el siguiente.

