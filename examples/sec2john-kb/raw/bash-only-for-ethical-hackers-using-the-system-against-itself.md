---
type: raw-transcript
title: "Bash only for ethical hackers: using the system against itself"
youtube_id: 4TZLbhAFbIg
url: https://www.youtube.com/watch?v=4TZLbhAFbIg
slug: bash-only-for-ethical-hackers-using-the-system-against-itself
published: "2026-02-02"
duration: "43:53"
fetched_at: 2026-08-07
immutable: true
---

## Transcript

**[0:00:00]** Vale, ¿cuál es el objetivo de este directo? El objetivo es comprender algunas de las capacidades que tiene BAS o fortalezas dentro de un contexto ofensivo muy limitado. Es decir, como atacante tengo acceso o gano acceso a una máquina en una red y esa máquina está muy limitada en cuanto a

**[0:00:17]** herramientas y comandos que yo puedo intentar instalar, que yo puedo eh utilizar y demás. ¿Vale? Living of the Land hace un poco referencia a eso, a utilizar lo que puedo, lo vivir de la tierra, de lo que me da este sistema y lo demás está muy limitado, ¿vale?

**[0:00:36]** Entonces, aprovechando la confianza que tiene, el 90 y pico% de las máquinas que existen con Linux tienen bas instalado, lo tienen como herramienta de terminal y también como herramienta de scripting, pues vamos a utilizarlo contra ella en un contexto muy específico, ¿vale? ¿Cuándo interesa utilizar bas? Pues cuando no podemos traernos herramientas

**[0:00:54]** de fuera o descargarlas de alguna manera de internet porque está limitado, capado, hace demasiado ruido, nos evidencia demasiado en esa posible red y los elementos de defensa de la misma y no podemos traerlas o cuando no podemos siquiera ejecutarlas porque aunque las traigamos el administrador puede tener directorios en los que establece ciertas

**[0:01:11]** restricciones y no es posible ejecutar ni binarios ni scripts. Otra es cuando no podemos establecer un túnel SSH. Yo, como vamos a ver, me voy a conectar por SSH a esa máquina y no puedo establecer un port forwarding desde una herramienta como Burp para monitorizar el tráfico en

**[0:01:27]** esta máquina o cualquiera de las que podamos saltar en una cadena de ataques. Luego otro extra es cuando queremos ser menos ruidos. herramientas como NMAP si se pueden configurar muy de forma muy fina, pero BAS también lo puede hacer y también podemos eh dentro de nuestra de nuestro script de forma manual podemos

**[0:01:50]** de alguna forma modularlo y afinarlo para que no sea demasiado ruidoso y no llame la atención, ¿no? Es otra de las ventajas que puede llegar a tener. ¿Vale? Entonces, sin más, vamos a ver el escenario que tenemos. En este caso, yo me voy a conectar por SSH a esa máquina como el usuario Gest.

**[0:02:09]** Vale, bueno, y estamos aquí. Lo primero que vemos somos usuario guest y además tenemos el entorno muy limitado. Evidentemente en AP, pero es que no está ni PIN, no está Telnet. Herramientas que normalmente sí que estarían en una máquina Linux si no se ha controlado. De acuerdo. Eh, sí que tenemos Grap,

**[0:02:27]** tenemos a WK, tenemos set, que son herramientas básicas, tenemos Col, tenemos WET. Bueno, eso sí lo tenemos. e pero no tenemos el resto de herramientas y por alguna razón está bastante capado. Vamos a ver un momentito las rutas IP root eh show para ver cómo está configurada la red de esta máquina. Y

**[0:02:51]** bueno, vemos que tenemos una primera interfaz hacia esta red que es la red necesaria para conectarme yo por SSH a través de la que he llegado. Y luego tiene una segunda interfaz que conecta con una red interna 192 168 56. Y yo tengo la IP10 dentro de esa red.

**[0:03:09]** ¿Vale? Entonces, bueno, h voy a ejecutar otro comandito que es e SS men- apt eso. Es y aquí estamos viendo las conexiones que hay ahora mismo establecidas entre esta máquina y otras. Simplemente está conectado por SSH un usuario que soy yo mismo y el puerto SSH está escuchando.

**[0:03:30]** No hay ninguna conexión más de la que digas, "Vale, hay algunas otras eh máquinas conectadas y está haciendo algo con otras máquinas de alguna red, no hay." Vale, entonces nuestro objetivo no es esta máquina como tal. Nuestro objetivo es escanear esa subred interna buscando host víctima, host que

**[0:03:49]** puedan ser explotables. ¿Cómo lo vamos a hacer? Vamos a utilizar un script envas que nos haga esto de forma artesanal, ya que no podemos ejecutar una herramienta ni traernos otra herramienta. Repito, ese es un poco el contexto que me vale para explicar un poco las potencias que tiene base en este en este caso, en este

**[0:04:06]** contexto. ¿Vale? Bueno, pues lo primero que vamos a hacer es crearnos nuestro script. El directorio home hay un directorio solution, pero no está activo. ROUT nos lo ha denegado. Sí que están las soluciones ahí dentro. es si compartimos esta máquina al final pues tener un sitio donde están y se puedan utilizar

**[0:04:24]** para pruebas por vosotros si estáis interesados, ¿vale? Para ahí están. Entonces, lo primero que vamos a hacer es crear un fichero que se llame touchscan.sh a esto con un ampan eh le vamos a indicar que ya de paso le dé los permisos de ejecución. C mod +x a

