---
type: raw-transcript
title: "I detonate a suspicious binary in a native Linux container"
youtube_id: AzzxC6Lpiw8
url: https://www.youtube.com/watch?v=AzzxC6Lpiw8
slug: i-detonate-a-suspicious-binary-in-a-native-linux-container
published: "2026-07-07"
duration: "15:46"
fetched_at: 2026-08-07
immutable: true
---

## Transcript

**[0:00:00]** Esto es un binario creado con malas intenciones y hoy vamos a ejecutarlo en este sistema para ver cómo se comporta. Para hacerlo de forma segura se podría pensar en levantar un contenedor, Docker o Pozman o una máquina virtual. Pero hoy vamos a ir a contracorriente. Vamos a enjaularlo usando únicamente

**[0:00:15]** herramientas nativas del sistema directamente desde nuestra cel y sin instalar absolutamente nada. Esta será la jaula que mantenga a la bestia raya. Vamos a entender algunos mecanismos de bajo nivel de Linux para crear una ilusión avanzada. El binario creerá que puede tomar el control del sistema mientras nosotros controlamos qué puede

**[0:00:31]** usar y qué no desde el exterior. Ojo, porque no todo es coser y cantar. Existen límites y peligros reales de seguridad si intentas hacer esto más allá de plantearlo como un simple experimento. ¿Quieres saber cuál es? Vamos a ello. Ponte por un momento en la piel de este En el momento en el

**[0:00:48]** que es ejecutado y cargado en memoria, usará los recursos del sistema para lograr su cometido. Intentará llamar a funciones, usar librerías dinámicas si puede. Comprobará otros procesos en ejecución. Buscará ficheros en el sistema de archivos. Empleará la red para comunicarse con el exterior. ¿Cómo hace todo eso? Pues se lo pide al

**[0:01:04]** kernel. Recuerda que al ser un binario, es decir, un programa compilado, para nuestro caso, independiente del lenguaje de programación empleado, las instrucciones se traducen en llamadas al sistema que fluyen hacia el kernel. ¿Por qué necesitamos aislar al de nuestro sistema principal? Bueno, pues el objetivo es doble. Primero, hacer

**[0:01:19]** creer al binario una vez que se ejecute que está en un entorno Linux real. Así entenderemos su actividad real y segundo y evidente garantizar mi seguridad como anfitrión a mi máquina personal. Pasos para conseguirlo. Primero creamos la jaula física, un directorio controlado en nuestro sistema anfitrión. Necesitaremos aislar el kernel anfitrión

**[0:01:37]** del que utilizará la jaula. Creamos así una especie de dimensión paralela independiente entre ambas partes y pondremos límites al consumo de recursos del proceso malicioso, consumo de CPU, de memoria, etcétera. Vamos a ver cómo se hace esto, ¿vale? Vamos a llevar el binario malicioso a un espacio concreto

**[0:01:53]** de nuestro sistema de ficheros. Creamos en nuestro directorio temporal el subdirectorio jaula y en un paso posterior vamos a indicarle que TMP jaula va a ser la raíz del sistema ficticio. Para eso utilizaremos el comando ch root, pero todo a su tiempo. Podríamos llevarnos este binario malicioso a este directorio que carece

**[0:02:10]** de estructura de ningún tipo, aislarlo y luego detonarlo, ejecutarlo ahí dentro y esperar que funcione. Ten en cuenta que para él la raíz del sistema sería un directorio vacío. El binario, depende de cómo esté compilado, puede necesitar más o menos recursos. Por ejemplo, las librerías compartidas en nuestro

**[0:02:27]** directorio LIB, que son librerías compartidas o ser objects. O necesitaría información de los directorios comunes como etc o home. Para este vídeo, este binario es un compilado estático, es decir, contiene todo lo necesario para ejecutarse de forma independiente. Es un autocenido y por ello es más pesado, casi 1 MB. Si fuera dinámico,

