---
type: raw-transcript
title: "What the /proc directory hides in Linux (and why you should know)"
youtube_id: XvTG0V9oOA8
url: https://www.youtube.com/watch?v=XvTG0V9oOA8
slug: what-the-proc-directory-hides-in-linux-and-why-you-should-know
published: "2026-06-03"
duration: "17:19"
fetched_at: 2026-08-07
immutable: true
---

## Transcript

**[0:00:00]** Hay un directorio en tu sistema Linux que contiene una mina de información. Lo más interesante es que en realidad no existe. Es una ilusión, pesa cer bytes y es básicamente una ventana en tiempo real por la que puedes asomarte y ver qué está pensando el cerebro del sistema. Este es el directorio PROC

**[0:00:15]** ubicado en la raíz de tu Linux. Aquí hay mucha información, pero ¿qué se puede hacer realmente con ella? ¿Para qué sirve? ¿Puedo tocarla como usuario o mejor no debo hacerlo? Quédate hasta el final y te prometo que algo nuevo aprendes. Y si prefieres el formato rápido, sin tantos detalles y con cierto

**[0:00:31]** toque de humor, te dejo este vídeo que simula la visita de un usuario de carne y hueso al directorio proc y lo que allí le espera. Vamos a ello. Vale, lo primero de todo, si hacemos un LS de nuestro directorio proc, vemos que hay mucha información, muchos directorios.

**[0:00:46]** Que no cunda el pánico porque hay mucho que rascar aquí. De hecho, vemos que la mayoría de ellos están a cero, no tienen espacio, no ocupan nada. Vamos a ver que todas son de la fecha en la que lo estoy grabando, 1 de junio, es decir, son recientes. Y vemos que hay dos partes

**[0:00:59]** diferenciadas de este directorio. Hay subdirectorios con un número, que es un PID de proceso, que contendrán la información relacionada con un proceso que actualmente se está ejecutando en este sistema. Y luego tenemos archivos y carpetas con texto, digamos, que son métricas y configuración global del sistema. ¿Vale? Así para ir tanteando

**[0:01:18]** vamos a hacer un cut de los directorios más importantes, en este caso de los ficheros más importantes. Estamos viendo el contenido de ese fichero CPU Info. Nos está dando información del procesador de esta máquina, el número de núcleos que tiene, el fabricante, el procesador, un i7 CPU 3,4 GHz y la información por cada core,

**[0:01:40]** además de las flags, es decir, todo aquello que soporta el procesador. ¿De acuerdo? Podemos hacer un cut a mem info, que también es interesante porque nos va a indicar en kiloby pues todo el tipo de memoria que tenemos en este sistema. La memoria total, memoria libre, memoria disponible, la memoria swap sí existe y

**[0:01:59]** probablemente este desglose te suene de algún comando. Si hacemos un free men m, vamos a ver la información que tenemos de memoria exactamente como la hemos visto antes, solo que en un comando. Esto, ¿qué quiere decir? que el comando free se alimenta del directorio proc para ofrecer la información al usuario

**[0:02:15]** de una manera como él quiera, en este caso tabulada. Ahora vamos a analizar los ficheros más importantes relacionados con ambas partes, la parte del sistema y la parte de los procesos. ¿Vale? Otro fichero interesante es version, ¿de acuerdo? Aquí estamos viendo la información del sistema. Te dice la versión exacta del kernel, quién

**[0:02:33]** lo compiló, en este caso son servidores de Popos. ¿Con qué versión del compilador? y que se trata de un kernel SMP que está optimizado para ser bueno ultraresponsivo en escritorio. ¿Vale? Otro fichero interesante es CMD line. Esto es básicamente lo que le dijo el gestor de arranque al sistema cuando

**[0:02:51]** iniciamos el ordenador. Estamos viendo los argumentos exactos que se le pasaron al kernel una vez se lanzó el sistema desde el gestor de arranque. Los vemos por aquí. Y también tenemos file systems, que son todos los tipos de sistemas de ficheros que soportan nuestro ordenador, nuestro kernel. Es decir, son todos los que es