**[0:04:42]** scam.sh. Vale, hago un nano y ya estamos listos para crear nuestro script. Primera instrucción binh, no es nuestro shban, es la instrucción que se le da al sistema de qué debe ser el intérprete de este script de texto. Pero podemos ser un poco más finos si podemos decirle user bin MAS.

**[0:05:11]** Aquí, ¿qué estamos haciendo? Estamos utilizando la utilidad M, que está en todos los sistemas Linux como algo básico, lo que hace es buscar la ruta adecuada hasta el intérprete bas. Si por alguna razón en la máquina en la que ejecuto yo este script no está en la ruta Binbass, pues M se va a encargar de

**[0:05:28]** buscarla y ejecutarla correctamente. ¿Vale? Primera parte, vamos a ejecutar, vamos a crear, perdón, una función que se llame usage. Abro y cierro paréntesis. y cierro ahí la llave, ¿de acuerdo? Y aquí, bueno, os imagináis qué vamos a decirle, vamos a decirle cómo se tiene que utilizar esta herramienta o este comando desde la

**[0:05:50]** terminal e eco usage dos puntos. Y aquí podría indicarle el nombre del comando, scam.shsh, pero en lugar de eso, si el día de mañana le cambiamos el nombre, habría que retocar esto. Utilizamos la variable especial dólar cer0, que ya me está tomando el nombre del script cuando esto se ejecute. ¿Vale? Y aquí vamos a

**[0:06:11]** pasarle un parámetro. Se lo voy a indicar así. Esto es simplemente informativo. Ahora lo veremos en acción. Subnet. Y lo que necesitamos es 1 2 3 1 2 3 1 2 3. Ese segmento de red que es el que vamos a escanear, ¿vale? De esa red interna que veríamos antes. Y por

**[0:06:26]** ejemplo, le voy a indicar, bueno, esto ya está, perdón, así mejor. Así. Vale, aquí le voy a dar un eco. Eco. Vamos a ver si soy capaz de escribir bien. Eco. Eh, saliendo puntos suspensivos. Y ahora un exit. Exit. Así le tengo que indicar un cero o uno.

**[0:06:55]** Bueno, realmente no tendría que indicarle nada, pero si le indico cero es que la salida es correcta. Es decir, si alguien desde fuera está comprobando si esto se ha ejecutado bien con una variable especial que veremos ahora, pues no es correcto. Eh, realmente ha habido algún problema, por eso te estoy

**[0:07:08]** mostrando la función usage para que utilices bien el comando. Entonces, algo distinto de cero nos sirve. Y ahora vamos a tratar ese parámetro, ¿vale? ¿Cómo lo vamos a hacer? Muy sencillo. En bas tenemos varias formas de establecer condicionales. El doble corchete, el corchete simple o el comando test. Estos

**[0:07:25]** dos son equivalentes, son iguales, son de hecho comandos como tal. Dentro va la condición. Imaginaros A = B. Si A = B. Si test A = B. Escribiría así. Y en el corchete doble sería lo mismo. A = B. ¿Qué diferencia hay entre este y este? En doble corchete permite expansiones

**[0:07:46]** dentro, expansiones de tipo globin, por ejemplo, punto txt y demás que el corchete simple, ¿no? Y en resumidas cuentas, el doble corchete para mí es más moderno, más manual, es una sell keyword, no es exactamente un comando, pero nos sirve de forma más natural para establecer ciertas condiciones. A mí normalmente me suele

**[0:08:07]** salir de primeras como el que uso. ¿Vale? Entonces, vamos a comprobar que nos han pasado el número de parámetros adecuado. Dólar almohadilla indica el número de parámetros que nos han pasado del exterior. Si ese número es uno, porque esperamos un parámetro, vamos a establecer una condición ternaria en

**[0:08:25]** bas. Se va a ejecutar lo que venga a continuación del y si no se va a ejecutar lo que venga a continuación del or. Esto es una manera resumida de hacer un if then else, ¿vale? Se podría hacer, pero esto es mucho más compacto y más rápido de escribir.

**[0:08:42]** ¿Vale? ¿Qué hacemos? Pues creamos nuestra variable subnet y lo vamos a igualar entre comillas dobles a dólar 1, que es el primer parámetro. Y si no, fácil hacemos referencia a usage, nuestra función anterior. Listo. Voy a parar aquí. Voy a crearme otra eh cell aquí abajo. Voy a conectarme al mismo entorno

**[0:09:14]** simplemente para poder ejecutar aquí nuestro script. Si yo ejecuto scam.sh, pues estamos viendo que efectivamente nos ha dado un mensaje de salida. ¿Por qué? Porque no le he pasado ningún parámetro. Alo ser uno, el número de parámetros es cero, pues se ha ejecutado no el AND, sino lo que viene en el OR,

**[0:09:34]** el usage, que es nuestra función, y nos está diciendo, oye, utiliza scan.sh indicándome un parámetro que sea de este estilo. Perfecto. De hecho, si hago un eco dólar interrogación, otra variable de bas, me está devolviendo uno, que es S1 de ese exit. Vale, salida errónea porque no es cero. Ahora, si yo utilizo

**[0:09:54]** Scan SH y además ahí nos está dando una salida correcta, cero. Vale, no hemos hecho nada, pero vamos por buen camino. Ahora vamos a entrar directamente en el for. Pero antes de ello, para hacer el escáner, voy a tener que definir una variable que se llama Cort porque me la he inventado, ¿eh? Y esto