**[0:02:48]** necesitaría librerías del sistema operativo los pun seo. Si ejecutáramos el comando LDD sobre este binario, pues veríamos un listado de las librerías dinámicas que necesita. Pero en este caso ya estamos viendo que no es un ejecutable dinámico, es decir, es autoconenido. Pero de todas formas, como quiero enseñaros el directorio o el

**[0:03:05]** entorno en el que se ejecutaría este binario malicioso, vamos a crear un entorno cuasi real. Vamos a utilizar un sistema Linux totalmente minimalista. Voy a descargar una imagen de Alpine Linux. Es una especie de ruta FS que es simplemente una caja de herramientas prefabricada. Es en sí una carpeta que

**[0:03:24]** ya viene con una CEL, una BIN SH, un LS, un CP, comandos mínimos que ocupan solo 5 megas. Quizás te suen la caja de herramientas Bushibx. Eliminamos esto por aquí. Ahora mismo, según ls de este directorio, pues veis que nuestra jaula tiene forma de Linux, tiene esos directorios de la raíz típicos, home,

**[0:03:42]** LI, OPT, proc, y son los que vamos a utilizar para dar la sensación de que estamos en un Linux real. Y ya por último, vamos a copiarnos este Piloat que tengo en el escritorio a dentro de nuestra jaula temporal, jaula y dentro de nuestro directorio temporal dentro de

**[0:03:56]** la jaula vamos a ir entrando en la jaula donde vamos a detonar el binario, pero hay que hacerlo de la forma correcta. Ahora mismo en mi sistema todos los procesos ven el sistema de ficheros, la red, ven los mismos usuarios, los mismos procesos vecinos. Para que el binario no

**[0:04:10]** tenga visibilidad del sistema anfitrión, tenemos que pedirle al kernel que cree una dimensión paralela donde las reglas de visibilidad cambien. Esta dimensión paralela en el kernel se conoce como un namespace o espacio de nombres. El kernel puede dividir y aislar los recursos globales del sistema y permitir que un proceso utilice instancias

**[0:04:26]** independientes de dichos recursos. Es separar los dos mundos. ¿Vale? El comando que estamos buscando aquí es el comando Anser, que está habilitado en la línea de comandos para lanzar la homónima del kernel, que también se llama Anser, y su trabajo es crear nuevos espacios de nombres. Antes de

**[0:04:41]** nada, vamos a hacer un eco de dólar dólar variable especial de bas que me va a dar el PID de nuestra cel, la que veis en pantalla. Lo vamos a reservar para más tarde. Vamos a ejecutar Anser, pero tener en cuenta que hay que pasarle una serie de parámetros y además el comando

**[0:04:55]** final que vamos a ejecutar, que va a ser un ch root con toda esta modificación previa. Ejecutamos sudoer y ahora hay que pasarle los flags, aquello que vamos a realmente limitar. El primero es mount. Esto evita que cualquier cosa que montemos o desmontemos dentro de esta jaula, como por ejemplo el directorio

**[0:05:13]** proc, que tendremos que montarlo, afecte al sistema anfitrión. El siguiente es UTS, es el que permite cambiar el host name dentro del contenedor sin cambiar el nombre de tu máquina real. El siguiente menos IPC es el espacio de nombres que se utiliza para intercomunicación de procesos. Entonces va a evitar que el proceso malicioso

**[0:05:31]** utilice memoria compartida o colas de mensajes del sistema pueda comunicarse con procesos reales del host. El siguiente es net, que crea una pila de red completamente nueva y inicialmente solo va a tener la interfaz loop y va a estar desactivada. El siguiente es Pid y Fork. Estos dos son vitales porque crean

**[0:05:49]** un árbol de procesos totalmente nuevo y necesita este fork para que Anser lo divida y coloque un nuevo proceso en el namespace, correcto. Y ahora finalmente nuestro comando ch root para movernos a esta jaula. CH root tmp jaula y le indicamos el comando que vamos a ejecutar dentro de esa jaula, ¿no? En

