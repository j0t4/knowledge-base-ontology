---
type: raw-transcript
title: "Solo Bash para hackers éticos - LOTL2 - Living off the land"
youtube_id: NjQ_ldajU6c
url: https://www.youtube.com/watch?v=NjQ_ldajU6c
slug: solo-bash-para-hackers-ticos-lotl2-living-off-the-land
published: "2026-04-12"
duration: "2:04:20"
fetched_at: 2026-08-07
immutable: true
---

## Transcript

**[0:00:00]** la pantalla. Me voy a volver a poner yo. Vale. Bueno, pues nada, a ver, bienvenidos a todos. Gracias por pasar esta tarde de domingo de abril por aquí e compartiendo un poco de ciber, un poquito de bas. Bueno, ya me conocéis, yo supongo que me conocéis. Soy Sectuón

**[0:00:17]** Juan. Eh, hago bastante contenido en redes sociales, eh, sobre todo en TikTok. Hago bastante el tontito. Si me habéis visto algún vídeo, pues hacemos algo de humor, pero siempre con una base un poco seria. En cuanto a Linux, bastante contenido en bas, en el lenguaje del terminal, el digamos la el

**[0:00:39]** sí, el terminal, la línea de comandos. Y bueno, hoy vamos a hacer un stream dedicado a este Living of the Land que ya hicimos una versión inicial, una versión uno, un stream anterior que fue por Discord en la comunidad de Discord y ahora bueno lo hemos traído a YouTube

**[0:00:55]** para intentar llegar a un poquito más de gente también al final de lo que se trata va a ser eso, que que tengamos un ejercicio, va a ser un laboratorio así un poco peculiar ahora os explico. Y nada más, que me gustaría que estuviera el chat activo para ver un poco el

**[0:01:13]** feedback vuestro. Si no puede ser, pues no puede ser. Pero se me ocurre que los que estéis en la comunidad de Discord, si queréis escribir por ahí, Jorge Panta, si quieres echar un vistazo por ahí, me vas trasladando las preguntas. Es la única forma de bypasear ahí la eh digamos este

**[0:01:29]** problema, ¿vale? Igual es culpa mía, seguramente es culpa mía que no lo he configurado bien, pero ya os digo que ayer funcionaba, pero bueno. Eh, vale. Y Jorge, no sé si quieres comentar tú algo. Se me está se me está viendo, ¿no? Vale, genial. Nada, eso para la gente

**[0:01:51]** que no me conozca. Bueno, yo soy Pantasec o así me conocen en redes y bueno, soy ingeniero de telecomunicaciones. Hace tiempo que ya conozco a Juan, nos conocimos por TikTok, eh, viendo pues cada uno nuestro contenido y bueno, aquí estamos, ¿no? Vamos a hacer este directo. Eh, algunos

**[0:02:07]** venís de mi comunidad o de la comunidad de Lion Security y la idea de este directo es que podáis aprender base scripting aplicado a ciberseguridad. En cuanto a lo del chat, eh, por cierto, Juan, te he dado indicaciones por privado porque a lo mejor el contenido está puesto para niños y es posible que

**[0:02:25]** por eso no te deje poner el chat. Entonces, ve revisándolo si quieres. Y por otro lado, eh, nada, para la gente que esté por aquí, deciros que vamos a hacer un, bueno, hemos creado ya una comunidad eh, para los amantes de Linux, de base scripting, distribuciones, etcétera. Eh, así que nada, lo pasaré

**[0:02:45]** ahora, bueno, lo iba a pasar por el chat, pero como no hay chat, pues entonces eh tendréis en la descripción todos los enlaces para uniros a la comunidad. La idea de esta comunidad es que podamos compartir recursos todos los domingos con vosotros y que podáis interactuar, compartir también pues

**[0:03:05]** presentaros, hacer una especie de son una especie, ¿no? Una comunidad de habla hispana a nivel de Linux y que sea bastante potente y con bastante recursos y que podamos ayudarnos entre todos. Entonces, nada, deciros que estáis totalmente invitados y que en cuanto se pueda pasar por el chat, pues lo

**[0:03:22]** pasaremos y y si no, pues que va a estar en la descripción tanto el laboratorio como todo lo relacionado con la comunidad que vamos a crear. Bueno, está creada, eh, solo falta que se una la gente, ¿vale? Voy a ponerme yo a mí mismo. Vale. Bueno, pues eh, ¿qué vamos a hacer hoy?

**[0:03:52]** Venga, vamos a ver. Vale, tenemos eh un laboratorio que he creado yo eh con un par de máquinas muy sencillitas, pero el objetivo, aparte de ser un contexto eh digamos ofensivo, vamos a hacer el rol de atacante. Seguramente muchos de vosotros trabajáis en ese rol en ciberseguridad o estáis

**[0:04:11]** estudiando para ello. Y si no, los que no, eh yo creo que va a ser también provechoso porque vamos a un escenario de en una máquina en la que normalmente no tenemos permisos para nada. Realmente es una máquina, yo la llamo el páramo porque realmente no hay nada, es como un

**[0:04:28]** desierto, ¿vale? Eh, no hay herramientas, solamente tenemos bas como lenguaje y tenemos la terminal como tal, el lenguaje de la terminal y comandos de Linux que además están bastante limitados. ¿Vale? pudiera ser un escenario real en una máquina, bueno, pseudo real, siempre trabajamos en laboratorios, pero que eh nos permitiría

**[0:04:48]** h digamos meternos en ese rol de atacante en el que no tiene apenas nada con lo que sobrevivir. Es decir, living off the land, para los que no lo sepáis, es precisamente vivir de lo que nos da la Tierra, vivir de lo que tengo, es decir, sobrevivir como puedo, ¿vale? Y

**[0:05:06]** para eso, en este caso, vamos a entrar en una máquina. De hecho, voy a poneros ya directamente eh la imagen del laboratorio. E no lo he dicho, pero el laboratorio se puede descargar perfectamente desde este enlace. Bueno, os lo muestro en pantalla. Eh, lo tenéis aquí en mi git, está en la descripción

**[0:05:26]** del streaming y básicamente se está totalmente automatizado utilizando Backrant. Eh, lo que voy a hacer ahora mismo es hacer un background app para que directamente me lo haga todo instalado el por su cuenta, ¿vale? lo que hace es me descarga dos máquinas virtuales, esas dos que veis ahí en la

**[0:05:43]** pantalla, para lanzarlas en Virtual Box. él solo ya configurada la red, configura los usuarios y todo lo necesario. Yo solamente tengo que acceder por SSH desde mi máquina local, que es la que veis, al interior de la máquina atacante, que cuando estemos dentro os doy un poquito más de información al

**[0:06:01]** respecto. Entonces, objetivo, estamos en un páramo donde no tenemos apenas eh comandos ni herramientas, tampoco podemos instalarlas, tampoco podríamos utilizar un BURP o algo así para bypasear. El contexto es bajo mínimos, ¿vale? Y esa es un poco la idea, seguir utilizando las herramientas básicas, vas como lenguaje nativo, elaborar una serie

**[0:06:28]** de scripts que vamos a ver ahora y y llegar a capturar tres flags, ¿vale? Lo iremos descubriendo por el camino, pero bueno, eh ese es un poco el resumen, ¿vale? En realidad, la máquina que vamos a atacar expone un web server que descubriremos sobre la marcha. Y bueno,

**[0:06:45]** dentro hay tres flags que sacaremos con las técnicas habituales ofensivas. Ya advierto que no es un laboratorio muy complicado porque mi objetivo no es eh tampoco enfocarme a ciberofensiva completamente, sino demostraros un poco las capacidades que tiene capacidades que tiene BAS como lenguaje cuando no tenemos otra herramienta que podamos

**[0:07:05]** instalar en la máquina o podamos llevarla de alguna manera. ¿De acuerdo? Y un poco esa es la esa es la idea general. ¿Vale? Ahora poco a poco iremos viendo cómo vamos avanzando en en la resolución del laboratorio. Vale, a ver si termina ya de arrancar. Esto lo que me está haciendo es crear

**[0:07:26]** dos máquinas virtuales. Lo hace automáticamente. Yo la verdad es que no lo conocía. Seguramente alguno de vosotros sí. y me las está creando aquí, me las está lanzando para que yo ahora por detrás pueda hacer un SSH a la máquina atacante. Vale, parece que ha terminado y ahora

**[0:07:42]** voy a hacer un SSH como guest a la máquina uno, a la máquina de atacante por el puerto 222, que básicamente es eh eh lo he configurado yo así el password y todo esto lo tenéis también en el propio link del laboratorio. Y aquí nos recibe de la

**[0:08:02]** siguiente manera. Una vez hacemos el acceso por SSH, pues vemos este esta bienvenida eh máquina de atacante. Se han limitado comandos y herramientas. Has ganado acceso como el usuario Guest sin ningún tipo de privilegio. Dice pista, un administrador estuvo probando la salud de la intranet antes de irse.

**[0:08:20]** Suerte. Vale, si hacemos un ls menos la aquí al directorio en el que estamos, pues vemos que hay dos ficheros. Bueno, hay un directorio solution que no podemos acceder porque es de root. Podríamos conectarnos como root, está la contraseña en la información del laboratorio y podríamos acceder al

**[0:08:37]** directorio donde están los scripts y todas las instrucciones que realmente resuelven el laboratorio. No es lo deseable ahora, lo vamos a hacer a mano, evidentemente. Y luego tenemos ese punto welcome sh, perdón, al que le vamos a hacer ahora mismo la ejecución y nos hace esta especie de bienvenida,

**[0:08:56]** ¿no? Dice Living of the Land 2, el páramo de Bas, ¿vale? Usuario actual guest. Soy guest, no, no soy ROT. Estamos en el host tal y bueno, básicamente está haciendo un witch de todas estas herramientas para indicar que no existen. Es decir, NMAP no está ni NC ni PIN, Netcad, WGET, Python ni

**[0:09:16]** PER, no hay ningún tipo de compilador, hidra para el tema de fuerza bruta, es decir, esto no lo tenemos en la máquina, ¿vale? Y lo que sí tenemos pues la purela digamos lo básico, bas, grap, sed, son todo utilidades del terminal que vienen bien y vamos a tener que utilizar

**[0:09:35]** bastante, ¿vale? Y aquí un detallito, binarios en user bein. Ya sabéis que user bin es el directorio de vuestro sistema Linux en el que están todos los binarios, todos los ejecutables, herramientas, comandos y demás. Pues en esta máquina hay 571, cuando en un sistema normal debería haber sobre 1000, más de 1000, ¿vale?

**[0:09:58]** Y bien, es una máquina que ha sido bastante limpiada, sido compactada. Eh, bueno, e también me sirve, como digo, como un poco el la excusa de traeros vas como un lenguaje ofensivo y que puede estar muy bien. Yo espero que que todos aprendamos un poquito más, ¿vale? Eh,

**[0:10:18]** bien. Eh, nos dice pista, "El administrador dejó rastros en la red interna, investiga la vecindad de la red y los scripts olvidados." Vale, ahora mismo tenemos varias formas de encontrar cuál es nuestra máquina objetivo porque no sabemos absolutamente nada. Una es ver la red que tenemos, ¿vale? Eh,

**[0:10:35]** perdón, es IPA. Vemos tres interfaces. La Lootback no nos interesa. Esta de aquí es una red eh que he tenido que crear. Esto no deja de ser una máquina virtual. Es con la que accedo desde mi máquina local al interior de la máquina virtual, con lo cual tampoco es

**[0:10:51]** interesante. Y aquí hay otra interfaz hacia una red interna en la que yo tengo la IP 192 168 56 10. Y tenemos que descubrir en esta red interna nuestra máquina objetivo, ¿vale? En principio, por las pistas que nos daban, se ha debido establecer algún tipo de conectividad entre ambas

**[0:11:12]** máquinas sin saberlo todavía. Hay una forma rápida de averiguarlo, que es utilizando IP Nig de Nigeboard en este caso. Eh, vale, bueno, aquí vemos que todavía no está. es la tabla ARP en la que cuando se realiza algún tipo de conectividad, pues la IP se cachea en la

**[0:11:31]** en la tabla ARP. La tabla ARP no es más que una correlación entre IPs y e direcciones Mac, ¿vale? Y que por eh por por eficiencia se cachea en el sistema, ¿vale? De todas formas voy a hacer un Grap - R. Grep es nuestro filtrador y - R es de forma recursiva y vamos a

**[0:11:53]** utilizar 192 168.56 que es la subred, así buscando en todo el sistema, ¿vale? Grab va a mirar en el contenido de todos los archivos del sistema. Perdonar la cámara que se me apaga a veces, ¿eh? Y le vamos a hacer un dos a de null para evitar ruido en la salida. Vale,

**[0:12:18]** esto está buscando en todos los archivos del sistema desde la raíz dónde puede haber escrita esta IP o esta subred en este caso. ¿Vale? Y ahora vamos a ver que va a salir bastante información de golpe. Además, la mayoría es información que no vamos a necesitar y no vamos a

**[0:12:33]** querer. Vale, vale. Estamos viendo algo, estamos viendo información del directorio proc que no nos interesa porque son pues configuraciones de la red del propio sistema operativo. Entonces, lo que voy a hacer es añadirle por delante un menos excludir igual. Y aquí le indicamos los directorios del sistema que no nos interesan. Sis, proc,

**[0:13:00]** dev y run. Vale, y lo volvemos a hacer. Vale, de momento por si se ha incorporado alguien, estamos en una máquina atacante que no tiene absolutamente nada, ninguna herramienta y estamos intentando identificar cuál es desde esta máquina nuestro objetivo que está en la misma subred de aquí. Vale, aquí ya vemos

**[0:13:30]** cosas, vemos este script que tiene buena pinta. Si hacemos un cut de ese script, pues vemos que ha sido un script escrito, evidentemente, por alguien, un script en bask, en la variable T. Ya tenemos la IP y el puerto. Este es nuestro objetivo, ya lo hubiéramos logrado. Esto era lo que

**[0:13:47]** queríamos saber. Y bueno, lo que hace el script es básicamente lanza una petición HTTP a esta IP y este puerto. Habrá un servidor alpoint login, ¿vale? Y luego trata la respuesta. Si devuelve un OK, pues escribe esta traza en este fichero en bar mp.v/status. Y si no, o sea, si la respuesta no