**[0:10:14]** va a tener un puerto común. ¿Por qué? Y para esto vamos a explicar lo siguiente. Dentro del directorio dev, en nuestro sistema hay varios dispositivos, de hecho no son ficheros como tal, son representaciones en el userpace, en el espacio de usuario, que permiten representar eh elementos dispositivos de

**[0:10:33]** bloques como son discos duros, dispositivos virtuales como son de cer, dev nul también, que son no son físicos, no existen como tal, pero tienen un comportamiento interesante. las TTI, que son dispositivos de caracteres, que son, bueno, consolas y otro otra serie de recursos como la RAM, ¿de acuerdo? Están

**[0:10:53]** aquí representadas directamente. No está representado el que vamos a utilizar para el escaneo de IPs y puertos, pero es básicamente lo siguiente. Voy a hacer un eco y con una redirección de salida estándar, mandándole un salto de línea, estamos eh haciendo referencia a TCP. TCP le tenemos que pasar una IP y un puerto.

**[0:11:14]** Esto, ¿qué le está diciendo a nuestro intérprete? Le está mandando la señal al kernel de establecer una conexión por el protocolo TCP entre una IP y un puerto origen, que probablemente los cree aleatorios de mi máquina, de esta máquina, a una IP y puerto destinos, que son estas de aquí.

**[0:11:32]** No podemos omitir el puerto. La conexión TCP siempre va de una IP y puerto a otra IP y puerto. No podemos variar lo siguiente. Claro, nosotros tenemos que indicarle un puerto que vamos a escanear dentro de nuestra red. La IP o el segmento de de la red lo tenemos, pero

**[0:11:48]** ¿qué puerto usamos? Bueno, pues uno común, uno que pueda estar abierto en la mayoría de los casos. Yo voy a indicar el 22, que es el puerto SSH, ¿vale? que normalmente las máquinas en una red para administrarse lo tienen abierto. Si no, podríamos utilizar el 80, que es otro

**[0:12:03]** candidato, pero no todas las máquinas tienen un servidor web o algo en el 80, ¿de acuerdo? Entonces voy a dejar el 22. Muy bien. Y ahora vamos a intentar hacer ese for para ver todas las posibilidades que tenemos escaneando esta red. Vale, voy a añadir antes de nada por encima un

**[0:12:22]** mensajito así chulo de escaneando la red. Eh, subnet/24 en el puerto Cor, ¿vale? Simplemente mensajes para cuando se ejecute pues tener el feedback. Y ahora vamos a hacer lo siguiente desde I in y ahora voy a utilizar una expansión de llaves en bas que nos permite definir un rango numérico hasta 254. Dejo la 255

**[0:12:43]** que se suele utilizar para otros menesteres de red, ¿vale? Y hacemos un punto y coma, hacemos un do y cerramos aquí abajo. ¿Vale? ¿Qué vamos a hacer ahora? Eh, sencillo. Vamos a utilizar esta misma expresión. Me la voy a copiar, pero lo vamos a hacer dentro de un bas -

**[0:13:01]** C. Esto crea un subproceso, una subsell de bas, una pequeña cell de bas que va a ejecutar con el - C un comando que es este de aquí. Eco. Envía un salto de línea hacia la derecha. Tampoco hace falta que enviemos nuestro DNI o nuestro salto, nuestros No, tampoco hace falta que enviemos

**[0:13:19]** nuestro DNI o nuestros datos fiscales, ¿vale? simplemente para comprobar que existe. Y en IP vamos a utilizar nuestra variable subnet punto y la franja que estamos investigando que es el dólar i. Esto me crea pues toda la red desde la habíamos visto aquí 192 168 56.1.2.3.4 etcétera. ¿Vale? y de puerto dó cort en

**[0:13:53]** el 22. ¿De acuerdo? Vamos a eliminar la salida de errores, file descriptor 2 a deb nul, es decir, si hay algún error o algún mensaje de error, no queremos verlos siquiera. Y con esto estaría, ¿vale? Por lo menos para una primera prueba. ¿Qué hacemos aquí? Pues vamos a comprobar si

**[0:14:13]** el estado de salida anterior dólar interrogación de este comando, si es cero es que hemos tenido un hit, hemos dado con algo que está ahí abierto, ¿vale? En la IP y en el puerto identificado. Si esto es cero, entonces simplemente vamos a mostrar un mensaje. Eh, perdón, olvidemos las sintaxis de

**[0:14:34]** bas den. Voy a poner un else ahora de primeras para verlo y fi para terminar. den y utilizamos eco y le digo, bueno, lo copio directamente para no perder más tiempo. Host activo en esa en esa IP, ¿de acuerdo? Y si no, pues host inactivo. Podríamos poner nada

**[0:15:05]** en este otro puerto IP. De acuerdo. Este y vamos a ponerlo ahí mejor. D y voy a aprovechar y voy a añadir el último mensaje que es finalización del escáner. Aquí. Vale, voy a guardar. Vamos a hacer una ejecución aquí abajo. Vale. Bueno, lo primero que vemos es que es

**[0:15:36]** muy lento, ¿vale? Va por el uno, va por el dos, se tira ahí dos o tres segundos y bueno, lo voy a dejar ahí corriendo porque creo que llegue a la punto 10 que es la nuestra y ahí sí tiene que cambiar el mensaje de salida por host activo,