**[0:03:09]** capaz de entender. Vemos algunos típicos y, bueno, algún otro. En proc partitions tenemos, pues, te puedes imaginar, ¿no?, la información sobre las particiones de nuestros discos de este sistema. Se listan los bloques de almacenamiento que se detectan al instante y no hace falta ser root ni utilizar F disc para verlos.

**[0:03:28]** Mayor, minor identifican internamente el dispositivo en el kernel, la columna blocks, pues la capacidad en bytes y la columna name pues el nombre que se le ha dado a esa partición, ¿no? SB, SDA, aquí hay un dispositivo virtual y los dispositivos de compresión de RAM, Z RAM. Es decir, es una foto, una

**[0:03:45]** instantánea de cómo está ahora mismo el esquema de particiones en y que es accesible a todo este sistema. Luego hay herramientas como LSBLK que te muestran esa misma información con un poco más de formateo, ¿no? Pero como veis es la misma información. Podemos ver el fichero UPT y nos

**[0:04:04]** devuelve dos números pelados que son segundos. El primero es el número de segundos total que lleva el sistema encendido y el segundo es el idle time. Es el tiempo en el que los procesadores del sistema han estado sin trabajar o dicho de otro modo en estado de inactividad. Esta es la forma nativa más

**[0:04:21]** eh directa para saber el uptime del sistema. También podemos utilizar el comando upptime y nos va a dar esta misma información. Como veis, nos hace una traducción a algo más humano. Ver los segundos en miles pues tampoco ayuda mucho, pero si los resume en minutos pues es mucho más accesible. Tenemos

**[0:04:39]** otro fichero que es load average, que si has utilizado top o HP alguna vez pues te sonará de verlos allí. Es decir, los tres primeros números son la carga que ha tenido el sistema en el último minuto, en los últimos 5 minutos y en los últimos 15. Aquí me está diciendo

**[0:04:55]** que hay un proceso ejecutándose de forma activa en 1558 heros que existen. Y el último número es el PID del último proceso creado en el sistema, es decir, es el identificador del proceso más reciente que el kernel pues acaba de lanzar. Entonces es una forma muy rápida y nativa de ver si una máquina pues está

**[0:05:12]** sufriendo una carga excesiva o en qué estado está en este momento. Si hacemos cut de swaps, bueno, pues aquí estamos viendo si de alguna forma se está utilizando el espacio swap de la máquina. Aquí se ven qué particiones o qué archivos están utilizando de forma intensiva. Tenemos una partición DM0,

**[0:05:29]** que es el estilo clásico de definir un espacio swap en el sistema o en el disco en este caso. Y veis que está configurado con la prioridad baja, pero aquí lo interesante es este dep RAM 0. Es un bloque de RAM reservado en el que está comprimiendo información y la está

**[0:05:44]** utilizando como un espacio intercambio. Al ser RAM, pues es un espacio ultra rápido, es un pequeño truco, es comprimir lo que no usas en memoria para poder utilizarlo después. y es mucho más rápida que un acceso a un disco. Tenemos modules que, bueno, si quieres ver qué módulos están cargados en tu kernel,

**[0:06:01]** este es el listado definitivo. Aquí los vemos, un listado de los mismos. Claro que si ejecutamos el comando ls mod, pues estamos leyendo lo mismo, solo que en un formato más tabular es adaptado al usuario final. Y tenemos interrupts. A ver, lo voy a poner un poquito más

**[0:06:18]** pequeño a ver si somos capaces de listarlo. Bueno, se ve muy pequeño. Un registro que te dice cuántas interrupciones de hardware se ha comido cada núcleo de la CPU. Teclado, la tarjeta de red, los discos. Aquí lo vemos separado por CPU. Explicado más en detalle es una tabla donde cada fila es

**[0:06:34]** una señal que un componente de hardware, como una tarjeta gráfica, el disco duro o el teclado, envía al procesador para decirte, "Oye, necesito atención de forma inmediata. En este caso hay ocho núcleos de CPU y veis cómo se reparte el trabajo entre unos y otros. Es interesante porque puedes ver que

**[0:06:51]** hardware es el más pesado y es el que está llevando más tiempo de consumo a tus núcleos de CPU. Si alguna vez notáis que se os congela el sistema, este es un buen recurso inicial para llegar y intentar definir qué es lo que está pasando. Procrypto nos da todos los