**[0:14:11]** contiene esta este estatus, este okay, pues lo incluye como un error. ¿Vale? Entonces, bueno, nuestro objetivo era obtener esto. Ya lo tendríamos. Simplemente estoy explicando la las formas que hay de encontrarlo. ¿Vale? Vale, aquí ya vemos que la tabla ARP se ha actualizado porque ese es un script

**[0:14:29]** que lanza, creo que cada 10 minutos una request de ese estilo a la máquina objetivo. ¿Vale? Otra forma de verlo sería en Procnet ARP, ¿vale? Que es lo mismo pintado un poco de diferente manera, ¿vale? Esa sería una primera manera. Una segunda manera sería hacer un find al directorio raíz

**[0:14:52]** con menos name y vamos a buscar por esa pista que nos daba, digamos el inicio de la misión, como queramos llamarlo, scripts. El asterisco es el wild card, el comodín y lo mismo para evitar ruido en la salida, para directorios en los que no podemos acceder, no tenemos permisos y

**[0:15:10]** demás, pues hacemos un dos de la salida de errores a dep nul y así no se nos emponzoña todo de ruido. ¿Vale? Aquí vemos scripts SH legítimos de utilidades dentro de TC, el directorio de configuración, Home Guest welcome, que es lo que hemos visto al inicio, este le

**[0:15:25]** creé yo. Y aquí tendríamos el check intranet, que es el que nos llamó la atención antes, ¿vale? Llegaríamos a él y, bueno, veríamos la IP y el puerto. Y ya otra técnica, otra opción, otro camino distinto sería hacer un LS y buscar, digamos, en los directorios temporales del sistema LS- LAA, para ver

**[0:15:45]** archivos también ocultos. Aquí no vemos nada extraño. En Bartmp, que a veces se obvia, hay un punto V status, que este sí llama la atención porque es el log que hemos visto que se utiliza antes desde el script. Bar TMP y bueno, vemos las trazas, ¿de acuerdo? Esta es la última que ha sido hasta hace

**[0:16:07]** poquito y la que nos ha actualizado la tabla ARP. Bueno, otra forma de verlo. Y también podríamos hacer un escaneo de puertos. Aquí voy a hacer un guiño al Living of the Land 1 en el que hicimos un escaneo de puertos a través de un script, no como lo voy a hacer ahora,

**[0:16:22]** sino eh utilizamos eh un script y las funciones nativas de TCP de bas en dep TCP indicándole una IP y un puerto, podemos establecer una comunicación directa desde la consola. Vale. Em, ¿vale? ¿Qué fue lo que mejoramos allí? Ahora lo vamos a hacer directamente con un for desde la consola, que no es el

**[0:16:43]** mecanismo más eficiente porque tarda lo suyo y si fuera una subred mucho más grande con más IPs sería casi inmanejable, pero se puede optimizar para que se utilice eh todos los hilos y todos los cores del procesador de esta máquina. ¿Vale? Yo ahora lo voy a hacer de forma secuencial porque para el

**[0:16:59]** ejemplo nos sirve. Lo que hacemos es un for y in vamos a iterar todos esos host desde el 1 al 254 punto y coma. Hacemos un do aquí. Simplemente vamos a mostrar un mensaje por cuál vamos. Vamos a poner toda la IP. 192 168.56. I. Ya sabéis que en bar en bas, perdón,

**[0:17:25]** dólar dólar y la variable pues hace referencia a a al valor de la variable, ¿vale? Entonces estamos ahí iterando desde 1 a 254 los host, ¿vale? Y ahora vamos a indicarle con bas- menos C. Esto es mandar crear una subconsola, un subproceso de base. Ford que haga el

**[0:17:46]** siguiente comando. Y aquí viene un poco la chicha. Hacemos un eco, eco y una redirección hacia la derecha. Eso me está mandando un salto de línea a lo siguiente. En nuestro directorio depin tenemos pues muchos ficheros que representan varios dispositivos del del PC, vamos, del sistema operativo, ¿no?

**[0:18:05]** Como pueden ser dispositivos de bloques, dispositivos discos duros, dispositivos ópticos y demás, pero también hay ficheros para el manejo de red de red. Entonces, si hacemos mandamos un salto de línea a deb TCP y dep TCP y le indicamos 19218.56 i, recordar que lo estamos iterando con esta i del for, va a tomar todos estos

**[0:18:31]** valores y le tenemos que indicar un puerto porque las conexiones TCP eh necesitan un IP y un puerto origen y un IP y puerto destino. Y dices, ¿qué puerto le pongo? pues alguno que creamos que va a estar abierto. Normalmente el 22 suele estar abierto. El 8080 ya lo

**[0:18:48]** hemos visto antes que estaba abierto en la máquina final, que es la 200, pero eh podríamos probar cualquiera realmente o incluso eh iterarlo, iterarlo, pero claro, eso ya se convierte en un escáner mucho más eh crudo, más eh gordo, más complicado. Nada que una herramienta no hiciera mejor que yo con un comando de

**[0:19:07]** bas, por supuesto. Vale, entonces vamos a poner el 22 para probar. Y lo mismo aquí derivamos la salida de errores a de nul y hacemos con un ampersan a continuación y esto lo explico ahora. Hacemos un eco, vamos a decirle host encontrado y vamos a indicarle todo esto

**[0:19:33]** y en el puerto 22 tal que así. Vale, y ahí estaría correcto. Hacemos un punto y coma, cerramos el for y creo que así debería funcionar. Vale, le voy a le voy a dar, vale, que hay un problema. Disculpar por ta. Esto está bien. Vas men C hasta aquí. Sí.

**[0:19:59]** NUL Ampersan Ecoost encontrado. Ah, perdona, aquí hay una comida de más. Vale, y ya que lo he visto, voy a añadir un time out por delante, ¿vale? Hay una instrucción en bas que es time out y le voy a añadir un time out bastante bajo para que lo haga más rápido. Esto

**[0:20:13]** llamaría mucho la atención, ¿vale? Porque es una petición cada 0,1 segundos. Y bueno, pues eso, si hay algo escuchando esta red llamaría la atención, ¿vale? Y ahí estamos viendo, voy a parar aquí, cómo va poco a poco escaneando el puerto 22 de todos los host de esta subred. Aquí ha escaneado

**[0:20:30]** el mío. Yo soy la 10. ¿Veis que me la ha sacado? Host encontrado y cuando lleguemos ahora a la 200, pues eh evidentemente debería saltar también el mensaje y ahí habríamos encontrado ese host. Vale, ahí estaría. Vale, como digo, lo hicimos mejor en el Living of the Land 1, si queréis echarle un

**[0:20:47]** vistazo, hay un script que además lo optimizamos un poquito más con procesos en background, esperando con un weight a que todos confluyeran y bueno, aprovechando el potencial de los hilos y los cores de esta máquina, ¿vale? En este caso no, pero como es un un escaneo muy sencillo de una subred, pues no ha

**[0:21:05]** hecho falta. Vale, y hasta aquí la parte de descubrir cuál es nuestra IP y puerto objetivo. Vale, vale. Eh, okay. Más cosas. Eh, sí, Jorge, te pongo te pongo en pantalla. A ver. Ahora no. Okay. Vale. Nada. Eh, eso, gente, o sea, para la gente que está viendo esto y no tiene contexto o quiere

**[0:21:40]** empezar desde cero porque no estáis enterando de lo que está haciendo, deciros que el laboratorio y las indicaciones están en la en la descripción, ¿vale? para que os vayáis metiendo y tengáis un poco más de contexto de lo que está haciendo. Y luego el tema del chat, Juan, si le das,

**[0:21:56]** si te metes en directo y le das a los tres puntitos, te debería dejar ahí eh métete en el directo y intenta darle a los tres puntitos a ver si ahí puedes habilitar para que todo el mundo pueda utilizar el chat desde normal. métete en el directo normal y yo creo que ahí eh por lo que

**[0:22:17]** me pone aquí eh tienes que buscar chat restringido o solo usuario aprobado, cámbialo a todos los usuarios y si no desde YouTube Studio quita solo moderadores y usuarios aprobados. Pero métete en el directo como un usuario normal, o sea, como si Y ahí le das a los tres puntitos donde

**[0:22:53]** pone eh donde está la crucecita y tres puntitos. Ahí debería, no te no te sale nada, o sea, como para de no sé, bastante raro, o sea, si Bueno, te he puesto por ahí la indicación en el meet, mira a ver si viéndolo, eh, sí. Y nada, o sea, deciros que que para la

**[0:23:24]** próxima va a estar el chat activado, o sea, esto es la primera vez que hacemos directo así en YouTube, por eso está hay errores técnicos, pero bueno, eso que la comunidad, el laboratorio, los recursos, todo va a estar aquí abajo en la descripción y que podéis, si alguno sabe

**[0:23:39]** cómo solucionarlo, escribid por la comunidad, eh, yo estoy activo por ahí, ¿vale? Y y ya está. O sea, puedes seguir. Eh, nada, yo simplemente quería arreglar lo del chat porque es una pena que la gente no pueda hablar. Vale, igualmente la indicación te la he dejado ahí por por si en el en el Meet.

**[0:24:07]** Eh, lo mismo ahí puedes salir de dudas. Muy bien. Eh, lo que ha dicho Pantasec, sí. Eh, o sea, si no os estáis enterando muy bien, el resumen es estoy en la máquina desértica, en la máquina paramo, donde no hay nada y básicamente he utilizado lo que había en el sistema

**[0:24:25]** para encontrar cuál es el host que tengo que atacar y a eso vamos ahora. Vale, atacar en el sentido de desde la consola y eh usmear en un servidor web eh web que vamos a ver ahora, ¿vale? Eh, y ahora sigo, pongo en la en la vista del del terminal y continuamos.

**[0:24:45]** Vale, pues fácil. Como tenemos CURL, ya sabéis que Curl es la utilidad para lanzar request de cualquier tipo, http, pero de cualquier tipo, tipo post, put, get. Y podemos hacer un cool http 2 pun/ 192 168 56, que es nuestra máquina objetivo, eh, al puerto 8080, ¿de acuerdo? Vale. Y ahí ya

**[0:25:11]** nos está respondiendo con un HTML. Evidentemente en la consola lo vamos a ver así de feo porque no estamos con un navegador, estamos trabajando a muy bajo nivel, ¿no? Pero vemos un HTML que parece lo que es el índex de una especie de web corporativa intranet versión 4

**[0:25:28]** AER Corp. Bueno, esto es parte del ejercicio, ¿no? Y vemos que hay varios enlaces, pues a directorio, a proyectos, seguridad, historial, bueno, hay una serie de enlaces en ella, ¿vale? ¿Qué podemos hacer aquí? Eh, podemos hacer dos cosas y lo vamos a hacer para que veáis también cómo podemos

**[0:25:47]** facilitarnos el trabajo desde la terminal y no tener que estar trabajando con URLs largas, eh, comandos de limpieza de la URL, de la respuesta y demás. ¿Vale? Aquí a mí lo que me gustaría sería limpiar esto para verlo un poco mejor, ¿no? Todo en una línea. Para eso podemos utilizar una tubería

**[0:26:05]** que lo que me hace es pasar la salida de este comando, que es esto que vemos aquí arriba, a la entrada del siguiente. Eso es una tubería en bas, ¿vale? Muy famosas, muy populares. Nos permite hacer eso de una forma dinámica en la terminal, ¿vale? Y bueno, ya las

**[0:26:22]** conoceréis seguramente porque es un recurso muy utilizado. Y aquí lo que vamos a hacer es parsear esta información para que la muestre como yo quiero. Para empezar vamos a hacer que las etiquetas HTML se pongan en columna, no que esté todo en una línea. Para eso vamos a utilizar Set, que probablemente

**[0:26:38]** lo conozcáis. es el stream editor y lo que hace es ir prácticamente carácter a carácter como si fuera un cursor, identificando el patrón que le voy a decir yo ahora y haciendo la transformación que creamos conveniente. Vale, voy a hacer un ejemplo para que lo entendamos. Set, entre comillas simples,

**[0:26:55]** le vamos a pasar ese patrón. Tiene un pequeño lenguaje, una pequeña sintaxis que hay que conocer, pero es muy sencillo. Al final, cuando haces un par de ellos, ya pues te vale para siempre, ¿vale? Y está bien que lo tengamos en nuestro arsenal ese de sustitución. Utilizamos los slashes para separar

**[0:27:11]** varios campos. El primero, voy a poner una A sin más, es el patrón que estamos buscando en todo este texto. Después le ponemos por lo que queremos sustituirlo. Yo voy a poner 4@ por ejemplo, porque se ve muy bien. Y le voy a dar al final una G. Si no le pongo nada también funciona,

**[0:27:28]** pero va línea por línea. En cuanto hace la primer el primer match, hace una sola sustitución. y pasa a la siguiente línea. Si le pongo una G al final de global, lo va a aplicar a todas las as que encuentre en la misma línea. ¿Vale? Entonces, si hago esto, vemos dos cosas.

**[0:27:43]** Una, que el comando nos ha devuelto información aquí de descarga del recurso remoto, que no la queremos. Eso se suprime con un menos s aquí. Y segundo, la respuesta, pues ha hecho lo que le hemos dicho a todas las asustituido por 4 arrobas. ¿Vale? ¿De qué nos sirve

**[0:28:03]** esto? pues nos sirve para hacer algo un poco más algo mejor que que sustituirás por arrobas, que va a ser identificar dónde están los finales y principios de tags html, así y le vamos a decir que nos incluya un salto de línea en el medio, ¿vale? Por ejemplo, contra barra n, que

**[0:28:22]** es el salto de línea, y otra vez el carácter de apertura de HTML, el símbolo menor. Si le hago esto, veis que se lee un poco mejor. Ya por lo menos tenemos las etiquetas separadas y eh bueno, lo vemos con un poquito más de perspectiva, ¿no? Toda. ¿Vale? Y este comando nos lo

**[0:28:38]** vamos a guardar ahí para luego. Y podemos hacer otra cosa, ya que estamos, ¿por qué no limpiamos todo lo que no sea contenido legible humano y quitamos las etiquetas, ¿vale? para tener una especie de digamos lo que veríamos desde un navegador si accediéramos a esta URL, ¿no? Solamente lo que veríamos nuestros