**[0:15:49]** ¿vale? Para que veamos que efectivamente esto está funcionando. Estamos estableciendo un socket, ¿vale? Ahí en un momento va a salir. Y otra cosa que puedo ir haciendo es añadir aquí un time out. Time out con el comando time out y le digo un segundo que con eso nos vale,

**[0:16:02]** ¿vale? Para que no tarde tanto. Aquí hemos visto que el host está activo, ¿vale? O sea, que está funcionando perfecto y en los demás no hay nada. De momento, con esto ya tendríamos una forma de escanear. ¿De acuerdo? ¿Qué más hacemos? Vamos a crear lo siguiente. Vamos a crear procesos hijos para que no

**[0:16:20]** sea tan pesado. ¿Cómo hacemos esto? Hacemos una agrupación de comandos con el paréntesis. Esto lo que me está diciendo es, "Créame una subsell. Todo lo que hay aquí es como un comando para él que se va a ejecutar en un proceso hijo, ¿vale? Y además quiero que lo hagas en background con ese personan

**[0:16:39]** ahí. Eso quiere decir que no me va a molestar. Es decir, lo voy a mandar al background. Ya sabéis que cuando ejecuto algo y lo mando al background, se disocia de esta cell hasta cierto punto y queda ahí trabajando a su bola. ¿Vale? Si yo ahora mismo ejecuto esto tal como

**[0:16:56]** está, tenemos un problema porque va a llegar aquí el script principal, va a lanzar 254 procesos y va a continuar, no va a esperar a que acaben. Para indicarle que acabe, utilizo la instrucción, que me dice, no va a seguir a partir de esta instrucción el script hasta que no

**[0:17:13]** acaben todos mis hijos. ¿Vale? Entonces, hasta aquí tenemos el script hecho. Vale, creo que no me hace falta nada más. Ahí vamos a volver a ejecutarlo. Bueno, perdón, voy a eliminar esto que ya no nos hace falta. Esto era simplemente para demostrar que estaba haciendo algo hasta ahí.

**[0:17:39]** Vamos a dejarlo así y voy a volver a ejecutarlo. ¿Vale? Bueno, pues ahí vemos ya resultados. Hemos visto que nos ha devuelto el 10, ya lo sabíamos, y otro que está en la 96, que está activo y ha terminado. Y ahora vamos a afinar un poco más. Como

**[0:17:54]** está activo, vamos a indicarle que nos haga otro for. Y ahora vamos a mapear más puertos. Más puertos, no solo el 22. Y para eso voy a crear una ray ports igual a los siguientes puertos que me parecen interesantes como atacante, ¿no? Pues ya sabéis los clásicos que son estos, pues el 21, 22, 23, 25,

**[0:18:17]** 53 DNS, 80443 para servidores web, 3306 que creo que es MySQL, 8080 que también se utiliza para pruebas en servidores web y demás. ¿Vale? Entonces ahora vamos a iterar eso. Voy a ponerlo así que se ve un poco mejor. for e port in y ahora tenemos que hacer un acceso a una Ren

**[0:18:38]** bas, ¿vale? Que es un poco eh un poco rarito de hacer, pero se puede. El nombre de la variable ports, abro y cierro corchetes y un para iterar por cada uno de los valores que tenemos en ports. Es decir, vamos a iterar 21, 22, 23 hasta el final,

**[0:18:57]** ¿de acuerdo? Y ahora esto punto y coma do dan. A ver, está quedando un poquito raro el script ahí dentro de save. Eso es. Vale, aquí lo tendríamos. ¿Y qué hacemos aquí? Pues básicamente lo mismo, pero claro, hemos limitado, en vez de escanear todos los puertos en todas las IPs, hemos

**[0:19:19]** limitado a que solo aquellos que están dando un positivo al principio, luego ya escaneamos más en profundidad. Vale, time out bas C. Hacemos un eco de nuevo y aquí la subred está bien, pero el puerto ya no es port, es la variable port, esta de aquí, la del bucle. ¿Vale?

**[0:19:41]** Entonces estamos accediendo ya a ese recurso en concreto, la 10 o la 96 y al puerto concreto de los que creemos interesantes, ¿vale? 21 hasta el 8080, ¿de acuerdo? Y lo mismo para ahorrarme lif como hicimos antes, voy a utilizar el Amper San, que es muy útil. Voy a dar

**[0:19:59]** un salto de línea aquí para que no se nos vaya demasiado a la derecha y es una continuación de línea. Y ahora ya directamente hago un eco y le digo así de forma eh chula para que quede luego la salida decente. Puerto abierto y el puerto. Vale, y hasta ahí estaría, ¿vale? Y un último

**[0:20:22]** detalle. Voy a añadir un print F, que es interesante aquí al principio del for, porque me permite un poco de formateo y así nos da feedback de cómo está procesando puertos, nos da la sensación de que hay progreso, ¿de acuerdo? Y esto es muy sencillo. Se abre así, se utiliza

**[0:20:38]** tanto por cento S para el string y un salto de línea, no, un retorno de carro barra R. Vale, esto me escribe en la misma línea. Y ahora eh el mensaje, el mensaje como tal que va a ser e sencillo, así guardo y volvemos a escanear. A ver, hay un error en print. Print f.

**[0:21:09]** Ahí hemos dicho print fera del do. Esto va a dar otro problema. Ahí. Muy bien. Nos venimos abajo, hacemos un escaneo. Bueno, y ahí tenemos un resultado interesante. Estamos escaneando. Hemos visto esa especie de ruleta. Bueno, realmente es texto que se escribe de todos los host que va