**[0:06:07]** este caso va a ser una cell y va a ser bin sh. ¿De acuerdo? Y ahí veis que estamos en una sel. Puedo hacer un LS del directorio RAID. Vemos los directorios básicos que ya vimos antes, root. Vemos un pso corriendo. Y si miramos la red vemos que

**[0:06:25]** tampoco existe nada. De hecho, la red está totalmente caída. Aquí no hay absolutamente nada. Para dejar esto correcto, tenemos que hacer un par de pasos más dentro de esta jaula. Ya sabes que el directorio proc no es un directorio físico en tu sistema de ficheros de tu disco. Es el espejo

**[0:06:39]** virtual que hay del kernel al espacio de usuario. Como vimos antes, nuestra jaula está totalmente vacía y vamos a hacer un montado de este directorio tipo proc, del directorio proc en proc. Como estoy bajo los efectos de un anser dentro de esta jaula, píntame exclusivamente los procesos que me pertenecen a mí como

**[0:06:57]** espacio aislado del original. Ahora, si hacemos un PS, pues vamos a ver que existen algunas cosas más. Si hacemos un host name, vemos que hemos heredado el nombre de la máquina anfitrión. En este caso es un Pop OS y es ideal que lo cambiemos a cualquier otro valor para

**[0:07:12]** que un proceso malicioso no pueda hacer uso de ello. Si el binario tiene la instrucción de modificar el host name del sistema comprometido para desconfigurar los servicios de red o para dejar una firma del atacante, este intentará sobrescribir el nombre del sistema. Gracias al namespace UTS, el ejecutará su comando con éxito. Creerá

**[0:07:32]** que ha renombrado el servidor, pero tu máquina anfitrión real mantendrá su nombre intacto a salvo de modificaciones. Si los namespaces son los muros de la celda, controlan lo que el binario puede ver, los C groups o control groups son los grilletes físicos, controlan lo que el binario puede consumir. Control Groups es una

**[0:07:50]** característica nativa de il kernel de Linux que permite agrupar procesos y asignarles límites estrictos de recursos de hardware. Sin C groupS, el proceso malintencionado podría ejecutar un bucle infinito, podría devorar el 100% de tu procesador, calentar tu máquina o congelar el entorno de escritorio anfitrión. Vale, voy a dividir la

**[0:08:07]** pantalla en dos. Arriba tenemos nuestra jaula y abajo tenemos el entorno host, el entorno original o anfitrión. Y para realizar los C groups correctamente, tengo que hacer directamente un comando MKDR. Tengo que crear un directorio en sis file system C group Groups y lo voy a llamar jaula binario. Vemos que

**[0:08:26]** automáticamente nuestro sistema ha creado toda esta estructura. Dentro de este CG group prox le vamos a indicar el PID de los procesos que queremos que adopten esta nueva limitación. Nos permiten definir los topes tanto de CPU como de memoria para los procesos que adopten este esquema. Y ahora

**[0:08:42]** directamente vamos a poner límites. Ahora estoy definiendo que para nuestra jaula binario de este grupo solamente podrá utilizar 10 milsegundos por cada ciclo de 100 milisegundos. Es decir, que el rendimiento va a ir al 10%, no va a poder subir de ello. Lo mismo en este caso con la memoria máxima, 50 MB. Esto

**[0:08:59]** quiere decir que nuestro proceso malicioso cuando se ejecute teniendo estas limitaciones, pues si se pasa de los 50 meg de RAM por cualquier razón, nuestro asesino de procesos, el OM Killer, lo va a matar, va a matar el proceso dentro de esa jaula inmediatamente. También podemos indicarle que el número de procesos