**[0:28:57]** ojos, ¿no? Metainformación o metatags de HTML. Y esto se hace de la siguiente forma. Lo explico ahora porque luego lo vamos a utilizar bastante, ¿vale? Así no los que estáis por aquí no os pilla desprevenidos. Vamos a hacer e una sustitución. Vamos a encontrar todos los tags que empiecen. Como sabéis,

**[0:29:17]** empezamos de arriba a abajo. Set. Empieza a parsear y en cuanto encuentra en este caso, el cárcel de apertura, ahora le voy a indicar con un abri cierra corchete lo siguiente. Ahora lo explico. Esto indica asterisco y carácter de cierre. Esto lo que me está diciendo es, en cuanto te encuentres con un carácter

**[0:29:37]** de apertura de HTML, un símbolo menor, seleccióname todo lo que no sea un carácter de cierre. El asterisco hace de expansión, eh, queriendo decir que esto se puede expandir hasta lo que sea realmente y el cierre es el que nos hace de tope por el lado final. Entonces, si

**[0:29:56]** yo hago esto, veis que lo único que me muestra es el contenido visible, que es el título de la web que veíamos aquí, y los enlaces separados por una una tuberia, una barra vertical. Sería incluso mejor, no lo he dicho, pero aquí estamos sustituyendo por la nada, por

**[0:30:14]** eso nos los está poniendo así, pero si le pongo un espacio, pues nos los va a separar un poquito más. Vale, hemos sustituido todos los tags por un espacio, ¿vale? Eso está, eso está bien. Y nos guardamos también este curl, ¿vale? Porque lo vamos a utilizar después, ¿vale? Y ahora para

**[0:30:32]** facilitarnos el trabajo, yo no quiero estar todo el rato teniendo que ir copy paste de esto de el de el que limpia, el que es el RW, es un poco rollo. Y desde la sel podemos hacer dos cosas. Podemos utilizar los alias que os sonarán. Yo hago un alias aquí y un alias lo que

**[0:30:49]** hace es listarme los alias que están definidos en esta terminal y me dice que LS está definido como LSU- color auto, ¿vale? Entonces, yo si hago un ls de este directorio, veis que me está realmente utilizando este alias, es decir, está sustituyendo este comando que le he indicado por l menos color

**[0:31:06]** auto, por eso me salen colores, le da la los tonos de color que le da por defecto, ¿no? Si yo lo ejecuto así con un backsash por delante, me lo anula y me ejecuta bin LS seguramente eh a pelo sin ningún tipo de alias por delante. ¿Correcto? Vale, por eso sale

**[0:31:24]** sin color. Entonces, nosotros podríamos definir un alias que fuera W RAW, voy a decir de web RAW. Y esto entre comillas simples o comillas, sí, comillas simples, voy a copiármelo de aquí arriba, ¿vale? Que era el que teníamos por aquí, ¿eh? Este de aquí, ¿vale? El RAW. Yo se lo pongo dentro,

**[0:31:51]** ¿eh? Perdón. Vale, tienen que ser comillas dobles, ¿vale? porque estamos utilizando las comillas simples dentro para que no haya problemas. Hago un alias y vemos que efectivamente me lo ha creado, con lo cual si yo hago ahora mismo un W RW RAW es como si nos hubiéramos creado un comando, ¿vale?

**[0:32:06]** Estoy utilizando ese alias, pero claro, esto tiene un problema. A mí me gustaría que no solo al hacer un VRA, pues me mostrara el índex de la web, ¿no? Que es este que estamos viendo. Me gustaría ponerle W RAW y, por ejemplo, poner directorio a continuación, como si fuera

**[0:32:22]** un parámetro. Si yo hago esto, evidentemente no no está entendiéndolo porque sería como pasarle un parámetro y esa es una limitación de los alias en bas. No se les puede pasar un parámetro. Para eso necesitamos una función y es la segunda forma de hacerlo y en este caso es la

**[0:32:39]** mejor y la defino muy rápidamente. Function la voy a llamar, bueno, me voy a cargar primero, voy a hacer un alias de W RAW para eliminarlo de la lista, que no haya conflicto. Y ahora voy a hacer la sentencial o la palabra clave function. Eh, la voy a llamar W RAW.

**[0:32:54]** También abro y cierro paréntesis, aunque no serían necesarios porque ya estamos utilizando la palabra reservado por delante. Esto ya haría que el intérprete se enterara de lo que estamos haciendo. Y aquí le vamos, ups, no, que que no sé que he copiado, perdonar. Vale, vuelvo a hacerlo. Vale, y aquí

**[0:33:13]** tenemos que copiar nuestro curl. Vale, voy a por él. El rower era este, ¿vale? Y hay un detalle, tenemos que pasarle un parámetro que vendría aquí, sería tal que así, ¿no? Dólar uno. En bas, dólar 1 eh indica parámetros tanto en un script como en funciones. Funcionan igual. Dólar 1,

**[0:33:42]** dólar 2, dólar 3 son los parámetros que se le pasan a ese scrip o esa función. ¿De acuerdo? Voy a darle un intro y aquí hay algo que no está bien. Punto y coma aquí. Ese set es correcto. Vale, ahí está. E si yo hago un mi script lo ejecuto de forma habitual como

**[0:34:04]** así, script.sh y le paso A B C D. Esos son parámetros separados por un espacio, ¿vale? Entonces dentro del script puedo hacer referencia al parámetro de entrada como dólar 1, dólar 2, dólar 3, dó 4. Lo mismo con las funciones. De forma que si hago un w RWAW y le paso nada, pues en

**[0:34:23]** principio me está accediendo al index. Vale, hasta aquí no hay ninguna duda. Si yo accedo a, creo que era proyectos, pues me está accediendo a proyectos, ¿vale? Incluso había una parte que era historial así y vemos que tiene más eh enlaces hacia dentro. Podría hacer incluso historial 2024 y me está accediendo de

**[0:34:47]** esta manera, ¿vale? Es decir, nos hemos ahorrado tener que andar copiando todo el CURL con toda la URL y demás para acceder a donde queremos y no nos va a hacer falta porque vamos a hacer varias cosillas ahora con ellas. ¿Vale? Ahora, un apunte. Eh, ¿sabéis lo que es el

**[0:35:04]** entorno de la cel, no? Si no, os lo explico superrápido. Eh, el entorno de la cel es como si fuera un mapa en nuestra cel de pares claves valor. Si yo defino una variable que sea a 1 2 3, pues es como una variable local. Puedo hacer una referencia a ella porque está

**[0:35:18]** almacenada en esta sell, digamos. Vale, ahí la tenemos. Lo mismo pasaría con e, digamos las funciones, ¿vale? Yo esa función las he declarado. Si hacemos un declare - F, vamos a ver todas las funciones que hay en esta cel, que ya nos ha cargado la propia cell al arrancar. Son cosas

**[0:35:39]** suyas. Y aquí al final vemos la última que hemos añadido, que es esta, ¿vale? W RAW, que es customizada, no es arbitraria, la hemos creado nosotros y aquí está. Pero hay un problema y es que si nosotros creamos un subproceso, como puede ser un script que vamos a utilizar luego, esto es un

**[0:35:59]** subproceso de esta cell, no hereda el entorno completo. Digamos, esa variable A que la definimos a pelo, esa función que la hemos definido a pelo, no se pasaría al script o al proceso del script siguiente. Normalmente los entornos de la sel se copian entre procesos desde la sel que los invoca

**[0:36:17]** hacia dentro, ¿no? hacia abajo. Entonces, eso no se copiaría porque no hemos marcado las variables ni las funciones para exportación. ¿Vale? Antes de que se me olvide y antes de marcarlas para exportación, vamos a definir W RW ra y W clean, que era la otra que habíamos visto, ¿no? Para obtener

**[0:36:37]** solamente lo visible de la URL. Eh, voy a ir arriba que la teníamos por aquí. Ah, bueno, ahora ya se me ha ido esto bastante. A ver dónde la tengo. No sé yo si voy a llegar, eh. Se me acaba antes el scroll. Bueno, si no me la copio de aquí y no

**[0:36:53]** hay problema. Vale, bueno, no pasa nada. Vamos a hacer un control R. Y habíamos dicho que es Bueno, pues por cool, sin más. A ver, eh, esa de ahí, esta creo que es la que quita los tags. A ver, eh, sí, esta es. Vale, con el espacio. Perfecto. Pues nada, hacemos lo

**[0:37:16]** mismo. Definimos la función W clean. Lo ponemos aquí dentro y coma. Y lo mismo, hay que poner el parámetro porque si no, pues va a ir siempre contra el index. Vale, dólar un la definimos. Según declare - F, vemos que están las dos definidas aquí, ¿vale? Y de hecho las podría utilizar de la misma

**[0:37:36]** manera que vimos antes, pero no están marcadas para exportación. ¿Cómo se marcan? Superfácil. Hacemos un export menos f, eso sí, y le decimos el nombre de la función. Pues la primera es w clean, export, perdón, export w clean y w row. Vale, si ahora hago un declare men f,

**[0:37:57]** pues vemos que ha aparecido esta pequeña flag xd de exportación. De modo que ahora cuando yo ejecute mi script, que vamos a hacer un par de ellos después, me va a heredar estas funciones dentro del script y las voy a utilizar sin problema. Es como añadir una librería.

**[0:38:12]** Realmente hereda el entorno, mi scriper hereda todo este entorno con lo que está marcado para exportación y lo puedo usar dentro, con lo cual ya lo tendríamos, ¿vale? Y aparte en la propia cell pues la podemos usar como hemos visto hasta ahora, ¿vale? De esa manera. Otro detalle, si ahora mismo cierro la

**[0:38:28]** consola o salgo de las sesiones sh, esto lo pierdo todo porque lo he creado, digamos, de forma interactiva. La forma de almacenarlo de forma persistente la próxima vez que entre por SSH es acceder a nuestro fichero punto basc y ahí exactamente las mismas funciones que le he dicho W clean, W tal lo que es la el

**[0:38:53]** cuerpo de la función con la declaración va ahí dentro y entonces cada vez que yo cargue de forma interactiva mi cel entrando por SSH o entrando directamente por por mi consola, vamos, siempre que accedamos de forma interactiva va a leer este fichero, se carga una serie de cosas que ya tenéis definido el BAS RC,

**[0:39:11]** incluyendo mis funciones personales, también incluyendo mis alias y cualquier otra cosa que yo añada este fichero, ¿vale? Por eso suele ser un fichero importante en el que añadir cosas al principio, al inicio, cuando conectamos, ¿vale? Hasta aquí me gustaría preguntaros si hay alguna duda, pero me parece que no puedo así,

**[0:39:37]** no sé. presentan digo por el por el Sí, no, bueno, se está viendo, ¿vale? No sea más que me presente aquí, me refiero que me presentes para ayudarte con el YouTube Studio, que ya sé dónde es, creo, porque he iniciado directo y creo que le tienes que dar a editar y ahí te

**[0:39:58]** va a salir, mira, si quieres te presento yo pantalla y lo vemos en un segundo para que la gente pueda ir comentando. ¿Qué tal? Sí, mira, te estoy presentando pantalla por Google Meet. ¿Lo ves? No. Vale, le te sale esta opción de editar. Mira, pues aquí en editar

**[0:40:27]** personalización te sale chat en directo, modo de participación cualquiera, suscriptores, comentario en directo, usuario aprobado. Yo creo que la que tienes seleccionada es esta. Editar personalización y la que quita esta y pon cualquiera que pueda participar cualquiera. Si no, preséntame tú a mí y te digo rápido. No, si digo, preséntame. Prefiero que

**[0:41:03]** que me presentes tuant tu pantalla del YouTube Studio para Vale. Eh, eso es lo que te sale en YouTube Studio, ¿no? Y puedes presentarle esa pantalla a la gente. Lo mismo entre todos. Lo lo sacamos, o sea, preséntalo en el y déjamelo a mí mientras también para verlo. Eh, mira,

**[0:41:41]** dale dale a settings ahí a la izquierda. Sí, dale ahí. Dale. Overlay. No, baja [carraspeo] ahí. No, no te sale. Mm. Es que es bastante raro porque no te sale nada, ¿no? Pues no sé, eh, somos totalmente novatos, ¿vale, chavales? No sé qué que está, eh, pero eso si a ver si entre todo, ¿no? Hí,

**[0:42:24]** no, la gente que me ha dicho no sabe, ¿eh? Y no veo nada. Es que si ven mi si eso si tenéis cualquier duda podéis hablar por la comunidad que que hemos creado, hablarme a mí personalmente por cualquier red social o por el Discord o por WhatsApp y nada, o sea, es bastante,

**[0:42:45]** ya te digo, bastante raro que no te salga ninguna opción porque has visto lo que me salía a mí ahí, ¿no? Vale, pues nada. Vale, sí, sigue, sigue con el directo y sigo. Vale. Okay. Pues nada, vale, ya nos hemos eh nos hemos agilizado un poco el trabajo creándonos esos dos mini

**[0:43:10]** comandos, ¿vale? Y ahora sí, vamos a echar un vistazo a lo que es el el pues el servidor este tan sencillito, ¿vale? W RW. Este es el index. Vamos a echar un vistazo a directorio. En el directorio tenemos eh pues cuentas de usuario que parecen pues son cuentas

**[0:43:30]** de empleados de Acero Corp, ¿vale? Tenemos usuarios, tenemos un admin, un DevOps y varios usuarios. ¿Qué más? Vamos a ver seguridad. A ver qué hay ahí. Seguridad. Bueno, pues tenemos una página que no aporta mucho. Tenemos historial, que la vimos antes, creo, pero creo que tampoco aportaba demasiado. Era como un histórico por

**[0:43:59]** años, 2024. Aquí vemos información. Bueno, es un servidor bastante tontorrón, pero bueno, podemos navegar así de esta manera. Y ahora vamos a ver los dos principales que son el login y el alta. Vale, si hacemos un W Row a login, pues vamos a ver que es un formulario HTML, método post va a

**[0:44:19]** standpoint a out y pide un usuario y una contraseña, ¿vale? Entonces si proporcionas usuario y contraseña válidos, te dejará logarte y si no o no. Vale, fácil, ¿eh? Y eso se puede hacer con CUR, con un post tipo Curl X post, que ahora haremos alguno, ¿vale? Si hacemos un