**[0:21:35]** intentando escanear. Y eh vemos que el puerto abierto 22 en la nuestra, que no nos interesa, en la 96 está abierto el puerto 80. Vale, aquí ya tenemos un resultado que tenemos que investigar y es por donde va un poco el ejercicio. Un último detalle antes de terminar esta

**[0:21:50]** parte, podemos indicarle aquí abajo antes del weight un slip, un perdón, dentro del bucle tiene que ser don. Podemos intentar ser menos ruidos o menos predecibles. Hay algo, escuchando las conexiones que se hacen desde esta máquina y resultan un patrón, como es el caso, de pocos segundos, pues

**[0:22:10]** es sospechoso. Podemos intentar darle un aspecto más eh aleatorio, más entrópico, más caótico, digamos. Es decir, como si fueran peticiones que se hacen aleatoriamente por algún proceso que hay en esta máquina. Eh, se puede hacer así y para eso utilizamos una expansión aritmética. Utilizamos la variable random especial que me devuelve un

**[0:22:33]** número grande aleatorio. Y claro, a eso si le hago un tanto por cento y el número que quiera, por ejemplo, vamos a ponerle cinco, lo que me está devolviendo es un número realmente del cer al 4 porque cualquier resto de dividir un número grande, sea el que sea, entre cinco, pues siempre va a ser

**[0:22:50]** un número del 0 a ese número -1, ¿no? En este caso serán 0 a 4 segundos. Si le sumo uno, pues tendremos un número aleatorio entre el uno y el cinco. Y le digo que duerma. He puesto así. Podríamos poner 500. Claro, aquí el coste está en esperar segundos. El

**[0:23:09]** ataque de escaneo sería mucho más lento. Entonces, lo voy a dejar en cinco para ver el caso. Vamos a ejecutarlo de nuevo y vamos a ver que efectivamente es mucho más lento, solo que ahora va a intentar hacerlo cada 5 segundos. Ahí veis que hab que ha cambiado del uno al dos.

**[0:23:25]** cambia del dos al tres al cuatro y lo va haciendo en rangos temporales no exactamente iguales. ¿Vale? Bueno, un comportamiento a tener en cuenta en caso de que podamos estar siendo vigilados, dicho de alguna manera. ¿Vale? Bueno, pues esto lo termino. Hasta aquí una primera parte y ahora

**[0:23:47]** vamos con la segunda. Voy a salir de aquí. Bien. Y ahora que conocemos la IP y el puerto, podemos hacer un URL, CUR, como queráis llamarlo, un Wet. Si estas herramientas no están instaladas, que gracias a Dios no es el caso, podemos seguir intentando hacerlo en bas nativo,

**[0:24:03]** pero hay que bajar a un nivel muy profundo y no es trivial hacer una conexión TCP a http o https entre dos máquinas con bas. sería material casi para otra clase. Entonces, bueno, vamos a utilizarlo tal como está para limitar un poco también el objetivo del de la

**[0:24:25]** máquina que es eh más sencillo. Entonces, simplemente hacemos un cursl y a nuestra máquina final no hace falta especificarle el puerto y utilizamos - para que nos devuelva la cabecera. ¿Vale? Y estamos viendo una respuesta. Ok, nos está diciendo la cabecera de respuesta server, qué tipo de servidor

**[0:24:44]** es y el lenguaje que utiliza. Esto ya está mal por parte de del administrador del servidor porque está dando pistas de lo que es, podría ser vulnerable a algo más. Y estamos viendo que nos devuelve Python Web Server, ¿vale? Y nos dice, hay muchas URLs deshabilitadas en este

**[0:25:02]** servidor. Vale, bueno, esto es una pequeña pista. Este formato disalow dos puntos. Si hemos visto servidores, nos recuerda bastante a un fichero llamado robots.txt, donde el administrador del servidor especifica las URLs o los pads que no quiere que un un crowler o una araña tipo la de Google indexe, ¿no? Que no

**[0:25:24]** acceda. Son recursos que no tienen por qué indexarse en la en la web en este caso. Pero claro, para un atacante esto es información muy valiosa. Entonces, lo primero que voy a hacer es hacer un cool de robots.txt. Vale, y vemos que nos devuelve una salida bastante grande. Hay un montón de

**[0:25:43]** disalows dentro de este servidor, ¿vale? Eh, claro, ¿qué tenemos que hacer? Para nosotros esto es valioso porque esto indica que algunas rutas de las que hay aquí son accesibles o podemos llegar hasta ellas de alguna manera. Entonces, vamos a crearnos previamente almacenándonos esto en un fichero ya filtrado, que veremos cómo se hace desde

**[0:26:01]** la línea de comandos. Muy sencillo. Vamos a crearnos un script en bas que itere por todos estos paths, tire un curl contra ese path en esa IP y además nos devuelva el código de salida. Si ese código de salida es interesante, nos lo filtre, ¿vale? Y nos quedamos con

**[0:26:18]** aquellos que son interesantes para proseguir nuestros ataques o nuestras investigaciones, vamos a decirlo. ¿Vale? Entonces, lo primero que vamos a hacer es obtener esto de una manera clara. Lo vamos a guardar en un fichero temporal, ¿vale? Utilizamos la tubería de esa salida de antes, es decir, la salida del