**[0:07:06]** algoritmos de encriptación soportados. Cuando digo soportados, me refiero a soportados por el kernil, además a nivel nativo. Y tenemos devices, que bueno, lista todos los dispositivos de caracteres y dispositivos de bloque disponibles, todos ellos que ya tienen un driver asignado. Y luego dentro de proc quiero que os fijéis en este

**[0:07:25]** enlace. Self es un enlace, como veis, un link y está apuntando a un número. Este número es el PID del proceso que ha ejecutado. Este, en este caso ha sido un LS. Y como decíamos al principio, todos los directorios hacia abajo que empiezan por un número son procesos que

**[0:07:41]** actualmente están vivos en el sistema, al menos cuando se hizo esta foto o este LS del directorio proc. Así que vamos a intentar destripar un proceso y vamos a ver el siguiente paso. Vale, ahora vamos a ver qué está haciendo de verdad una aplicación. En este caso he abierto

**[0:07:54]** headit, es el editor de texto típico que existe en cualquier distribución de tipo W to Devian en la que podemos escribir cualquier cosa. ¿De acuerdo? Al ser un proceso del sistema tiene un PID por detrás. Vamos a hacer una serie de pruebas y vamos a analizar qué información tiene el directorio proc de

**[0:08:09]** este proceso, de esta aplicación. Si hacemos un pid off edit, en principio nos está dando el PID de nuestro proceso, de nuestra aplicación Headit. Vamos a acceder a proc y aquí tenemos que utilizar sustitución de comandos para acceder a nuestro video of headit, es decir, estamos accediendo al

**[0:08:25]** directorio proc 14259, ¿vale? De forma resumida, ahí estamos. Si hacemos un ls - l, pues vemos otra estructura de archivos. Una cosa importante es que esta estructura es la misma por cada proceso, por lo menos tiene una base muy similar. Vamos a ver algunos de los ficheros que tenemos

**[0:08:41]** aquí, ¿vale? Vamos a ir poco a poco. Si hacemos un ls- L de Excel, vemos que es un enlace y está apuntando a user bein headit, que es exactamente la aplicación dentro de nuestro user bein, el binario que ha ejecutado headit. Es decir, que si no sabemos de dónde ha salido un

**[0:08:56]** programa, pues podemos utilizar este fichero o este enlace para averiguar cuál fue el proceso que se lanzó o qué aplicación lo está corriendo. CWD es otro enlace que nos indica desde dónde se lanzó esta aplicación, en este caso desde mi directorio home. CMD Line nos da los argumentos exactos con los que se

**[0:09:13]** abrió, que se ha utilizado Application Service. Y si vemos las 10 primeras líneas del fichero en Byron, pues vamos a ver una parte de la del entorno del contexto de la cel, es decir, las variables de la que se le han pasado a este programa como proceso. Ya sabéis

**[0:09:29]** que cuando se crea un proceso nuevo, se lanza una aplicación, se clona, se crea un nuevo proceso que hereda todas las variables que estén marcadas para exportación, pues muchas de ellas están aquí y son variables que están definidas y que vemos prácticamente en cualquier cel. I o nos va a decir cuánta

**[0:09:44]** información ha habido de entrada y de salida. Ahora mismo, pues vemos que se han escrito er bytes, pero sin embargo, si yo vengo aquí y escribo cualquier cosa y además lo guardo, aquí lo ha guardado. Hemos escrito en disco. Si volvemos a ejecutarlo, pues vemos que el white bytes ha subido. OM score. Aquí

**[0:10:00]** tenemos un valor. ¿Qué es el oom? El kernel tiene, digamos, un sicario, un proceso que se encarga de vigilar que ningún proceso se pasa de la raya. Si el sistema se queda sin memoria RAM, el kernel vendrá aquí, mirará este número y si es muy alto, pues se cargará a Gedit

**[0:10:15]** en este caso o Score ADJ, que es donde nosotros como administradores podremos modificar y podremos añadirle un score distinto, es decir, podríamos incluso bajarle la puntuación para que fuera intocable. Tenemos un directorio que es fd de file descriptors. Aquí se nos lista una serie de información relacionada con qué descriptores de