**[0:44:40]** un VRAW, ya casi es un comando en sí, a W a perdón, a registro, lo mismo es un formulario post, va a recheck y nos pide un email con el parámetro mail y contraseña uno y contraseña dos, el típico formulario de registro muy muy bajo mínimos en el que te pide tu correo

**[0:45:01]** y una contraseña que debe machear para darte de alta, ¿no? Esto podemos intentarlo. Ahora vamos a hacer un cur y le vamos a decir menos s para que no nos dé guerra con la salida. Eh, más silencioso, ¿no? Y - D para pasarle datos en el request. Y aquí le vamos a

**[0:45:21]** indicar pues los parámetros que nos han dicho. Email. De momento me lo voy a inventar así. Ampersan e P1 1 2 3 por ejemplo. Y otra vez Ampersan P2 = 1 2 3. Vale y esto a toda la URL que teníamos. Este comando no lo tenemos, pero tampoco es tan grave. 192 168

**[0:45:48]** 56.28080 y vamos contra era Regek. Regcheck. Vale, se me ha olvidado algo. Email campos obligo es un @comp y pale, que se me está olvidando. P1 P2 es mail, no email. Vale, había puesto email de nombre del parámetro. Es mail el que quiere, ¿vale? Y para este usuario inventado me dice

**[0:46:24]** intento fallido. Usuario no en el directorio activo. Vale, teníamos usuarios en directorio todos estos. Vamos a probar a alguno de ellos. Por ejemplo, este primero. Vale, vamos a poner el mail aquí. La contraseña nos da igual. Roberto García le damos. Dice que intento fallido. Usuario, no en el directorio activo.

**[0:46:51]** Vale, vamos a probar. con el siguiente que es Elena, pero aquí ya aprovecho y hago lo siguiente, que esto igual no lo conocéis y es interesante. Si quiero repetir el comando anterior en la terminal sustituyendo un string concreto por otro, lo puedo hacer con el circunflejo. Circunflejo. Le pongo el

**[0:47:07]** string que quiero sustituir. Otra vez circunflejo. Me copio el nuevo email, que es el siguiente en la lista y y vuelvo a cerrar con un circunflejo. Y veis que me ha hecho la misma petición de antes, sustituyéndome justo esa cadena por este otro. Y en este caso, además, dice que

**[0:47:25]** Elena está dada de alta. ¿Vale? ¿Qué es nos dice esto? Nos dice que el servidor o podemos averiguar qué usuarios están dados de alta con una contraseña, ¿no? Eh, y podemos iterarlo, podemos iterarlo y más cuenta o 100 usuarios. Esto lo podemos hacer a mano fácilmente porque son unos pocos, pero si fuera un

**[0:47:45]** directorio más grande, pues podríamos eternizarnos haciéndolo a mano. Para eso nos lo automatizamos y ahí es donde quiero que entremos a hacer un pequeño script. Eh, lo primero de todo, ¿vale? Lo voy a llamar regusers.shsh y le voy a dar ya directamente los permisos de ejecución o+x red users.sh,

**[0:48:07]** ¿vale? Todo de una. Lo primero, un script de bas. Ya sabéis, el SBang, almohadilla admiración y aquí podíamos poner Binbas, pero yo voy a utilizar user bin Mbas. ¿Por qué? ¿Qué diferencia entre uno y otro? Pues portabilidad, básicamente, porque este va directamente al binario de bas, que es decirle eh este

**[0:48:35]** ejecutable con qué queremos que se interprete, en este caso con bas. Pero este de aquí lo que hace es invocar primero a la utilidad M, que suele estar en esta ruta siempre y es una utilidad que está en todas las máquinas Linux y me va a buscar el binario correcto para

**[0:48:50]** este identificador que es bas. Vale, imaginaros que BIN BAS en esta máquina no estuviera aquí, estuviera en BIN o en user BIN BAS o en BIN Home, yo que sé, en cualquier otra ruta, pues no la encontraría y podría darnos un problema a la hora de interpretarlo, pero esta de

**[0:49:03]** aquí ya se va a asegurar de encontrarlo y utilizar el BAS correcto, ¿vale? es solo por un tema de portabilidad, ¿no? No tiene mayor eh mayor eh complejidad. Vale. Vale. Y ahora hay una cosa que no he comentado, voy a salir un momentín, ¿vale? Que es vamos a facilitarnos el

**[0:49:25]** trabajo en el script haciéndolo aquí en la consola primero y nos lo llevamos al script, ¿vale? porque es mucho más interactivo. Si yo hago un W RAW de directorio, tenemos esa lista, pero eh me gustaría quitarle todos los tags de HTML y dejarlo solo como una lista para

**[0:49:40]** poder procesarla dentro del script. Bien, ¿vale? Esto es muy sencillo. Utilizamos nuestro stream editor como hicimos antes. Lo primero nos vamos a quitar de encima los tags de HTML. Lo hacíamos así, ¿vale? Así. asterisco hasta ahí y lo sustituimos por la nada y de forma global. Vale, ahí ya tiene

**[0:50:01]** mejor forma de lista, pero nos queremos quitar esto, esto y esto de aquí abajo también. Y eso es muy fácil porque ahora utilizamos grap y como teníamos un aro que es el discriminante para emails, pues podemos quedarnos solo con las eh líneas que tengan un araba. Y ahí

**[0:50:19]** tenemos nuestro listado final. Vale, voy a copiar esto porque lo voy a utilizar dentro del script. Vale, vuelvo a mi script y ahora lo primero que vamos a hacer aquí es crearnos una variable que se llame corp users. Epa, corp users que sea precisamente esa lista, pero claro, si

**[0:50:39]** lo hago así, esto no tiene buena pinta, va a dar un error en bas. Vale, yo lo que quiero es tratar meter todo esto dentro de la lista de dentro de la lista de, vamos de nuestra variable corp users. Entonces, lo que tengo que hacer aquí es utilizar una

**[0:50:55]** expansión de la sela. No se puede hacer así de forma tan directa. Abrimos eh y cerramos paréntesis liderado o precedido de un eh símbolo de dólar y esto se va a ejecutar aquí dentro y el resultado, que es nuestro listado, se lo va a asignar a la variable corp users, que es

**[0:51:12]** exactamente lo que queremos. ¿Vale? Y ahora directamente vamos a hacer una iteración por email, la variable me la he inventado in corp users. punto y coma, tu y dan. Dejo la estructura hecha. ¿Qué vamos a hacer ahora? Pues vamos a iterar todos los emails y vamos a hacer un request a ese

**[0:51:34]** reg check para ver cuáles están logados y cuáles no. Repito, eran pocos, pero si fueran 50 o 100, estaríamos aquí bastante tiempo hasta que recabáramos todos. Entonces, lo automatizamos. Y es que es muy sencillo porque directamente hacemos un rest de resultado y lo mismo. Vamos a utilizar la sustitución de

**[0:51:54]** comandos y me voy a ir hasta nuestro cool post que teníamos aquí, ¿vale? y me lo copio. Vale, evidentemente este mail no es el que queremos, las contraseñas nos dan igual, pero aquí podemos hacer un dólar email y esto ya vas nos lo va a sustituir por cada uno

**[0:52:15]** de los usuarios de nuestra lista y va a hacer pues tantas peticiones como haga falta, ¿no? Y vamos hasta recck. Eso es. ¿De acuerdo? Y aquí ya pues mira, podríamos hacer directamente un eco de dólar email y así a lo sucio y eco de dólar res para averiguar si lo estamos haciendo ya bien

**[0:52:37]** o no. Vamos a hacer una ejecución y ahí estamos viendo ya que algunos están de alta y otros no, pero me vais a permitir hacer un pequeño ajuste y así introduzco un detalle más en bas para los que os guste tunear los scripts. A mí a veces me gusta, a veces no, depende

**[0:52:54]** cómo me pille. Estoy poniendo colores verde, rojo y reset. Esto es notación ans que describe un color, ¿vale? es contrarra E, abres un corchete y le pones el color concreto, ¿vale? Es una forma de indicarlo y es la forma que tenemos en base de hacerlo. Entonces, lo que tenemos que indicarle cuando hagamos

**[0:53:14]** un eco es el color y luego al final hay que añadirle el reset. Si no le ponemos el reset al final de la línea que queremos colorear, al final lo que va a pasar es que eh no para de escribir con el mismo color todo el rato, es decir,

**[0:53:27]** no va a resetearse. Es la forma que tiene Bas de hacerlo y así lo hacemos. ¿Vale? Y ahora vamos a hacer un discriminante para pintar de rojo y de verde. Hacemos un if. Hablo doble corchete para una condición. Y aquí simplemente le puedo decir que si los usuarios o perdón, mejor dicho, la

**[0:53:47]** variable res, que es el resultado de nuestro CURL, contiene se parece, eso lo hacemos con igual virgulilla. Esto es como un si este string contiene este substring y como vimos aquí pues alta es un discriminante, ¿vale? para aquellos que nos devuelva el servidor ya está de alta, pues podemos indicarle aquí que

**[0:54:11]** nos que nos busque alta dentro de ese string, pues va a ser color verde, ¿verdad? Porque está dado de alta. Voy a hacer un else también y finalmente un I Fi para cerrar el if. Y aquí podemos hacer lo siguiente. Hacemos un eco - e. Necesito ponerle - e

**[0:54:35]** para que me interprete los back slash como tiene que interpretarlos. Si no le pongo - e me va a literalizar este valor, esta variable. Ahora en el mensaje le indico verde, dólar verde. Aquí le voy a poner un más para decir que es positivo. Más y el usuario

**[0:54:57]** dado de alta. Vale, y no se nos olvide llamar al reset, por lo que os comentaba antes de que si no el color verde nos sigue pintando el resto de mensajes que vayamos a dar en verde, ¿correcto? Y vamos a decirle también que nos muestre qué usuario está dado de

**[0:55:12]** alta, ¿vale? Mucho mejor. Email, la variable del bucle, ¿vale? Y luego dentro de el hacemos un eco men e con lo mismo, solo que ahora pues vamos a cambiar verde por rojo y vamos a cambiar también el mensaje acorde. Aquí un menos, aquí un rojo y usuario, vamos a decir sin registrar,

**[0:55:37]** ¿vale? Y así debería funcionar. Si no he cometido algún error, vamos a probarlo directamente. Ref users. Y bueno, ahí lo vemos un poquito mejor, ¿no? Estamos viendo que hay tres usuarios registrados o dados de alta, es decir, tres usuarios que potencialmente tienen un password, eran tres flags, tres passwords, no diré más

**[0:55:58]** por para no spoilear demasiado, aunque ya lo he dicho, y el resto no están dados de alta y tampoco podemos hacer que se den de alta ni nada, no son interesantes para este ejercicio tan sencillo, ¿vale? Entonces, ya hemos cumplido con por lo menos detectar qué usuarios sí pueden ser atacables o

**[0:56:14]** podemos intentar encontrar la contraseña. Vale, hasta aquí hago una pequeña pausa para no saturaros mucho. Me encantaría leeros, pero no sé si eh Panta hay alguna pregunta por algún lado, si no continúo. Eh, Pantas se ha ido a tomar café. Hm. Bueno, vale. No, no, no sé dónde

**[0:56:44]** está. Bueno, no pasa nada. Creo que estáis ahí. Yo sigo, sigo con mis cosicas. Vale, ahora, ¿cómo continuamos? Continuamos de la siguiente manera. Eh, si quisiéramos encontrar las contraseñas de esos tres usuarios, hay varias aproximaciones. Una de ellas es crear una especie de crowler, crowlear toda la web, por lo menos la parte visible, lo

**[0:57:09]** que podríamos navegar e y obtener las palabras, crearnos un diccionario tipo Ceul, conocéis la herramienta, parsea todo el sitio y extrae carácteres, bueno, caracteres, strings, que podrían ser contraseñas de algún usuario. Esa es una aproximación. Para eso hay que hacer un crawler y un diccionario personalizado para esta web.

**[0:57:32]** Una segunda opción es mirar lo que no vemos. Es decir, en un web server no todo está enlazado, no todo está indexado, con lo cual habrá rutas dentro del mismo que no llegamos. ¿Vale? Para eso podríamos descargarnos un diccionario online de los típicos que hay de seguridad, de listas de de bueno,

**[0:57:50]** para pen testing y intentar descubrir qué hay y qué no. Vale, también lo vamos a hacer y vamos a empezar por el primero, si os parece. Vamos a hacer un pequeño crawler, pero antes de nada vamos a hacer un w RWAW para tenerlo ahí de referencia. Y ahora

**[0:58:08]** para hacer un crawler lo que necesito realmente es acceder a las URLs de todo lo que voy descubriendo según voy navegando, ¿no? Eso es lo que va a hacer nuestro script a continuación, pero antes vamos a prepararnos el comando igual que hicimos antes, que es mucho más visible desde aquí, ¿vale? Entonces,

**[0:58:22]** tenemos que buscar HFS en todas las URLs de este sitio. Eh, fácil, ¿no? O sea, si hacemos un W RAW, podríamos hacer con set, pero esta vez lo voy a hacer con grab y voy a utilizar una expresión - o y p. Ahora os explico. - O es

**[0:58:40]** exclusivamente devuélveme el objeto por el que estoy. Aquí va a haber un patrón. Pues ese patrón, si yo busco HRF, vamos a hacer una prueba. Hr sin más. A quitar el AP, me va a devolver líneas con los HR, es decir, hay una, 2, 3, 4, 5. Me

**[0:58:57]** está devolviendo solo eso, no toda la línea. Por defecto, Grab devuelve toda la línea, ¿verdad? Vale, dicho esto, si yo hago un grab o y activo una funcionalidad de PL, fijaros, para hacer substrings P, aquí lo que hacemos es lo siguiente, ¿vale? Y esto sí me lo copio

**[0:59:17]** porque de verdad no me lo sé de memoria. HF igual esto de aquí, HRF igual a esto, ¿vale? Ahora os explico. Es decir, nuestro patrón es HRF igual y una comilla simple. Por ejemplo, hasta aquí llegaría y diría, "Vale, aquí estoy colocado. El contrabarra K me borra lo anterior,

**[0:59:39]** me borra esta parte del patrón que no nos interesa, ¿vale? Y después tomamos, como vimos antes con esta expresión hasta el final de una comilla. Es decir, nos estamos quedando con esto, que es justo lo que queremos. Veis que son rutas relativas, podría haber rutas absolutas con todo el