**[0:26:36]** comando va a ser la entrada del comando que venga a continuación y ese comando va a ser un grape. Nos vamos a quedar solamente con las líneas que tengan al o disalow, ¿vale? Eso se hace. Voy a distinguir entre mayúsculas y minúsculas. Lo voy a desactivar, no voy

**[0:26:52]** a distinguir, mejor dicho, y voy a activar las expresiones regulares extendidas que las necesitaremos para un detalle. Esto ahora le indicamos disalow. Ahora una tubería que gracias al - e nos lo está permitiendo. Alow y disalow. Bueno, creo que aquí no hay ningún al, son todos disalows, pero para los objetivos

**[0:27:17]** que tenemos, si hubiera alguno, pues también lo incluiríamos porque son pads que tenemos que investigar. ¿Vale? Si yo hago esto, ¿vale? Nos estamos quedando con las líneas de ese de esa consulta, pero por ejemplo esto no lo queremos. Vale, vamos a hacerlo de forma menos I. Le quitamos la cabecera menos S.

**[0:27:38]** Silenciosa. Vale, ahora sí, ahora sí me voy al principio y vemos que efectivamente nos está dando la primera línea disalow, ¿vale? Es para eliminar un poco eh partes de esa respuesta que no nos interesan. ¿De acuerdo? Voy a hacer así para obtener simplemente las cinco primeras líneas, ¿vale? Y ahora

**[0:27:59]** continuamos nuestra cadena. ¿Qué hacemos ahora? Tenemos que cortar esto hasta aquí, no nos interesa en todas las URLs o todas los paths. ¿Cómo lo hacemos? Podemos utilizar el comando catizando un delimitador. Aquí estamos limitados porque solamente nos permite un carácter, no varios, pero yo diría que es ese slash. A partir de ese slash me

**[0:28:19]** cortas cada línea y con menos feldo. Si le digo uno, me va a seleccionar la línea de la izquierda y si le digo dos, la de la derecha. La que nos interesa es la dos. Y aquí estamos obteniendo esa salida. Muy rápidamente. Esto se puede hacer con AWK, que es otro parseador muy

**[0:28:35]** interesante con su propio lenguaje y su propia sintaxis, muy extensa. Eh, interesante conocerlo también precisamente para estos casos. Con un F mayúscula puedo indicarle el el propio delimitador, ¿no? O el campo por el que vamos a separar. Esto es redundante si quiero separar por espacios porque por defecto ya lo hace,

**[0:28:55]** pero yo diría que es el slash. Así. Y ahora sí tenemos que utilizar, bueno, perdón, esto va entre comillas simples y entre comillas simples, la instrucción propia de AWK, que va entre llaves, se le indica un print. Simplemente quiero imprimir la línea que cumpla eso. Dólar y lo mismo, uno la izquierda, dos la

**[0:29:18]** derecha. Si hubiera habido varios slash o varios separadores, pues tres, cución de dónde quede nuestro separador, ¿vale? En este caso es la dos. Imprimo y ahí lo tenemos. Tal cual. Y ya por último podemos utilizar Set, ¿vale? Esto lo hacemos muy sencillo. Set es el stream editor, permite hacer sustituciones.

**[0:29:37]** Podemos deducir que con set en cada línea sustituimos todo eso por la nada y es justo lo que vamos a hacer. Set. Habilito expresiones regulares extendidas, que también las voy a necesitar. Y de nuevo aquí le indicamos s de sustitución, un slash, un patrón. Voy a poner A de momento, por lo que

**[0:29:56]** vamos a sustituir ese patrón B. Y luego al final puedo ponerle, entre otras cosas un G de forma global o nada si solamente quiero hacer una sola sustitución. G, sin embargo, me lo haría en toda línea. Si encuentro una A, la voy a sustituir por B en cada línea. Y

**[0:30:12]** cada vez que encuentre una, la voy a sustituir por B. Si quito el global, entonces solamente la primera aparición. Vale, pero claro, esto no es lo que queremos hacer. Nosotros queremos eliminar desde el principio de la línea, aquí gracias a la expresión regular extendida, circunflejo indica inicio de

**[0:30:30]** línea, cualquier cosa, punto más, cualquier string, hasta el dos puntos, espacio y barra. Pero esa barra no puedo dejarla así porque necesito el carácter barra literalizado, para eso tengo que escaparla. Y todo eso lo sustituyo por la nada para quedarnos solamente con la parte de la derecha. Hasta aquí. Eso

**[0:30:51]** debería funcionar. Ahí lo tenemos. Y es una tercera forma de hacerlo. ¿Qué hago? Me derivo esto con una eh redirección simple hacia un fichero que lo voy a llamar Wordlist/robots.txt. Vale, si algú VCL de wordlistro robots.txt vemos que tenemos 203 líneas o pads que tenemos que investigar con un script. Vale, siguiente paso, nos

**[0:31:20]** creamos el script touch. de e lo voy a llamar URL.sh, ¿vale? Y lo mismo, le damos permisos de ejecución directamente pho es. Vale. Nano URL recon y lo mismo. Vamos a empezar con nuestro Sibang. user beam en bas. Y ahora vamos a hacer lo siguiente, ¿vale? Utilizamos un bucle

**[0:31:58]** while while read con la instrucción read. Voy a poner path nombre de nuestra variable punto y coma do dan. Y aquí en este dan simplemente estoy mostrando la estructura. Voy a indicarle el fichero que queremos leer. Podría poner el pado, pero como estamos en el mismo directorio, pues lo pongo