**[0:10:34]** fichero están abiertos. Es decir, esta aplicación con qué está interaccionando al final, si con ficheros, con sockets y con otra serie de servicios que estamos viendo aquí. Como veis, hay varios descriptores de ficheros básicos. Cero, entrada estándar. Uno, salida estándar que va a este socket. Y dos, salida de

**[0:10:50]** errores que va a este otro socket. limits me va a dar todos los límites que se le han asignado en caliente a este proceso. Es una tabla donde tenemos los soft limits y los hard limits. Por ejemplo, en número máximo de archivos abiertos 1024, pues tenemos un límite

**[0:11:05]** que si sobrepasa pues algo malo le va a pasar a la aplicación, ¿no? Tenemos otra joya de la corona que es Maps o también SMPs, que si tienes mentalidad de ciberseguridad o te gusta el reversing, aquí eh no te dice cuánta RAM se usa, sino te dice cómo y dónde. Voy a hacerlo

**[0:11:20]** un poco más pequeño. Se ve un mapa de las direcciones de memoria virtual del proceso y muestra en qué dirección exacta de memoria están cargadas las librerías. Soos, ser object que vemos a la derecha. ¿De acuerdo? Todas estas librerías las ha tenido que cargar nuestro headit en estas direcciones de

**[0:11:36]** memoria. También nos dice dónde está la pila, el stack aquí y el hip. Son dos elementos importantes dentro de la memoria de un proceso. Ahí está al principio, hip, en esta dirección nos permite ver como el kernel también está distribuyendo las direcciones de memoria, qué formato o qué patrón sigue.

**[0:11:51]** Hacemos un LSD task, tareas, vemos que hay varios procesos, ¿no? Varios PID que son directorios. Cada número o cada PID es un threed o un hilo. Edit, en este caso es una aplicación muy sencilla, pero bueno, si tuviéramos otra más compleja podría tener un hilo para trabajar con el audio, con el vídeo, con

**[0:12:10]** texto, con algún tipo de socket, con la red, etcétera. Y además fijaros en una cosa, si yo hago un LSD, por ejemplo, el primer proceso 263, estamos viendo que hay una réplica exacta del proceso padre. Es una estructura idéntica. Y ahora vemos unos casos de uso prácticos del directorio proc. Por ejemplo,

**[0:12:30]** recuperar un fichero borrado y ver dónde podemos escribir para alterar el sistema. Vale, imaginaros por un momento que estamos utilizando headit para escribir algo importante. Voy a decir claves de producción. Esa es la contraseña. Vale, esto es un fichero importante y lo guardo. Lo estamos guardando en TMP test. y le voy a decir

**[0:12:46]** que me haga un tail, que es un comando que me permite ver el último añadido, ¿no? La la las últimas líneas que se han añadido a, en este caso un stream de información, a un fichero. Este proceso se ha ejecutado y ha terminado. Yo lo que quiero es que siga leyéndolo. Al

**[0:13:00]** final es un proceso que está apuntando a un fichero que ya ha abierto, no lo ha abierto y lo tiene en memoria. Ahora, si nosotros desde aquí arriba hacemos un RM de TMP test, nuestro fichero, lo acabo de eliminar. de lo anterior, pues vemos que no existe porque lo hemos borrado.

**[0:13:14]** PID de nuestro proceso tail, el que se está ejecutando aquí abajo, que lo tiene abierto, es este de aquí. Si hacemos un CD en nuestro directorio del proceso tile, entramos en en los files descriptors que vimos antes y hacemos un ls-l, pues fijaros, vemos que tenemos el file descriptor número tres que está

**[0:13:32]** apuntando a TMP test y ya te indica que ha sido eliminado, pero simplemente podríamos hacer lo siguiente. Podríamos hacer un CP de TR directamente tres, y lo llevaríamos, por ejemplo, a TMP recuperado. Y vamos a indicarle que nos haga un cat de TMP recovered. Y efectivamente ahí vemos que ha