**[0:59:58]** HTTP por delante. Podría haber rutas incluso fuera que se fueran a la internet con un enlace a otra web, lo que fuera. Vale, en principio lo vamos a dejar así. Y si veis lo que nos produce es ese resultado. Directorios, proyectos, seguridad, historial, login, registro, todas las URLs que ha

**[1:00:15]** encontrado aquí. Vale, lo mismo gracias a nuestro comando personalizado. Si lo hacemos en historial, pues lo mismo, obtendríamos el resto y así tenemos que crawlearlas todas. Yo lo que quería era que nos quedáramos con nuestra expresión para usarla dentro del script, ¿vale? Y ahora sí, vamos a hacernos un script

**[1:00:35]** crul.shs SH. Una cosa os digo, nunca voy a ser capaz de hacer un crowler mejor que uno de alguna herramienta que ya conocéis que lo hace de por sí, por ejemplo, CWL, porque lo hace mucho mejor. Son herramientas super probadas, pero aquí estamos en un contexto en el que no

**[1:00:51]** podríamos instalar instalarnos la herramienta, ¿vale? Ese es el contexto, esa es la práctica, ¿vale? Ch mod U+ X y al CR. CR no es crawler. Crawler punsh. Vale, si van, si van user bin m, correcto. Vale, primero una parte de configuración y ahora os voy explicando, ¿vale? ¿Cómo vamos a hacer esto, ¿vale?

**[1:01:26]** La base URL creo que no es necesaria, pero bueno, que sepáis que es la URL que estamos trabajando hasta ahora. una cola y un fichero de URLs. ¿Vale? ¿Qué es lo que vamos a hacer? Realmente este script va a ir procesando un fichero de cola. Al final es una cola, es un fichero y

**[1:01:45]** las líneas de ese fichero significan URLs que están a la cola. Y en URLs vamos a almacenar los resultados de URLs que vamos encontrando, además de forma única, que no haya repetidas, que va a ser nuestro resultado final al final. ¿Vale? ¿Qué vamos a hacer? Vamos a ir.

**[1:02:03]** Tomamos la primera línea del fichero de cola, la procesamos, encontramos más links, comprobamos si esos links ya están en el fichero final, si no están, los agregamos al fichero final y también a la cola. Y seguimos con la siguiente línea, así hasta que se nos acabe el fichero. ¿Vale? Eso lo vamos a

**[1:02:22]** estructurar de la siguiente manera. Y para empezar vamos a vaciar los ficheros porque si hacemos varias ejecuciones vamos a estar acumulando información que no nos interesa. Entonces es una buena medida vaciarlos desde el principio. Y lo podemos hacer así simplemente con una redirección de entrada desde la nada,

**[1:02:38]** perdón, de salida desde la nada hasta nuestro fichero, que en este caso es cola. También podría valer con dos puntos por delante, que es la instrucción vacía, la instrucción absurda de bas, eh, dólar URLS. Así los estamos vaciando. Y para empezar necesitamos una semilla que la voy a

**[1:02:56]** incluir ya antes de que se me olvide, que es eh hacer un eco de nuestro slash, ¿vale? Slash, correcto. Y esto se lo vamos a añadir a nuestra cola. ¿Vale? Y ahora vamos a definir una función crow que reciba un parámetro de una web. Y esta función se va a centrar en hacer

**[1:03:23]** un crowling o recuperar las URLs de una web en concreto, de una URL concreta. Vale, vamos a definir un e esto era, vamos, una variable local con la palabra reservada local. Esto es scope de variables. Aquí eh voy a definir e current path. La he llamado aquí current

**[1:03:43]** path igual dó 1, parámetro que nos viene de fuera, ¿vale? Y eh bueno, luego seguimos. Primero voy a estructurarlo todo y vamos a vais a entender bien cómo hacemos todo este crowling, ¿vale? Y luego seguidamente hacemos un while y este while va a recorrer la cola tantas veces haga falta

**[1:04:04]** hasta que se acabe las URLs de la cola. Eso se lo decimos fácilmente con una comprobación. Menos s de nuestro fichero de cola. ¿Vale? Esto quiere decir que mientras nuestro fichero de cola tenga datos, tenga un tamaño en bytes mayor que cero, entonces es que hay cosas que tenemos que seguir

**[1:04:25]** procesando, ¿vale? Un punto y coma, do y un dan al final, ¿vale? Entonces, vamos a centrarnos primero en la función de crowling, ¿vale? Aquí lo primero que tenemos que hacer es una vez tenemos nuestro curre en paz, pues sencillo, vamos a crear la variable new links y esto con nuestra sustitución de

**[1:04:46]** comandos que vimos antes, le vamos a agregar la instrucción que habíamos creado. Así. Y aquí le vamos a dar dólar. Sí, dólar tiene que ser current paz. Pues estamos haciendo un W RW a ese current paz y estamos haciendo la extracción en lista de las URLs de esta

**[1:05:08]** página. ¿Vale? Y ahora sencillo, hacemos un for para iterarlas. Ahora tenemos que comprobar si esas URLs nuevas están o hay que agregarlas a la cola. ¿Vale? Entonces hacemos un for, lo voy a llamar link in dollar new links, ¿vale? este de este valor punto y coma do dane.

**[1:05:38]** Vale y aquí tenemos que comprobar si el link que tenemos entre manos eh no está dentro de nuestro fichero final. Tenemos que agregarlo tanto a la cola como al fichero final. ¿Vale? Esto lo hacemos con un if por delante. La negación es con la admiración y hacemos un grab. Y ahora os explico por qué es

**[1:06:03]** un -x o - qx, no importa el orden. De dólar link y dólar total URLs. Bueno, URLs que es nuestro fichero. Así, ¿vale? Punto y coma. Vamos den dan eh no dan no fi vale. ¿Por qué es así? O sea, grab aquí nos está actuando - qutet, es decir, no no nos devuelvas salida. Y

**[1:06:46]** simplemente compruébame con un X que el link está exactamente en una de las líneas de nuestro fichero de URLs final. Si es que no, pues las agregamos, que es lo que hacemos en esta sentencia. Dollar link, lo agregamos y agregamos con doble redirección. Recordar que si utilizamos solamente una, estamos machacando el

**[1:07:08]** fichero y no lo queremos. y lo agregamos a nuestro fichero de URLs. Y lo mismo para nuestra cola porque es una URL nueva que hemos descubierto y tenemos que procesar en la siguiente vuelta del bucle que está abajo, el while, ¿vale? También a a la cola, a los dos sitios.

**[1:07:29]** Perfecto. Esto está así. Bien, luego cuando lo ejecute veremos algún problema seguro porque es difícil que salga la primera, pero los corregimos sin problema. ¿Vale? Y ahora nos vamos a la parte, digamos, al core del crawler. Vamos a decirle dentro del while una URL, una variable URL. Y aquí, como os

**[1:07:48]** dije, tenemos que tomar el primer eh la primera línea de nuestra cola, que es un fichero. Eso se hace también con sustitución de comandos. Utilizamos el comando head. Comando head -1 o - n1 me va a tomar la primera línea de un fichero, en este caso de la cola.

**[1:08:07]** Vale, ahí la tendríamos. Será una URL. Ahora vamos a añadir un mensajito para cuando lo estemos procesando ver algo, crowling y lo que sea. Vamos a darle dólar URL para que nos muestre qué URL está en este momento haciendo el crling. Y e ahora nada más tenemos que eliminar

**[1:08:30]** de la cola esa URL que ya está procesada. Eso lo hacemos con un set y tenemos que utilizar la opción menos I de sed porque tenemos que modificar el fichero. Si no, set por defecto no modifica el fichero de entrada, ¿vale? Nosotros sí queremos modificarlo, por lo tanto utilizamos - i. Y ahora, muy

**[1:08:47]** sencillo, en set se le dice que la primera línea la deleteamos 1 D. Vale, esto es sintaxis de set, eh, hay que saberla y no hay otra de la cola Q, ¿vale? Y una vez está eliminada, vamos a hacer un paso de em eliminar duplicados, porque es verdad

**[1:09:07]** que en una página web puede haber varios links iguales y no nos interesa volverlos a procesar. Entonces, hacemos un short men u. Así ya me va a ordenar de forma alfabética todas las URLs que hay ahí. Hago un dólar de que, que es el fichero que queremos ordenar y tenemos que

**[1:09:26]** sobreescribirlo. Claro, tenemos que reordenarlo y escribirlo de nuevo. Para eso utilizamos el parámetro - o de Q de sort, perdón, sobre Q. Y eh esto es muy tentador hacer lo siguiente, es así, ¿verdad? con una redirección, guardar lo que procesamos del primer comando ya sin duplicados y guardarlo en el mismo

**[1:09:51]** fichero que estamos utilizando en el comando anterior. Pero esto no va a funcionar. De hecho, esto lo que va a hacer es machacar el fichero de cola final y no es deseable. Esto es porque las redirecciones funcionan de tal manera que no siempre vamos a tener los resultados esperados. ¿Vale? Aquí lo que

**[1:10:05]** hay que hacer es utilizar el parámetro menos o que me lo va a escribir en un fichero. Aquí entiendo que short tiene algún tipo de archivo intermedio que nos libra a nosotros de hacerlo y lo utiliza de forma temporal para reescribir sin afectar al origen. ¿Vale? Vale. Y hasta

**[1:10:21]** aquí estaría. Ahora voy a añadir los mensajes finales. Una vez acabemos el bucle while, vamos a poner pin del pin del crowling. Vamos a añadir aquí una barra así bonica y le vamos a hacer ya, ¿por qué no? Un cut de nuestro fichero de URLs, que es el resultado final. ¿Vale? Y ahora, mm,

**[1:10:44]** no sé si hay algún error, lo vamos a ver. Enseguida mezcaba un poco el la variable Q, que es así un poco para escribirla. A veces se me queda una una E o una u. Fin del crowling. Bueno, vamos a verlo. Si da algún error lo solucionamos. Vale,

**[1:11:00]** hago un punto slash crawler. SH. Vale, ahí tenemos un problema porque esto no es normal. Vamos a ver qué es. Además lo he escrito mal. Raulí, Raulín. Vale, dejarme porque antes mientras lo estaba haciendo, me estaba dando una sensación de que esto no estaba bien. No, no, no

**[1:11:26]** lo necesitamos. Vale, a ver, darme un segundito que lo miro. Espera, espera, Jorge, que te pongo. Vale, nada, que ahora que creo que ya sí ya ha encontrado cómo se hace. Parece esto que es una comedia, pero no lo es. Vale. Eh, métete, ábrete otra pestaña, le das, te

**[1:12:02]** comparto pantalla si quieres, le das a YouTube Studio. Vale. YouTube Studio. Eh, ¿estás viendo mi pantalla? Vale, mira, yo yo me he iniciado un directo también en en privado para que tú veas cómo es. estás en la parte de contenido aquí en en YouTube Studio. Okay. Nada, eso gente, estamos solucionando lo

**[1:12:38]** del chat. Eh, yo creo que lo vamos a conseguir ahora sí pues ahí va. Te vas a la parte en directo y le das aquí a detalles, a donde pone el lápiz. Y ahí en personalización ahí te tiene que salir ya 100%. No, espero, eh. Ah, espérate que te estoy presentando.

**[1:13:08]** No estoy viendo tú. Tú no ves la mi pantalla. Sí, no. ¿En qué pestaña estás tú? Pero creo que no me están entendiendo. Ábrete un un URL de YouTube. O sea, métete en YouTube. Eh, aparte es que claro, te veo con lag, eh. O no me estás compartiendo o te estoy

**[1:13:47]** viendo con mucho lag. Vale, no sé cómo va el el directo ahora mismo. Vale, métete, mira, en tu icono de en de tu perfil, ahí dle a YouTube Studio. Ahí YouTube Studio, le das a content. Ahí va en directo. Eso es lo que estaba haciendo antes o vale. Lif,

**[1:14:36]** vete ahí al lápiz en customization. Ahí live chat. Anyone, dale participant mode, anyone. Pero está a mí no me sale, eh. Voy a ver. Es que ahora no estoy ni viendo el directo. A ver si no sé la gente si podrá escribir, ¿eh? Sí. ¿Qué pasa, gente? ¿Cómo estamos?

**[1:15:18]** Bienvenidos a la realidad. Vale, sí, lo del chat de, o sea, y lo he descubierto ahora. Madre mía. Bueno, eh, ahora sí, vale, ya que estamos aquí, hemos hecho la pausa. Eh, lo que estaba comentando antes, que ahora sí puedo pasar por aquí cosas y estar pendiente y demás, porque estaba

**[1:15:42]** yo aquí viendo el el directo, pero no no no podía hacer nada, o sea, estaba intentando solucionar eso. Deciros, para los que no estáis enterando de nada, para los que queréis empezar de cero o que ya sois programadores o os gusta los sistema operativos, distribuciones, al final el

**[1:15:58]** contenido de Juan es muy técnico y él tiene bastantes apuntes, recursos. Entonces, la idea es que podáis todos participar eh por la comunidad que vamos a crear, bueno, que está creada, que la acabo de pasar ahí por bueno, está en la descripción y la acabo de pasar por el

**[1:16:17]** chat y ahí podréis opinar. Vamos a estar con vosotros, hacer votaciones sobre el contenido de Juan, qué es lo que gusta más, qué es lo que no, eh, para optimizar y dar una mayor calidad a todo. Y nada, vamos a hacer un lanzamiento seguramente que no podemos desvelar de momento, pero que os va a

**[1:16:35]** gustar bastante. Yo solo lo dejo ahí, ¿vale? Y y nada, para los que estén activos por ahí y sean pues bastante fieles al contenido de Juan, van a tener prioridad para ese ese lanzamiento y ese acceso, ¿no? Así que nada, Juan, ahora sí te dejo todo tuyo. Ya está el chat,

**[1:16:52]** ya podéis hablar, podemos hablar, estamos todos aquí activos y seguimos. Hemos tardado, pero se ha conseguido. Muchas gracias. Pues nada, vamos a continuar. Vale, estábamos en este eh estábamos viendo un problema en el crawling, ¿vale? Que estoy detrás de ello. Lo voy a lo voy a revisar con