**[0:32:18]** directamente. Wordlist barraajots pun txt. Vale, simplemente para hacer una prueba, yo hago esto, eco línea y aquí le pongo la variable paz. Lo que estamos haciendo es escribir cada línea, pues añadiendo un prefijo línea, un string, ¿vale? Simplemente para ver que funciona. ¿Vale? Me voy a abrir aquí una nueva conexión,

**[0:32:48]** ¿vale? Simplemente para hacer como antes, ejecutar abajo. Si yo ejecuto punto barraurlon, pues veis que simplemente estoy haciendo un recorrido de las líneas del fichero y ahora vamos a ver qué hacemos con ellas de de de forma adecuada, ¿no? O sea, para que sirvan a nuestro objetivo. ¿Vale? ¿Qué vamos a hacer? Pues tenemos

**[0:33:10]** que hacer lo siguiente. Esto lo puedo explicar aquí. Vamos a hacer nuestro comando curl aquí abajo y luego nos lo vamos a llevar al script, ¿vale? Simplemente como una prueba e y le vamos a indicar lo siguiente. Bueno, voy a ir poniendo el paz, ¿vale? En silencio y vamos a utilizar la

**[0:33:29]** expresión o el operando menos W, que dentro de Curl me permite obtener de esa respuesta un formateo de la misma y es decir, a lo mejor no me interesa todo, solamente una cosa y es justo lo que queremos, tanto por co, yo quiero el status code, la salida, el 200, el 300,

**[0:33:45]** lo que pueda dar ese paz. Hago así y le indico http/code. Esto no me lo invento, son eh partes del manual de cool que también hay que conocer. ¿Vale? Si hago esto, vemos lo siguiente. Me está devolviendo el 200, pero también me está devolviendo la respuesta. Yo la respuesta no la quiero,

**[0:34:03]** lo quiero limpio de la respuesta. Le utilizamos aquí un menos o y lo desviamos a dev nul para que no salga. Deb nul. Ahí está. Vale. Y ahora sí estamos obteniendo el 200. De acuerdo. Ahí lo tenemos. Muy bien. Hm. Me lo llevo arriba. Vale, ahí lo tenemos. Claro, no estamos

**[0:34:28]** haciendo al al índice, al index.html, lo estamos haciendo al paz. Realmente paz. Eso es. Y yo lo que quiero es asignar esa salida, S2, S300, a una variable que se llame code. Claro, yo esto no lo puedo dejar así porque no va a funcionar. Cuando yo ejecute esto va a

**[0:34:45]** decir, "Vas, oye, ¿qué es esto?" Yo no sé qué me estás queriendo decir. Lo que quiero es que la salida de este comando, que es un código, se asigne a la variable code de la izquierda. Yo lo que hago aquí es una de las expansiones más populares de bas que se llama este eh,

**[0:35:00]** perdón, se llama expansión o sustitución de comandos. Dólar, abro y cierro llaves. Con esto ya está. Esto se muestra muy fácil. Aquí si hago date nos da la fecha y la hora. Y si hago un eco de hoy es, no puedo utilizar date aquí porque nos lo va a

**[0:35:20]** tomar como un literal, pero si yo lo eh englobo dentro de dólar y paréntesis, pues me está permitiendo el resultado de date incluirlo como string para un eco que lo va a imprimir por salida estándar. ¿Vale? Aquí estamos haciendo lo mismo, solo que estamos recuperando un código. Y ahora muy básicamente,

**[0:35:41]** if code, pero acordaros de ponerle el dólar por delante para acceder a la variable. Si el código es igual a uno de un subconjunto, que yo creo que es interesante, cualquiera de esos, 200, 301 para redurcciones, 400 para errores, el típico 500 para mí son interesantes. Lo he hecho en corchete doble porque aquí

**[0:36:06]** le voy a indicar el igual virgulilla, que es más flexible, no es un igual estricto, sino que me dice que el código, en este caso lo van a ser, pero si fuera un string, eh, es una forma de comparar substring dentro de un string, ¿no? Entonces, si el código contiene

**[0:36:22]** cualquiera de estos separados por ORS, e me va a dar un OK, ¿no? y coma eh den y fi. Vale, y aquí simplemente le vamos a hacer un eco eco de ese paz y ese código. Vale, aquí vamos a ver que está poniéndonos los pads y los códigos que

**[0:36:51]** dan cada uno de ellos de forma iterativa. guardo, me vengo abajo, ejecuto. Bueno, y ahí estamos viendo cosas, ¿vale? Ya tenemos una salida interesante. Un detalle que no he dicho es que se puede hacer dentro del bucle un print f. Print fez eso, la sensación de e sensación.

**[0:37:19]** Vamos a ponerlo así. Eso es sensación de que está recorriendo realmente ese fichero. Tanto por cento ese, tanto por C y un salto, perdón, un retorno de carro que nos va a permitir exponer tanto el path como el code. Lo guardo, lo vuelvo a hacer simplemente para verlo

**[0:37:38]** y aquí estamos viendo ya resultados. Vale, nos ha filtrado por los que nos interesan y los que no. No era perfecta la salida porque, bueno, aquí algunas líneas son más largas que otras y no sale, pero bueno, nos da esa sensación de que estaba trabajando. Vale, entonces nada, me salgo de aquí, voy a ponerme

**[0:37:55]** esto un poco más a la vista y estamos viendo que tenemos 403 en las URLs de admin, que probablemente estén restringidas como debería ser. Y tenemos un 200 y otro 200. Vamos a ir directos a los 200 para ver qué es eso. Eh, me voy a utilizar esta misma expresión Curl y