**[0:13:51]** recuperado contenido del fichero que habíamos borrado antes. Si por alguna razón hay un proceso que ha leído un fichero y lo mantiene en memoria y ese fichero desaparece porque lo borramos por un accidente o porque intencionadamente lo eliminamos y queremos recuperar el contenido, podemos utilizar el directorio proc a través del

**[0:14:06]** file descriptor que tiene abierto en memoria y recuperar los contenidos del mismo. Pero, ¿dónde podemos escribir dentro del proceso? ¿Podríamos alterar nosotros algo como usuario? Vamos a ver lo que podamos modificar, lo podemos alterar y podemos modificar el comportamiento o hacer algo. ¿De acuerdo? Si hacemos un fine en el

**[0:14:22]** directorio en el que estamos, recordad que estamos en el PID de nuestro headit, que lo tengo abierto por aquí, lo que vamos a hacer es buscar por aquello que podamos escribir con el flag gritable. El fichero que me interesa revisar es mem. Este es el fichero Dios. Realmente

**[0:14:36]** es el mapeo de memoria, lo que hay en memoria realmente y yo con permisos puedo escribirle en él. Es decir, es como una puerta trasera directa a la memoria que está ocupando este proceso. Si eres root, normalmente con privilegios vas a poder escribir ahí y vas a poder alterar la información que

**[0:14:52]** hay directamente en memoria de este proceso. Hay depuradores como GDB o los cheats de los videojuegos que para alterar variables en tiempo pues atacan directamente a la memoria de este proceso. Por ejemplo, te cambiará la vida de 10 puntos a 9999. Y si escribes basura directamente en mem, vas a

**[0:15:09]** provocar probablemente una segmentation fault. Significa eso que puedo hacer un eco de hola a ese fichero sin más. Vamos a hacer esto. Así me va a decir que, bueno, lo primero que el acceso es denegado y da igual que lo haga con permisos de sudo. No es porque no tenga

**[0:15:24]** permisos de root, sino porque Linux protege su propia memoria. Este fichero mem no se trata de un fichero normal realmente, por lo tanto escribir directamente como si fuera un documento de texto, pues el kernel detecta que estás corrompiendo la integridad de ese programa, ¿no? Y por seguridad pues lo

**[0:15:39]** bloquea. Podremos utilizar GDB, que es un depurador. Internamente utiliza una herramienta llamada Pit Race que bueno lo que hace es pedirle permiso al kernel para que tú seas quien controles el hilo de ejecución del proceso. Y bueno, a través de él sí se puede acceder de una forma permitida, ¿no? se está

**[0:15:57]** vandalizando directamente un proceso. Y luego tenemos la carpeta de ATR. Módulos de seguridad como App Armor o Cell Linux pueden llegar a controlar este proceso. Un proceso con los permisos adecuados pues puede escribirse aquí para cambiarse de sombrero, por ejemplo, bajarse a sí mismo los privilegios para para intentar ejecutar una tarea menos

**[0:16:16]** segura y luego volver a subírselos. Y después tenemos un fichero muy interesante desde el punto de vista de la ciberseguridad. Vemos que nos indica un número. Este número es el ID del usuario, pero del usuario desde el que yo entré inicialmente, con el que me logué en el sistema y no ha sido

**[0:16:32]** alterado. Es una forma de decir, este usuario empezó con este privilegio. Si ahora tiene otro es porque o bien ha hecho algo malo o bien se le ha dado permisos. Como usuarios de Linux nos gusta tener el control del sistema operativo. En este caso hemos visto que el directorio procite en el espacio de

**[0:16:48]** usuario revisar y modificar con bastantes restricciones, dada la naturaleza de la información los datos de procesos corriendo actualmente y los datos del propio sistema. Y solo hemos dado un paseo. Hay mucha más información que puede extraerse de este directorio para cualquier fin, tipo auditoría forense. Dame un like y suscríbete para

**[0:17:06]** más vídeos como este. Ya sabes que tu apoyo al canal me ayuda a seguir creando contenido técnico de este estilo. Muchas gracias por acompañarme un vídeo más. Cerraos las terminales al salir, que no se os quede nada abierto y nos vemos en el siguiente. Cuidaros. Co?