**[1:17:18]** vosotros ahora que os leo. Si alguien lo ha visto, que que no se quede callado, me lo diga. Si no, a ver, tengo el fichero original, lo sustituyo, pero me gusta ver por qué no funcionan las cosas y es que aquí no está pasando del primer crawling. Vamos a ver por qué esto lo estará

**[1:17:37]** haciendo. Estoy llamando a la función la no la estoy llamando. Esto es lo típico de que creas un botón y con una función tremenda por detrás y no y no la estás llamando después. Vale, Crow. Claro, no estaba llamando la función Crow, con lo cual no se está

**[1:17:54]** haciendo nada. Tengo que llamar Croul con el dólar URL. Ahora ya espero que sí. Vale, vamos a darle. Vale, esto ya tiene mejor pinta. Vale, veis que ha estado haciendo el crowling directorio por directorio. Se ha profundizado todo lo que ha podido utilizando esta especie de sistema de

**[1:18:15]** ficheros pila, no sé cómo llamarlo. Y ha terminado el crowling y ahora nos ha hecho un cut. Y estas son todas las URLs que hemos encontrado de este sitio, sitio eh super minimalista, ¿vale? Para el ejercicio tampoco era cuestión de poner un directorio aquí de 500 meg de

**[1:18:33]** texto, ¿vale? Entonces, bueno, vemos que nos ha detectado también una URL externa que no deberíamos crowlear porque no vamos a crowlear Google. Ya sabéis que los crowers tienen el problema ese de que se pueden desmadrar, no se pueden ir de madre yéndose por URLs que no te interesa. Nosotros estamos en un e

**[1:18:51]** directorio, vamos, en una web concreta. Entonces, eh bueno, en este caso tampoco es tan doloroso. Habría que hacer una excepción dentro del código, pero no no pasa nada, ¿vale? De momento lo ideal sería eliminar y habría formas de detectarlas y quitarlas de la lista, ¿vale? Pero bueno, no nos importa.

**[1:19:10]** Ahora que tenemos nuestro listado de URLs, lo que vamos a hacer es generar nuestro diccionario. Y yo originalmente os reconozco que eh hice un script nuevo, pero viendo que era script tras script, que da un poco de pereza, dije, ¿por qué no aprovecho el crowling para hacer ya el almacenamiento de palabras

**[1:19:29]** en el mismo? No, eh, parece que tiene sentido porque al final la estructura de recorrer la web es la misma, es el mismo procedimiento, ¿verdad? Entonces, vamos a hacer lo siguiente. Vamos a hacerlo directamente en el fichero. Si yo hago un w RAW, bueno, pues tenemos ahí la la

**[1:19:43]** web eh original y vamos a hacer nuestra instrucción core. Ya me salen hasta palabras concretas para las instrucciones que vamos creando nosotros. ¿Vale? Si le hacemos una tubería por delante, lo que vamos a hacer es vamos a hacer lo primero objetivo. Nuestro objetivo ahora es de cada URL tomar las palabras que

**[1:20:04]** pueden ser parte de un diccionario. Por ejemplo, esta. por ejemplo, el título, el H1 y demás, ¿vale? Y aprovechando el crawler, vamos a ir almacenándolas en todas las eh webs de este sitio web. Vale, lo primero vamos a separarlas un poco de las etiquetas para que no se nos

**[1:20:19]** mezclen esto con un set. Hemos eh prácticamente lo mismo que hicimos antes. Vamos a detectar etiquetas de cierre y la vamos a transformar por la misma etiqueta de cierre, pero con un espacio por delante y de forma global. Si hacemos eso, ¿me escucháis bajo? A ver. Hola. Hola.

**[1:20:38]** Lo subo. A ver. ¿Me oís? Igual era que he puesto yo el micro. Ahora, ¿qué tal? ¿Me oís? Se escucha muy bajo, ¿eh? Sí, lo he subido, yo creo que a tope. Eh, voy a darle un poco más aquí. Mira, lo subo más. Tampoco está bien. Vale. Okay. Hm. Vale,

**[1:21:05]** he separado un poquito las palabras y ahora vamos a lo mismo. Vamos a quitarnos de medio los tags HTML. Lo hemos visto antes, no voy a perder tiempo escribiéndola. Me la copio. Aquí lo estamos viendo más o menos. Y ahora lo que vamos a hacer es para darle forma

**[1:21:23]** de lista vamos a utilizar otra utilidad del sistema que es TR, que es eh solamente sirve para traducir de un stream de información, de un texto, la un carácter por otro, ¿vale? No nos transforma strings, sino caracteres. Y vamos a decirle que los espacios nos los transforme a un salto de línea tal que

**[1:21:44]** así, ¿vale? Y aunque nos añade muchos saltos de línea más de los necesarios, tendríamos lo que es una primera lista de palabras, ¿vale? Más o menos, ojo, eh, lo mismo, hay utilidades que hacen un diccionario mucho mejor que una instrucción de la terminal, ¿vale? Entonces, tendríamos esta instrucción

**[1:22:03]** que me la voy a copiar y ahora la vamos a aprovechar en nuestro script crawler, ¿vale? Vamos a venir aquí, vamos a definir una nueva variable con un diccionario final, de hecho, lo voy a llamar final dict. igual y en nuestro directorio en el que se está ejecutando

**[1:22:21]** este script vamos a crear pues un fichero nuevo que se llame diccionario eh acercorp.txt txt. Así. Vale, y ahora dentro de nuestras funciones aquí por aquí, por ejemplo, cuando encontramos una nueva, que es este punto de la función, pues podemos agregar eh nuestro comando para que haga el la

**[1:22:51]** obtención de las palabras, ¿no? Y eso lo vamos acumulando en nuestro audicionario. Hacemos esto directamente. tener en cuenta que aquí estamos ejecutando la orden directa, no hace falta e ponerla como hemos hecho antes porque no la vamos a asignar a nada, simplemente la vamos a a ejecutar y lo que extraiga lo

**[1:23:09]** va a añadir a un fichero. Ojo, doble de redirección hacia la derecha para no machacar el fichero de cada vuelta a la función. Y aquí si le indicamos e el nombre que le habíamos puesto aquí a la variable, que era final dict, creo que es, ¿correcto? Vale, y ahí estamos

**[1:23:26]** guardándolo en la propia en el propio diccionario. Vamos a ejecutarlo. Creo que así debería funcionar. Vale, hacemos un cut de nuestro diccionario, ¿vale? Y vemos que aquí hay, ah, se me ha olvidado una cosa, perdonar, me he dado cuenta ahora al ver la salida, claro, estamos haciéndolo en el

**[1:23:48]** directorio index todo el rato. Tenemos que pasarle un parámetro. En este caso será dólar dólar link. No entiendo. Eh, creo que sí. Dollar link, new links, curre en paz. Sí, me la voy a jugar. Venga, voy a vaciar el fichero para vaciar un fichero y mantenerlo, no eliminarlo, sino dejarlo a cer bytes.

**[1:24:09]** Utilizamos esa redirección de la nada hacia nuestro diccionario. Vale, así lo vacío. Lo vuelvo a ejecutar. Vamos a hacer otro cut de nuestro diccionario. Y aquí vemos que efectivamente tenemos pues palabras. Claro, esto está muy mal todavía y pero ahora vamos a procesarlo. Ya sabéis que si es bueno bas en algo es para procesar

**[1:24:32]** streams de datos como hemos visto hasta ahora, ¿vale? Entonces podemos hacer primero un short men u para eliminar duplicados y eh lo aplicamos sobre nuestro diccionario, ¿vale? Esto ya nos lo pone en forma de lista un poco más curioso. ¿Vale? Después vemos que, por ejemplo, hay símbolos de puntuación al

**[1:24:50]** final de algunos algunos valores. ¿Cómo los quitamos? Pues sencillo, como no, utilizamos nuestro querido sed y le aplicamos la siguiente la siguiente estructura que es eh ese de sustitución. Y podemos definir un conjunto que fuera puntos, comas, punto y coma, dos puntos, todos los símbolos de puntuación que

**[1:25:10]** quisiéramos eliminar de de esta de esta lista. Vale, pero si lo dejamos así me va a eliminar cualquier punto que haya y estábamos viendo que, por ejemplo, los emails no queremos que los elimine, ¿vale? Porque es parte de la de toda la palabra. Entonces, hay que indicarle en

**[1:25:26]** expresiones regulares existen dos formas de indicar el inicio y el final de una de un string. El circunflejo es inicio del string y el dólar es el final del string. Entonces, aquí lo que queremos es que elimine los que estén al final del string, ¿vale? Así. A ver, vale, perdonar que me falta

**[1:25:49]** esto, sustituir por la nada de forma global. Vale, aquí veis que me ha respetado los puntos por el medio de un string, pero me ha eliminado aquellos que estaban. Eh, pues por ejemplo, teníamos esa R que no sirve para nada. Pas, dos puntos me los ha tenido que

**[1:26:04]** eliminar. Vale, lo tenemos por aquí en algún sitio. Bueno, no la veo ahora, pero sí, ahí está. Mira, pas, por ejemplo, me lo he eliminado. Vale, eso fuera. ¿Qué más cosas podríamos hacer? Eliminar palabras, pues que tengan, por ejemplo, una sola letra. Eso no va a ser ningún

**[1:26:20]** tipo de contraseña, ¿verdad? Eso se puede hacer así también pasando otra tubería set y haciendo lo siguiente, que es slash e y le indicamos lo que empiece el símbolo punto, que es cualquier carácter y acabe. Es decir, esto es exactamente un carácter, sea cual sea, número, letra, un carácter.

**[1:26:42]** Ese punto lo define así, ¿vale? Si lo hacemos, perdón, si lo hacemos así le tenemos que decir que lo elimine. Slash delete, lo de nuevo sintaxis de set que hay que conocer, ¿vale? Ahí, por ejemplo, me he eliminado, pues no veo ninguna palabra de solo un carácter, ¿vale? más procesamiento que podríamos

**[1:27:02]** hacer aquí. Ya paro, eh, pero podríamos incluso eliminar, si conocemos la política de contraseñas del servidor, podríamos eliminar todas aquellas palabras que fueran menores de h 5 10 la caracteres, aquellas que contuvieran ciertos caracteres no soportados. Es decir, ahí estaríamos ya jugando con lo que haya definido el servidor como una

**[1:27:23]** contraseña válida, ¿vale? Podríamos extraerlas del diccionario y ahorrarnos procesamiento después, ¿vale? Pero en principio este diccionario parece que está bien. Vamos a guardarlo en no en el diccionario original, sino en otro que sea barra baja final, por ejemplo, y ahí lo tendríamos. ¿Vale? ¿Y ahora qué vamos a hacer? Pues evidentemente, vamos a

**[1:27:43]** intentar hacer un login por fuerza bruta contra los usuarios que vimos que estaban registrados, que eran Elena, Admin y Devobs, ¿vale? Para ver si alguna de esas palabras de nuestro diccionario acuñado a nuestro servidor da OK. Vale, lo primero para hacer el login W eh Row login, veíamos que era lo que

**[1:28:09]** nos pedía era ir contra out y tirar un user y un password. Vale, eh voy a copiarme directamente la la estructura para no tardar demasiado si me deja ahí. Vale. Y lo que le voy a decir es lo siguiente, ¿vale? Nosotros si hacemos esto y le digo que de usuario sea pues vamos a

**[1:28:32]** decir Elena la primera pas 1 2 3. Esto funciona así me dice denegado porque no es la contraseña esta. Vale, podemos hacer lo siguiente y aquí me la voy a jugar un poco, ¿vale? En vez de hacer un script nuevo, estamos hartos de ficheros, voy a hacer un while

**[1:28:50]** read de nuestro diccionario y le voy a pasar parametrizado cada palabra a ese usuario. ¿Vale? Lo voy a hacer así, además a pelo en la cel, a ver si no meto la pata. Vale, do utilizo el back slash y aquí se me queda la sel ahí como diciendo, "Vale, dame más, no, termina

**[1:29:10]** lo que has empezado. Hago un res igual y volvemos a poner nuestro curl, que lo debo de tener, no, esto no, debo de tenerlo por aquí de antes. Lo copio y lo pego. Curl. Hola, Auz. No sé por qué no me estaba escribiendo. A ver, ahora Curul men X post y este usuario,

**[1:29:38]** evidentemente está parametrizado. Bueno, podía haberlo dejado, la verdad. Vamos a dejarlo así un momento. Ahora os explico por qué. Y aquí vamos a ponerle la variable que va a ser la palabra del diccionario, que vendrá al final del bucle inyectada. Vale, ahora lo veremos. Cuando esté todo lo veremos más claro.

**[1:29:53]** Eh, y de usuarios voy a utilizar la expansión de la cell eh de tipo prace expansion, la expansión de llaves para meterle aquí los tres usuarios que teníamos con posible contraseña en el servidor, que ya habíamos averiguado en un paso previo. Los se los añado. Son Elena, Devobs y admin.

**[1:30:11]** Vale, hasta aquí. Perfecto. Añado un punto y coma al final y hago un backlash. Vale, más cosas. Ahora vamos a hacer una comprobación. If si no, si el resultado de resurtiene la palabra era denegado con la primera mayúsculas. Bueno, podríamos dejarlo así incluso tener en cuenta que esto es un substram.

**[1:30:44]** Sí, si no la contiene, entonces es que hemos dado con un usuario y un password correctos. Vale, hacemos un punto y coma, un back slash y sigo poniendo instrucciones. Hacemos un den eco y le decimos password pound dos puntos y dólar rest y por ejemplo así una llave dólar line que es el

**[1:31:07]** password de nuestro diccionario, ¿vale? punto y coma backash y aquí termino el el bucle, perdón, el bucle en la sentencia if con un fi backlash dan para terminar el while y le inyecto nuestro diccionario que era diccionario acero cororp final.txt. Vale, voy a darle un repaso antes de darle al

**[1:31:38]** intro. Pero en principio creo que debería funcionar el parámetro U, parámetro P de password, dollar line, dólar line if. Si alguien ve un error que me lo comente, eh, que ahora ya os puedo leer. Mm. Y bueno, yo casi prefiero darle y que dé un error si lo tiene que dar.

**[1:32:00]** Vale, primera cosa es que se me ha olvidado darle en el cool el menos ese que se me olvida siempre aquí para que no nos ponga eso. Vale, vale. Pues nos lo ha hecho. Se me ha olvidado hacer una cosilla que es un pequeño apunte pero no os lo ha hecho. Y