**[0:38:16]** me voy a venir hasta aquí, que esto ya no me interesa. Lo corto y directamente hago un backup. Backup. Bueno, pues estamos haciendo un index of backup. Parece que está indexado y hay varios ficheros ahí que podemos descargar o que de algún modo podemos acceder. Le hago un menos o le quito la s o a

**[0:38:34]** vamos a probar, por ejemplo, db.sql. db.sql. /db.sql. Vale, con esto le estoy indicando a Curl que me lo descargue con ese nombre. ¿Vale? Si yo hago un nano de db.sql, pues estamos viendo que esto es una estructura creada de base de datos, mejor dicho, un script para crear una

**[0:38:55]** estructura en base de datos de varias tablas. Creación de tabla usuarios, creación de eh bueno, vemos ahí nombres de usuario y emails, otras tablas. Bueno, esto para un atacante es una h un tesoro, no digamos una un indicio, un hallazgo. Y podíamos hacer lo mismo con users users.txt, ¿no? Lo tenemos ahí. Pues ya

**[0:39:22]** que estamos lo descargamos. Bueno, realmente podríamos descargarlos todos. Punto txt. De acuerdo. Y ahí lo tendríamos. Un c de users.txt XT y vemos que hay pues nombres de usuario con sus IDs. Esto parece incluso notación de sistema operativo, ¿no? Eh, como NTC PasswD. Y bueno, pues eh hasta aquí esta parte.

**[0:39:43]** Y luego habíamos visto que teníamos eh backup y teníamos un directorio hiden. Había varios, de hecho hasta 50 o así, 042 que ha dado un 200. Si hacemos un a ese eh recurso, pues vemos que nos da una flag. Flag Living of the Land. Y además nos está dejando aquí un guiño

**[0:40:05]** que es chequea CGI BIN. CGI BIN es ese directorio que se utiliza en los servidores para incluir scripts o ejecutables de algún tipo y es un foco de problema si no está bien configurado. Vale, lo primero que hacemos es ir directamente a CGI bin así sin más y nos

**[0:40:21]** dice que es un 404 que no existe. ¿Vale? Sin embargo, eh tradicionalmente a continuación de CG y BIN hay varias rutas que se establecen por defecto y aquí vamos a hacer uso de ellas. Esto es una búsqueda en internet y te dice cuáles son, ¿vale? Las típicas. Eh, yo

**[0:40:40]** tengo cuatro localizadas que son estas que voy a poner entre llaves. Ahora explico por qué. Test, coma, admin, coma, printem, coma, status. Vale, esto, ¿qué me está diciendo? Lo que va a hacer el intérprete de comandos es antes de mandar esto tiene que h resolver las expresiones tipo

**[0:41:04]** expansión de bas, como es el caso de eh la expansión de llaves y me va a crear comandos cool que tengan al final uno de los elementos que he establecido yo dentro de las llaves. Va a ser cool, todo esto, test, Curl, todo esto admin, Curl, todo esto, printem. Esto es

**[0:41:21]** bastante útil para no tener que escribirlas a mano o hacerlo varias veces. No lo hago, los tres primeros me devuelven un 404 not found, pero el último me está devolviendo un 200 y nos está diciendo la respuesta que utilice CGBIN status un parámetro cmd y luego el identificador del comando. Los que están

**[0:41:42]** permitidos son estos de aquí. Bueno, eh, fácil, ¿no? Vamos hasta aquí, hacemos un status. cmd igual. Y ahora voy a decirle, por ejemplo, Juamai Root, ¿vale? Eh, esto quiere decir que el servidor se está ejecutando como root. Eso ya es un problema grave de seguridad, no debería ser así. Vale, si

**[0:42:05]** ejecuto ID, pues lo mismo, me da los identificadores del UID, el GID del grupo y los grupos a los que pertenece root, cosa que tampoco debería verse. Bueno, por alguna razón esto está aquí enlazado. Si yo hago un LS, pues estamos viendo el primer nivel de la estructura

**[0:42:23]** del servidor web que hay en el otro lado. Si hacemos un PS, pues estamos viendo todos los procesos que hay en ejecución en esa máquina, cosa que no debería ser. Vale, no hemos hecho nada. Esto está habilitado, eso es que lo han dejado habilitado. Sin embargo, lo interesante es que aquí se puede

**[0:42:38]** producir algún tipo de inyección de comandos si conseguimos salir de esa eh digamos de esa restricción que nos está estableciendo el servidor para solamente ejecutar comandos de esta lista. Si de alguna forma nosotros podemos hacer eh aquí algo del estilo RM - RF del directorio raiz, digamos, para

**[0:43:03]** intentar eliminar la máquina, pues debería poder hacerlo, pero no es el caso. Como escapamos de esa restricción, eso ya es material para otro otro directo. Y con esto concluyo. No quería centrarme demasiado en la parte ofensiva, en la parte de de hacking, porque no era el objetivo, sino más bien

**[0:43:23]** resaltar las oportunidades que nos da Bas cuando tenemos un entorno muy restringido y que muchas de las cosas que hacen las herramientas convencionales a las que estamos acostumbrados como NMAP para escaneo de puertos o incluso parseadores de la información, bajarse archivos y demás, pues las podemos hacer con más

**[0:43:41]** directamente si conocemos el lenguaje, ¿vale? Y hasta aquí el ejercicio. Espero que te haya resultado útil.