**[0:09:14]** máximos que puede crear cualquier proceso que pertenezca a esta política va a ser de 10 o el número arbitrario que queramos. Con esto limitamos que un proceso malicioso cree multitud de procesos saturando el consumo de CPU. ¿Vale? Y ahora que ya tenemos la política definida de lo que va a ser

**[0:09:30]** nuestro contenedor y las limitaciones por hardware que le hemos dado, tenemos que asignar el proceso correcto a este jaula binario. Esa más todos los procesos hijos van a heredar las mismas políticas limitantes que hemos establecido. Entonces, como tengo que asignárselo a ese fichero virtual que vimos antes, hacemos lo mismo. Punto

**[0:09:48]** prox. Y hasta aquí habremos cumplido con los tres pasos iniciales. Bueno, he abierto varias ventanas para monitorizar lo que va a ocurrir antes de ejecutar este binario malicioso. Arriba a la izquierda, en esta ventana, es una ejecución del comando System D CGT. Y si está intentando reventar la CPU o irse

**[0:10:07]** de memoria, lo veremos aquí. En esta segunda ventana he ejecutado un watch de cada 0,5 segundos el estado de la CPU, CPU stat. Aquí muestra estadísticas de rendimiento y nos vamos a fijar en dos en concreto. Este de aquí que indicará el número de veces que el kernel ha

**[0:10:22]** tenido que congelar el proceso malicioso por pasarse de la raya. Y este otro de aquí que es el tiempo total en microsegundos que el kernel ha mantenido castigado a ese proceso. A mi derecha tenemos la jaula y mi sistema anfitrión y vamos a ejecutar ya directamente el binario. Ejecutarlo como root no es

**[0:10:38]** buena idea, ni siquiera en un contenedor que estemos controlando. Entonces, al ejecutarse como un usuario de menos privilegios, las posibilidades de que este binario si ejecutara algún tipo de secuencia para intentar escaparse, pues se reduzcan bastante. Entonces vamos a hacer una ejecución con nobody en una sel de tipo sh y le pasamos el comando

**[0:10:57]** que ejecutará el proceso. Bueno, pues vamos a ejecutar, ¿vale? Ahí estamos viendo que ya varían los valores. Estamos viendo el proceso jaula binario. Está consumiendo casi un 10% de CPU que varían aquí estos valores. Voy a limitar por payload. Vemos que aquí se está ejecutando el proceso y vemos que han

**[0:11:15]** variado los valores. Está claro que algo está haciendo con la CPU y está intentando consumir los recursos del sistema. 768 veces que el kernel ha tenido que congelar este proceso y todos estos microsegundos que el kernel ha mantenido a raya este proceso. Bueno, este binario ha sido compilado por mí en

**[0:11:30]** mi máquina y tengo el código, el lenguaje C, que lo estáis viendo aquí. No me creerás tan loco de descargarme un binario sospechoso de internet que sea un ejecutable real y lanzarlo directamente en mi máquina personal, porque eso no suele salir nada bien. Entonces, aunque está diseñado en parte

**[0:11:46]** para que sea inofensivo, sigue el comportamiento a bajo nivel de amenazas reales. Lo primero que se ve aquí arriba en la función main es una alarma de 60 segundos. Así nos aseguramos de no congelar el sistema anfitrión. Tener en cuenta que a la vez que estoy haciendo esto, estoy grabando también el vídeo,

**[0:12:01]** con lo cual pues sería un desastre. En el primer bloque lo que está haciendo es abrir un socket de red nativo hacia una IP externa por el puerto 80. Esto simula una especie de fase de exfiltración de datos, ¿no? Como vimos antes, aquí el intento de esfiltrar los datos había

**[0:12:15]** sido falso. La red estaba aislada y nos lo ha rechazado por time out. En el segundo bloque, este payload lo que intenta es hacer una escritura o una persistencia. Intenta escribir un archivo falso en la ruta etc shadowbackup.dat. En nuestra jaula, pues vemos que el sistema lo ha frenado, el