**[1:32:19]** aquí vemos que hay un success y tenemos la primera flag. Nos ha dicho que para Elena Martínez el flag es este la respuesta del servidor y la password es galeón. 2026, que era una palabra que estaba en alguna de SAS webs que hemos visto antes, ¿vale? Elena Martínez, aquí si

**[1:32:37]** sustituimos por el password Galeón 2026, ¿vale? Otro tema, como lleva una admiración, vas está intentando interpretar esa admiración, que es un carácter especial. A ver, ¿dónde estoy? eh aquí y eh lo que tenemos que hacer es, vale, es que no me la no me la haba guardado, ¿vale? Tenemos que ponerlo

**[1:33:07]** entre comillas simples. Las comillas simples literalizan todo en base, es decir, si hubiera aquí alguna variable, algo, lo literaliza, es decir, lo hace todo texto plano. No voy a interpretar nada, ¿vale? Esa es la clave. Las comillas dobles permiten ciertas cosas. Entonces, haciendo esto, ya veríamos que efectivamente hemos hecho un login

**[1:33:28]** correcto con Elena y nos está dando la primera flag. Vale, hasta aquí bien, lo hemos entendido. Siento que se ve así, pero bueno, es como meterlo en un script, ¿vale? Leemos el diccionario y hacemos una fuerza bruta contra el login con los tres usuarios y el que ha dado

**[1:33:47]** OK ha sido el de Elena. Vale, creo creo que está claro. Vale, os leo por ahí. Vale, ¿qué tal me escucháis? Ahora mejor, ¿no? Sí. Vale. Y vale. Okay. Pues continúo. Vale, tenemos una flag. Vamos a por la segunda. Esta es un poco más divertida, mi opinión. Vale, eh, vamos a

**[1:34:15]** descargarnos un, lo que decía, vamos a fucear, vamos a utilizar la técnica de fasing. Veis que hay herramientas tipo Gobuster, tipo eh UFO, ¿vale? Que te lo hacen genial, pero aquí lo vamos a hacer a mano porque somos así de locos o yo estoy loco. Y vamos a hacer un pequeño fuceador

**[1:34:36]** basándonos en un en un link, en bueno, en un diccionario, digamos. decklist, que es este de aquí. Vale, vamos a este es un recurso que probablemente lo conozcáis, que es Daniel Miesler checklist y aquí tenemos en web content un diccionario de lo que son las rutas más comunes en los web servers, ¿vale?

**[1:34:59]** Lo que vamos a intentar es descubrir rutas dentro de este servidor que no estábamos viendo navegando por él. ¿Cómo lo vamos a hacer? Pues vamos a descargarnos uno de estos Raft que son estándars casi raft small words, este de aquí. Vale, nos lo vamos a descargar con un Curl menos O para que guarde el mismo

**[1:35:19]** nombre. Y lo que pasa es que tenemos que ponerle la URL en RAW, ¿no? Vale la URL directa desde el desde el lo que es el git. Vale, la tengo por aquí. Se consigue desde el git también, pero bueno, por no buscarla, que la tengo aquí. Y con esto

**[1:35:36]** eh, perdona, ah, perdón, es que es menos o mayúscula, menos o ahí me lo descarga. Hacemos un LS, vemos que tenemos aquí el RAF Smartw. Si hacemos un conteo de palabras de ese diccionario de rutas, pues tiene 43,000, que no son pocas. Si hacemos un head menos h 15 para ver las

**[1:35:57]** primeras 15 líneas, pues vamos a ver que son rutas de este estilo, imágenes, admin, incluse, tal, no sé cuánto. Vale, entonces ahora vamos a utilizar este diccionario para intentar encontrar algún lugar oscuro del servidor en el que haya algo que no hayamos podido encontrar navegando por él, ¿vale? Y lo

**[1:36:17]** vamos a hacer también a las bravas. C. Voy a definir un contador para que salga luego más bonico. Así. C = 0. Ahora, while read line punto y coma do. Si al final veis que las estructuras son todas muy parecidas. Vamos a hacer un incremento de la variable C para que vaya sumando.

**[1:36:39]** Fijaros, tenemos hasta 41,000 creo que eran. Y vamos a decirle con una expansión aritmética para hacer operaciones en base se hace así. Cogemos el valor actual de C y le sumamos uno punto y coma back slash. Seguimos proporcionando instrucciones. Aquí voy a añadir un detalle que me gusta para que

**[1:36:58]** luego la salida salga bonica. Esto es con print famos dando un retorno de carro y estamos escribiendo la misma línea, de forma que así no se nos va todo hasta abajo como vimos antes, sino que vamos a retroceder una línea y vamos a escribir ahí el siguiente texto del

**[1:37:12]** que vayamos dando de feedback. ¿Vale? Luego vamos a hacer nuestro resultado igual expansión de sustitución de comandos. Y ahora vamos a fijarnos exclusivamente en la respuesta del servidor, pero en el código de respuesta. Sabéis que cuando hacemos un cur un get a un servidor y nos devuelve algo, pues normalmente obtienes un

**[1:37:36]** obtenemos un código de estatus tipo 200 o cuando accedemos a un recurso no encontrado es un 404. todo esto. Entonces, aquí vamos a discriminar por el código de respuesta, ¿vale? Y me lo voy a copiar directamente desde aquí y lo pongo. Vale, eso no era lo que quería. Y esto

**[1:37:59]** tampoco. A ver, no me lo he copiado bien ahora. Vale, hacemos un - silencioso - w es la instrucción que buscábamos y esto hay que decírselo así a Curl. Le ponemos http code y nos va a devolver solamente la respuesta tipo 200, 2011, 400, 500, lo que sea. Vale, accedemos a nuestro

**[1:38:22]** servidor y line es la línea del diccionario que hemos descargado antes. Vale, y punto y coma back slash y seguimos proporcionando instrucciones. Y ahora vamos a hacer el discriminante if. dólar res e digamos se parece a siempre mejor expresiones que no sean no sea un igual 200 porque puede haber un 2011 un

**[1:38:46]** 206 que también son válidos que contenga un dos o que empiece por un dos vale con eso nos valdría back slash y mm vale vamos a dar un mensaje en caso de que eso ocurra Eco men e para interpretar este tabulador. Lo separo porque vamos a tener la expresión de antes escribiendo.

**[1:39:10]** Ahora lo veréis. Dólar line y nos está dando un 200. Va a poner mejor así que es un poquito más correcto. Vale, back slash. Siguiente instrucción. Sencillo. Cerramos el fi con un fi, el if. Y la última ya es un para cerrar el bucle del while done. Y le estamos inyectando

**[1:39:28]** nuestro diccionario raftmallws.txt. Eh, le voy a dar sin miedo y vamos a ver qué pasa. Pues que lo está haciendo. Lo está haciendo. Veis que está yendo de forma secuencial de la forma más ineficiente posible, por cierto, y está trabajando cada línea de ese diccionario contra el índex del servidor

**[1:39:56]** y aquellas que encuentra. Login existe, es la primera que ha encontrado en la posición nueve del diccionario. Ha dado un OK, existe y ahora está pues procesando todas las demás, pero veis que es bastante lento, bastante lento porque está utilizando el lo lo mínimo posible. Podíamos haberlo paralelizado

**[1:40:11]** para que utilizara más cores y demás, que fuera más rápido, que es lo que hacen las herramientas buenas y lo hacen de una manera óptima. Vale, ya salta otra registro que existe. Vale, entonces vamos a esperar un poquillo a ver si salta algo que eh que nos sirva para

**[1:40:26]** encontrar más pistas, ¿no? Vale, hasta aquí. ¿Qué tal vais? Ahora tengo un rato mientras esto termina. ¿Cómo lo veis? Eh, ¿lo entendéis? ¿No lo entendéis? ¿Os parece demasiado complejo? A ver, es verdad que estamos con temas bastante complejos desde un nivel muy bajo, pero bueno, eh, a mí me

**[1:40:44]** interesa que que veáis el potencial que tiene Bas. incluso en una situación tan eh tan compleja, ¿no? O de vamos, que no tengamos herramientas ni nada parecido y veis que se pueden conseguir cosas. Vale, ahí estamos viendo que ha detectado directorio también y ahí sigue trabajando. Como digo, se podría haber

**[1:41:10]** optimizado, pero bueno, tampoco vamos a a meternos más en detalle porque estamos aquí dos dos meses. Gracias, Dust 115RD5. Eh, sí, está complejo. Lo entiendo, lo entiendo. Sí, sí, pero bueno, eh, yo quiero que os quedéis con la idea general. Tampoco, hombre, algún comando y algún atajo de de bas y demás os puede

**[1:41:40]** servir, eso estoy seguro. Intento que intento exponer siempre que lo veo adecuado a alguno. Vale, gracias, Gabriel. Intento hacerlo lo mejor posible. No sabéis lo complejo que es escribir y hablar a la vez y además de que yo no escribo demasiado rápido, que es una asignatura que tengo

**[1:41:57]** pendiente, em eh pues cuesta cuesta. A veces se me cruzan las instrucciones con lo que quiero decir. Sí, el uso de http code. Ahora hacemos un ejemplo, Dani, que se me ha ido la cámara. Vale, ahora hacemos un ejemplo, ¿vale? Cuando tenga consola lo vemos. Vayan aparecido directorio, proyectos y ahí sigue

**[1:42:25]** trabajando. Vale, genial, Javier. Me parece genial que podáis seguirme porque al principio tenía dudas de este laboratorio si se complicaba demasiado. Pues ojo, igual no es para todos los públicos y hay gente que lo que no quiero es que nadie se desespere ni nada, ¿eh? O sea, yo esto es fruto de

**[1:42:47]** practicar mucho, interesarme mucho por Bas, que ya sabéis que hago mucho contenido para bas porque últimamente le he dado muchísima caña. Quería aprenderlo bien ya desde el de de una vez por todas y y quiero y y quiero enseñaros que también se pueden hacer cosas con un lenguaje tan básico, ¿no?

**[1:43:12]** Genial, Gabriel. Hm. No te dedicas a a ciber ni a nada técnico. Vale, gracias a todos por los mensajes positivos. Ya. Eh, si alguien se pensaba que hoy íbamos a estar aquí con un palillo recomendando distribuciones, se ha llevado una decepción, la verdad. Los vídeos de TikTok no tienen nada que ver.

**[1:43:40]** Vale, vamos a ver. que va a llegar ya al punto en el que va a sacar el siguiente directorio. ¿Veis? En la oposición 11,889 del diccionario ha dado positivo con un dep test, ¿vale? Que es ahora vamos a comprobar qué hay ahí. De hecho, no hay nada más, ¿vale? Así que lo voy a parar.

**[1:44:00]** Pero otro detalle que no he comentado es que estamos haciendo el facing en la raíz del web server, ¿vale? Hay más directorios hacia dentro, o sea, se puede complicar mucho. Y hacer un script en bas que haga todo esto y bien tiene tela, o sea, es material de de

**[1:44:17]** primera. Vale, yo lo he hecho sencillo porque no quiero complicarlo ya mucho más de lo complicado que ya está. Vale, sí se va a poder ver el resubido, ¿eh? Lo lo dejamos resubido en mi cuenta y lo podéis ver cuando queráis. Básico. [carraspeo] SH. Bueno, no os preocupéis que va a estar

**[1:44:40]** resubido si alguien lo quiere volver a ver, si no estamos en la comunidad y a mí no me importa explicaros lo que me pidáis. El tema de paralización es interesante. En BAS existe la expresión Ampersan que te manda un proceso al background. Proceso puede ser un comando o un

**[1:44:56]** script. Al mandarlo al background ahí queda hasta que termina. Vale, podemos verlo quizás en otro directo para que no se nos alargue demasiado. O si te ves el Living of the Land 1, que está por ahí enlazado en la descripción, el escaneador de puertos que hicimos sí hacía algo de paralelización y de hecho

**[1:45:12]** comprobamos que lo hacía un poco más rápido también ese escáner. Saludos desde México, un abrazo. La gente de México sois sois todos muy buena gente. Me encanta. Sí, exacto. FG, FG BG. Eso si lo hacemos en la propia consola, lo enviamos al background y lo traemos del background.

**[1:45:40]** Es correcto, Rubén. Muchas gracias, Dios. Me alegro que te resulte útil el contenido. Hack en años 80 totalmente. De hecho, se podía haber llamado así el directo en español. Hakil. Volvemos a los años 80 y lo hacemos todo a manubrio. Se puede hacer multitask en la propia terminal. Sí, hay maneras de hacerlo y

**[1:46:13]** hay comandos que te lo permiten más o menos. Es un es un extra. Para eso igual habría que dedicarle un vídeo o otro directo. Vale. Bueno, chicos, voy a seguir para que no se nos alargue mucho. Ya hemos detectado que hay un dep test aquí. Simplemente si hacemos un w RWAW de dep test,

**[1:46:33]** fijaros, nos devuelve un pass. Shadow Deb 2026. Y ahora simplemente pues si hacemos un CUR. A ver, voy a irme para atrás hasta aquí y vamos a utilizar de los dos usuarios, vamos a utilizar el que nos queda, que es el debobs. Y podéis apostar que es la contraseña

**[1:46:55]** adecuada. Voy a borrar a Elena. Ahí está. Buen trabajo. Login correcto. Flag. La segunda flag. Y para la tercera flag, que ya es muy sencillo, es simplemente matizar un detalle. La tercera flag es la de administrador, evidentemente tenemos un detalle en esta URL. Vamos a verlo. W RAW e nos vamos a era en

**[1:47:22]** seguridad, ¿vale? Igual os disteis cuenta antes, no os pude leer porque no teníamos el chat el chat activo, pero aquí hay algo que llama la atención, que es esto. Y esto no está en nuestro diccionario, ¿vale? ¿Por qué? Porque no lo tratamos. de la forma adecuada. No tuvimos en

**[1:47:39]** consideración esto, que es un comentario en HTML que empiezan así. A ver, perdonar porque se transforma el glifo. La fuente que tengo aquí es fira code, que la tendréis también los que usáis Cali y te transforma los glifos en la propia terminal de uno a otro, ¿vale? Quedan chulos, pero aquí me está

**[1:47:55]** molestando un poco. Es apertura de HTML, admiración GU- GU- y lo que hay en medio es un comentario y al final se cierra con guion guion y cierre de HTML. Vale, esto no lo hemos tenido en cuenta. En nuestro diccionario ese que hicimos antes, no está. Eh, de hecho, la

**[1:48:12]** instrucción que utilizamos, si no recuerdo mal, era algo tal que tal que así. La tengo por aquí para no ir muy atrás. Bueno, lo hicimos en nuestro crawler. La tenemos por aquí. Es esta de aquí, ¿no? Esa no, perdonar. Esta tampoco. ¿Cuál era esta? No, ya no me acuerdo. Creo que era esta. Sí,

**[1:48:42]** era esta. Vale, la voy a copiar. O tiramos para atrás y punto. Doble RAW. A ver, esta es, ¿verdad? Si hacemos esto en el index, pero vamos a hacerlo en seguridad y vamos a ver que no lo ha pillado. ¿Veis? ¿Veis que no la ha no la no la ha

**[1:49:12]** pillado porque no la hemos procesado? Es simplemente eso. Si hubiera estado en el diccionario, pues la hubiéramos visto. 23 ST.Madrid. Además, parecía una especie de dirección ahí en la típica página de contactos o lo que fuera y no la tenemos en el diccionario y por eso no ha saltado.

**[1:49:31]** ¿Cómo lo solucionaríamos? Pues si os fijáis, las tuberías vienen bien. Si quitamos el esa tubería sigue sin salirnos. Si quitamos esta sí que nos sale. Entonces, nos falta un paso intermedio. Ahí voy a dejarla entera. Y aquí le vamos a decir que nos considere los eh los comentarios.

**[1:49:54]** Es un paso extra que no hicimos pues por descuido o por parte del ejercicio. Y lo que le vamos a decir es que básicamente nos los incluya, es decir, que sustituya ese comentario por la nada de forma global. ¿Vale? Ahí ya estaría apareciendo, pero no queremos que tenga

**[1:50:10]** el otro resto del comentario por detrás. Y bueno, no os lo he dicho, pero aquí con un punto y coma se puede indicar al set todas las sentencias, pero bueno, con tuberías creo que se ve mejor. Hacemos así, tititi para allá y sustituimos por la nada y de forma

**[1:50:27]** global, ¿vale? Ahí lo tendríamos. Así hubiéramos hecho el diccionario completo y esta contraseña, porque es la contraseña de admin, hubiera saltado en cuando hicimos las comprobaciones con los tres usuarios a la vez. ¿Vale? Y ahora vamos a hacerlo. Ya vamos a terminar utilizando el cool, esto es out. Vamos a poner la contraseña que

**[1:50:48]** hemos obtenido esta de aquí y vamos a poner el usuario adminchorp.net. Vaya, ahora vale. Y ahí tendríamos la última flag flaging off the admin flag. Conclusión, cuando hacemos un par sin apelo estamos perdiéndonos mucha información que puede no estar recabando ese comando set. no es infalible, hay muchísima casuística y en este caso es

**[1:51:19]** una URL, digamos, un servidor muy sencillo, muy sencillo, extremadamente sencillo, pero bueno, ya habéis visto que incluso navegando hubiéramos obtenido todas las contraseñas y demás, pero me interesaba verlo dentro de lo complejo que es, utilizando bas y viendo cómo podíamos hacer acciones que normalmente hace un penester alguien

**[1:51:40]** dedicado a seguridad ofensiva en un laboratorio, en este caso, pues obtener el obtener acceso encontrar contraseñas, hacer fing, fusing, fasing, no sé cómo lo decís vosotros, f y y y lo que hemos visto, un crowling, una creación de diccionario, es decir, son técnicas que realmente se utilizan en en la vida real para hacer,

**[1:52:01]** solo que utilizamos herramientas, no utilizamos bas a pelo como hemos hecho en este directo, ¿vale? Por eso el extra de complejidad. Y hasta aquí yo diría que estamos por mi parte, a ver que os leo un poco, pongo mi la cámara. Ah, a ver. Uy, qué de cosas habéis

**[1:52:18]** dicho. Hm. Nano o pinar en la terminal. Me gustan los dos, eh, lo que pasa es que Nano quizás es un poco más amable Hogar 1200. Eh, creo que eh, perdón que me he equivocado. Eh, no, no sé dónde estaba el comentario del BIM. Bueno, utilizo utilizo los dos

**[1:52:43]** normalmente. Tampoco hay que con el que estés cómodo. Hay mucho rollo con si no utilizas BIM, no eres experto. A mí me parece una tontería, eh, eso con el que estés tú cómodo, con el que mejor te apañes y el que mejor te sirva. Es verdad que uno tiene más posibilidades

**[1:52:56]** que otro, pero la curva de aprendizaje es distinta. A ver más cosas por aquí. Nada, gracias a vosotros. Eh, eh, eh, eh, si me voy a ver el resubido. Vale, genial. Jolín, que me comparéis aquí con Sabitar ya tiene tela, ni de coña. O sea, el nivel que tiene Savi es indiscutible y

**[1:53:21]** todo lo que ha hecho por la comunidad ciber. Eh, ahora explicamos lo del HTTP, ¿vale? que no me he olvidado. Eh, sí, el tema de utilizar la IA para scripting, yo la he utilizado. Eh, para las cosas sencillas te las hace bien, pero luego cuando las pruebas te das cuenta de que

**[1:53:40]** hay pequeños detalles que no están, digamos, acuñados a lo que tú quieres hacer. Si es algo muy sencillo, el script te lo suele hacer bien, pero también fallan. De hecho, tengo pensado hacer un vídeo concreto utilizando IA para para ver hasta dónde es capaz de llegar sin darte problemas. Además, una

**[1:53:57]** cosa que hacen las IAS es preguntarte por feedback. Es decir, te cogen y te dicen, "Ah, ¿qué tal te ha ido el comando? Bien, oye, esto falla. Ah, perdona, pues prueba esta otra cosa. Eh, esto falla también. Ah, pues prueba otra vez esta otra cosa. Y así está te está

**[1:54:10]** utilizando de prueba hasta que se da cuenta de lo que es. Vale, pero sí tengo pensado hacer un vídeo eh de bas y qué ventajas tiene saberlo. Al final se puede aplicar casi a cualquier lenguaje de programación con respecto a la IA. A ver, passing, sí. Gracias RH3 por el mensaje. Gracias a ti

**[1:54:47]** por ese mensaje y gracias a todos por compartir la tarde de hoy y espero que hayáis aprendido algo, ¿vale? Si no tenéis las comunidades por aquí debajo, lo que decía Pantasec, hemos abierto o vamos a abrir una comunidad en WhatsApp, la tenemos ya abierta. si queréis uniros, si no en el Discord también

**[1:55:07]** tenemos bastante gente y y bueno, empezaremos a mover alguna cosilla más, ¿vale? Que hasta ahora hemos estado con con bastante trabajo en determinadas cosas. Genial que hayáis aprendido. Ese es el objetivo, la verdad. Todo el sistema siguiendo las correcciones de CH GPT Links. Claro, claro. Es que hay que tener mucho

**[1:55:27]** cuidado con la IA. Lo de copiarse un script con Icholón, lanzarlo. Buf. RM- RF. Gracias Navarrooms por los mensajes. Zorrouni. Gracias. Me encanta que me digáis que me explico bien, eh, porque la verdad es que eh bueno, pues es una de las preocupaciones que al final explicar bien y escribir comandos a la vez se

**[1:55:58]** hace difícil. A veces me omito cosas. La última cosa, vamos a ver. Lo que nos preguntaba alguien del chat, perdonad, no recuerdo el nombre, era el tema del http. A ver, que estaba por aquí. Si lo encuentro. A ver, vamos a ver dónde estaba. Lo tengo por aquí.

**[1:56:25]** Vale, cuando hacemos un cool, vamos a hacerlo así sin más. Vaya, por Dios. Aquí tampoco. A ver, Panta, ¿estás por ahí? Que no te oigo. Vale. Eh, la duda que preguntó alguien, cuando hacemos un W de HTP code, vamos a hacer, por ejemplo, una petición a la URL,

**[1:56:52]** ¿eh? Vale, me está haciendo eso. Yo lo que quiero, A ver si esto es correcto. Ah, ¿qué es? ¿Qué es este L, hombre? Esto de aquí fuera menos I. Vale, aquí estás viendo el 200. Okay. Esto es lo que en teoría me debería dar aquí. Vale, lo que no sé

**[1:57:17]** si lo he hecho bien, ahora que lo veo. Eh eh antes funcionó, con lo cual debería estar funcionando. Ah, ya sé por qué. Perdón, que son muchas cosas. A ver, eh, - w sin menos I - W, que no sé por qué no está. Vale, pero debería salir la debería salir el

**[1:57:35]** código, tal cual. Ah, sale aquí. Fijaros. Perdonar la falta de ahora, perdón, os lo explico mejor. Ya vale. Cuando hacemos esto, le estamos diciendo a Curl que me devuelva el HTTP code solamente. Vale, aquí me está devolviendo toda la salida, pero a mí solo me interesa el HTTP code, que es lo

**[1:57:58]** último de aquí, este 200. Vale. Eh, hay forma de decirle que solo me devuelva el http code y ahora mismo no recuerdo cuál es. Menos i, está claro, pero yo lo querría limpio de Será I mayúscula, me suena. A ver, no, de hecho me devuelve un 501. Vale,

**[1:58:21]** bueno, el resultado es que diciéndole con Curl esto, realmente lo que estoy obteniendo es solamente el HTTP code, ¿vale? que es lo que me interesa. Pero es cierto que no está funcionando. Aún así no funcionó bien en el script. Es curioso. A ver. Vale, voy a buscar. Eh, podría buscarlo en el

**[1:58:51]** MAN. Si sabéis utilizar man es bastante útil, muy extenso. Si utilizamos el slash y ponemos menos W, debería darme información. Lo que pasa es que el manual de Curl es inmenso. Venos menos W para dar formato. Control N creo que era, ¿no? Bueno, ahora no me acuerdo. Lo voy a buscar más

**[1:59:23]** rápido en internet. Vale, outra el código de estado. Sí, yo creo que está bien, ¿eh? Lo he hecho bien. A ver si le quito todo. Vale, lo que yo querría es que no sé por qué no me lo está haciendo, vale, pero no quiero la respuesta del servidor,

**[1:59:43]** solamente quiero el HTTP code y no me lo está quitando. Ah, ya decía yo que me faltaba algo. Creo que es - o para derivar a la salida estándar, a la salida de perdón, la salida a dev nul, correcto. Y hay que pasarle el - por delante. Esta es la instrucción

**[2:00:09]** correcta, ¿vale? Perdón, menos I, no, menos s de silencioso. Pues tampoco es muy silencioso. Bueno, hay forma de obtener exclusivamente la lo que es el status code, el número, tal cual para que te sirva para otra cosa, para una comprobación, por ejemplo. Y aquí lo estaba viendo, pero no está

**[2:00:30]** terminando de hacerlo. Vale, quizás que ya estoy algo algo cansadillo de tanto terminal, pero mirar, ahí está, ahí lo está obteniendo. Esta es, veis que está sacándome el 200. Si se lo hago a una URL que no existe, pues me da un 404. Vale, esta es la forma. Y - W tiene más

**[2:00:49]** que esto, o sea, esto es solamente un parámetro. Hay más cosas dentro de un request, más bien de un response de un servidor que podemos capturar y obtener de forma un, o sea, úníca, única. ¿Vale? Mm. Vale, a ver qué más decís. Sí, el tanto por cento sintaxis de Curl.

**[2:01:12]** Correcto. Esto es así porque lo han definido así. Eh, sí, Lucas, estoy por hacerlo así ya y borrar esta máquina porque ahora mismo, bueno, de hecho, si no preguntáis nada más que os pueda responder con ella, lo que voy a hacer es salir, hacer un backrant men f destroy, creo que es,

**[2:01:30]** y las dos máquinas fuera. E esta la podéis instalar. Lo hicimos al principio del directo. Si estala muy fácil lo tenéis en las instrucciones del git. Es utilizar Backrant y tenéis que tener Virtual Box, lo único y ya lo hace todo él. Lo levanta. Podéis acceder por SSH,

**[2:01:45]** jugáis, lo destrozáis, lo que queráis y después con un backgrant men f Destroy desaparecen las máquinas. No ocupan mucho de todas formas porque están muy optimizadas. No lo he dicho, son dos de Devian. de net inst con nada super compactados como habéis visto. Vale gente y por mi parte yo creo que

**[2:02:04]** nada más. Panta, no sé si quieres comentar alguna cosa. Yo h muy satisfecho y la verdad eh disculpar el problema del chat. Me hubiera gustado que estuvierais desde el principio, pero no ha sido posible. Bueno, la próxima vez lo haremos mejor. Esto es cuestión de ir mejorando y a mí

**[2:02:22]** me tenéis por las comunidades, que yo estoy todo el día por aquí con cosillas, ¿vale? Eh, sí. Vale, nada, eso, chavales, eh, espero que os haya servido. O sea, la idea de este directo era empezar a a divulgar juntos también en directo y y compartir. Y nada, por mi parte tengo pensado, ya

**[2:02:44]** hay una entrevista en mi canal con con Sectuón, que podéis ir a verla también, que la hicimos hace un año y he estado pensando que después de este directo, cómo ves hacer una entrevista en directo aquí con la gente preguntando y y bueno, sacando temas que que puedan interesar a

**[2:03:02]** la gente, ¿no? No, no, o sea, no te voy a no te voy a preguntar nada raro. Vale. Okay. Pues nada, pues quedamos en eso. Eso. de la comunidad podréis votar y hacerle las preguntas para hacer un formulario y nada, desearos buen domingo de lo que quede y a empezar la semana con buen

**[2:03:45]** pie. Igual, muchas gracias a todos, me despido. Algún vídeo más habrá por TikTok si os queréis reír, si no los estoy resubiendo a YouTube también. Y nada más, seguiré haciendo algún vídeo por ahí que os guste y para ver de vuestro feedback, yo creo que extraeremos información ya para otro

**[2:04:03]** próximo directo. Si queréis, si este os resulta interesante, es el número dos, podríamos hacer un número tres, dependiendo un poco de lo que queráis, lo hablamos en la comunidad y por mi parte cerramos. Muchas gracias. M.