**[0:12:30]** sistema de archivos está protegido, lo vemos aquí. Y finalmente el ataque de consumo de recursos, un CPU3 que vemos que la definición de la función está más arriba. Aquí ejecuta un bucle while y durante 50 segundos o menos, hasta que salte la alarma está ejecutando esta instrucción de aquí. Esto es una

**[0:12:48]** instrucción en ensamblador puro, con lo cual con esta instrucción va a obligar a que la CPU se ponga al 100%, pero hemos visto que estaba limitada a aproximadamente un 10% de uso. Esta jaula de bas segura al 100%. Para experimentar con nuestro código, sí. Pero si esto fuera un binario

**[0:13:04]** malintencionado, digamos, del mundo real, la respuesta es no. ¿Cuáles son los principales problemas que hacen que esta jaula no sea 100% fiable? El primero es que compartimos el mismo kernel. Esta es la diferencia fundamental entre un contenedor, como es nuestro caso, y una máquina virtual, tipo uno o tipo dos. Esta jaula no tiene

**[0:13:21]** un sistema operativo propio, le habla directamente al kernel de mi máquina anfitriona real. El puede incluir un exploy de elevación de privilegios enfocado en un day o un parche de mikernel no aplicado que le otorgue privilegios globales y tomar control del anfitrión. Segundo, no estamos filtrando las llamadas al sistema conhec. Docker o

**[0:13:39]** Podman no se limitan a usar Anser y CH root. Aplican una capa crucial llamada SEC Comp secure comput mode. El usuario dentro de tu entorno puede invocar prácticamente cualquier llamada al sistema sis call que el kernel permita a un usuario no privilegiado y son más de 300. El puede utilizar llamadas

**[0:13:56]** complejas o raras para interactuar con sus sistemas del kernel, buscando inestabilidad o intentar inyectar código en procesos adyacentes. El tercero son fugas de descriptores de archivos. Al hacer el ch root, si la terminalfitriona tenía un descriptor de archivo abierto hacia el sistema de archivos real del host, por ejemplo, un archivo en log, en

**[0:14:13]** barlog o una conexión abierta, este descriptor hereda dentro de la jaula. Un binario malintencionado puede usar ese descriptor como punto de partida para escalar hacia atrás y leer o escribir en tu disco duro real, saltándose el ch root por completo sin necesidad de ser root. Por eso la industria no usa

**[0:14:31]** scripts de bas en producción, usa Docker con políticas de SECOMP, APARMOR o herramientas de aislamiento radical que levantan microvirtual machines con kernels independientes para cada proceso. Los contenedores son aislamiento, no virtualización real. ¿Se puede crear un contenedor nativo solo con herramientas del sistema? Hemos visto que sí. De hecho, nos enseña a

**[0:14:51]** comprender mejor lo que ocurre a bajo nivel en el sistema operativo. Nos acerca los mecanismos que emplean gestores de contenedores como Docker o Pozman. ¿Podemos usarlo para contener un virus? Sí, si sabemos lo que estamos haciendo. El virus real está diseñado por profesionales que conocen las técnicas de aislamiento nativas de Linux

**[0:15:08]** y saben encontrar el resquicio para escapar de cualquier jaula que no aplique las medidas de seguridad completas. De hecho, son bichos tan sofisticados que ponerles una jaula de forma manual y detonarlos es jugarse la máquina anfitriona y posiblemente toda la red a la que esté conectada. Si te ha

**[0:15:23]** gustado esta prueba y te ha ayudado a entender un poco mejor tu sistema operativo Linux, déjate un buen like, suscríbete para no perderte más contenido de este tipo y déjame en los comentarios, ¿alguna vez se te ocurrió usar la jaula nativa que hemos visto en este vídeo? Quizás para otro propósito

**[0:15:37]** que no fuera jugar con un virus. Os leo. Como siempre, un placer traeros más contenido. Tened cuidado ahí fuera. Nos vemos en el próximo vídeo.

