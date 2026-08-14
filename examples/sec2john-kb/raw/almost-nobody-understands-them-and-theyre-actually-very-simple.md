---
type: raw-transcript
title: "Almost nobody understands them and they’re actually very simple"
youtube_id: Q40tbjXzxOk
url: https://www.youtube.com/watch?v=Q40tbjXzxOk
slug: almost-nobody-understands-them-and-theyre-actually-very-simple
published: "2026-06-24"
duration: "13:02"
fetched_at: 2026-08-07
immutable: true
---

## Transcript

**[0:00:00]** La palabra socket en inglés significa toma de corriente o enchufe. Es pieza física que permite conectar dos elementos para que pase la energía. Pero dejando de lado la red eléctrica, ¿qué es un socket en Linux? Básicamente es el enchufe virtual que usan los programas para hablar entre sí. Por ejemplo,

**[0:00:16]** cuando abres tu navegador y entras a google.com, tu sistema crea un socket de red para pedir y recibir los datos de una web. Pero es que cuando una aplicación de tu escritorio quiere dibujar una ventana en tu pantalla, también usa un socket para comunicarse internamente con el servidor gráfico, ya

**[0:00:30]** sea X11 o Wayland. En este vídeo vas a aprender qué es exactamente un socket en Linux, los dos tipos cruciales que existen y lo mejor de todo, nos iremos a la terminal para verlos en acción, aprender a cazarlos y ver cómo puede sacarles el máximo partido posible. Vamos a ello. Existen dos tipos de

**[0:00:47]** sockets según dónde se realiza la comunicación. socket de internet para comunicación en la red y sockets de dominio Unix para comunicación entre procesos. Socket de internet se usa evidentemente para comunicarse con otros servidores o dispositivos a través de una red como la internet o una red local LAN. Un socket de red es igual a la

**[0:01:07]** combinación de una dirección IPS un puerto. Como ya sabéis, en una red se identifican las máquinas con una dirección IP y el programa en un puerto. Por ejemplo, en mi red, mi máquina puede ser la 192 168 123 y en el puerto 22 tengo el programa o servicio SSH para

**[0:01:24]** permitir conexiones en remoto. Un socket de red, en este caso es la combinación activa de esa IP y ese puerto. El programa que lo utiliza la abre para enviar y recibir datos. Es el programa el que abre ese socket con esa combinación. ¿Cómo vemos todos los sockets de red abiertos en nuestra

**[0:01:41]** máquina actual? Pues usamos el comando SS, Socket Stadistics. También se podría utilizar Netstat, pero si bien se está considerando más obsoleto, voy a ejecutarlo con sudo SS. No lo he mencionado antes, pero existen dos tipos de sockets, sockets de tipo TCP y sockets de tipo UDP. Vamos a mostrarlos

**[0:01:59]** todos. Para eso le pasamos el parámetro - T de TCP, la U de UDP, la L para que solamente nos muestre los sockets en estado listening o escuchando, la N para que nos muestre los puertos abiertos de forma numérica y la P para que nos indique el servicio que tiene asociado

**[0:02:16]** ese socket. Lo voy a hacer un poco más pequeño a ver si conseguimos que quede centrado. Tenemos el tipo de protocolo, bueno, en este caso el tipo de socket que puede ser UDP o TCP. Vemos que los UDP no tienen conectividad en el sentido de que no requieren establecer una

**[0:02:30]** conectividad inicial como hace TCP y los TCP están escuchando. Luego vemos la dirección IP asociada con el puerto y los procesos o el proceso que está utilizándolo con su PID y además el file descriptor por lo que veo. Si bajamos a los de tipo TCP, pues estamos viendo

**[0:02:46]** algunos procesos interesantes, ¿no? Por ejemplo, este OYama es un servidor de pruebas para utilizar una IA en modo local. Como vemos está escuchando solamente en local host para que nadie pueda acceder a él. Sinc otro servicio que tengo activo para intercambio de ficheros entre dispositivos en la red

**[0:03:02]** interna mía. KDE Connect, pues lo mismo a través del puerto 1716 abierto a toda la red para poder compartir pues portapapeles, archivos, notificaciones, entre dispositivos. DNS Mask es un servicio que actúa como DNS y DHCP por el puerto 67, que en este caso solamente está activo para máquinas virtuales. Por

**[0:03:21]** aquí vemos el servicio Brave, que es el navegador que lo tengo abierto y está abierto a través de la IP multicast que vemos aquí. Esto lo hace Braay para buscar dispositivos en la red doméstica como un Chromecast, impresoras, etcétera. Y el demonio Abagi es el demonio capaz de descubrir servicios

**[0:03:36]** locales también como impresoras, directorios compartidos y demás. Luego algunos servicios básicos del sistema System D Resolve en el puerto 53 es el DNS local. Caps es el sistema de impresión de Linux que probablemente está esperando a que conectemos una impresora. Chrome ID a través del puerto 323 es el encargado del reloj del

**[0:03:55]** sistema que esté perfectamente sincronizado con o a través de internet. y RCP Bind a través del puerto 111, pues es un servicio algo antiguo, pero que es común para mapear llamadas de procedimientos remotos, por ejemplo, carpetas compartidas NFS, pero podríamos buscar a la inversa y para eso utilizamos el comando lsoft ls open

**[0:04:16]** files con un sudo por delante menos I dos puntos y por ejemplo este puerto. Recordemos que todos son archivos en Linux y ahí estamos viendo que se trata del servicio Oyama, es decir, hemos hecho la búsqueda inversa, hemos buscado por puerto y ver qué servicio asociado tiene, en este caso Oyama. Vemos que el

**[0:04:34]** estado es escuchando, es decir, está activo. Y ahora simplemente vamos a crear un servidor muy sencillo en Python. Lo que hace es levantar un servidor muy sencillo en el local host80 de tipo http por TCP, ¿de acuerdo? Y aquí vamos a ver que se crea un socket. va a quedar esperando por conexiones

**[0:04:52]** externas. Vamos a hacer una conexión con Curl desde otra terminal y vamos a ver cómo nos devuelve un hola desde Linux, ¿de acuerdo? Y luego ya cierra el resto de conexiones. Esto básicamente funciona así. Si hacemos un Python 3 de Server Pay, bueno, pues vemos que está escuchando en el puerto 8080. Y si

**[0:05:09]** hacemos un Cool A171, que es local host dos punos el puerto 8080, pues vemos que el servidor deja de funcionar, pero antes de morir, antes de terminar, nos devuelve un hola desde Linux. Vale, ese es el comportamiento normal. Pero como vimos en nuestro vídeo anterior sobre procesos, podemos

**[0:05:27]** utilizar el comando S3 para averiguar algo más de la información que está ocurriendo, digamos, entre bastidores, las llamadas al kernel y demás. Y lo vamos a hacer para ver exactamente qué vamos a obtener con este comando, ¿de acuerdo? Lo voy a ejecutar así. Ahora explicamos esa parte y desde la consola

**[0:05:42]** de abajo vamos a hacer el curl de nuevo, ¿vale? ¿Qué estamos viendo aquí? Según se ha iniciado, Python le pide al sistema operativo un socket de internet de tipo IP versión 4, lo vemos aquí, y de tipo TCP, shock stream es la forma de llamarlo, ¿vale? El kernel lo crea y

**[0:05:56]** aquí estamos viendo la salida y le asigna el file descriptor número tres. Aquí quiero hacer un inciso porque si volemos a hacer nuestro SS y buscamos nuestro proceso en el 8080, que es este de aquí, nuestro servidor, vemos que tiene el PID este de aquí. y me lo voy a

**[0:06:11]** copiar un momento. Y si hacemos un ls al directorio proc del sistema con nuestro PID y accedemos a los files descriptors abiertos, vemos que efectivamente tenemos ese file descriptor 3 de nuestro servidor Python abierto y apuntando a un socket con este ID. La siguiente instrucción modifica un poco las

**[0:06:30]** propiedades de ese nuevo socket o ese file de escritor número tres. Le está diciendo que si matamos este script, entonces se liberará el puerto inmediatamente, que no quede con él ocupado por si volvemos a ejecutar el mismo script y no tendríamos el problema de que está el puerto ocupado. Aquí

**[0:06:44]** tenemos el bind que lo que está haciendo es asociar al file descriptor 3 la dirección local 127001 y asociándolo al puerto 8080. Y finalmente, lisen 31 se pone oficialmente en modo escucha y este uno es el tamaño de la cola, es decir, el número de peticiones acumuladas antes de

**[0:07:03]** empezar a rechazarlas. En este caso le hemos dicho que es solamente una. Esto de aquí es un mensaje del propio script en Python y como vemos queda a la espera. Ahora desde abajo le vamos a hacer el cool que habíamos hecho antes, ¿de acuerdo? Y aquí vemos que ha

**[0:07:15]** recibido la siguiente información. nos dice que el cliente viene de la IP 127001, que soy yo desde otra consola, desde la misma máquina, nos dice que el sistema operativo le ha asignado un puerto aleatorio, que es este de aquí de salida. Como la conexión se acepta con éxito, pues el kernel crea un nuevo

**[0:07:31]** descriptor de fichero que es el número cuatro. Lo vemos aquí un poco mal, pero este igual cuatro es el resultado. Y este nuevo archivo se utiliza exclusivamente para hablar con este cliente de forma que el archivo 3 queda libre. En la siguiente línea, esta de aquí, lo que estamos viendo es que

**[0:07:47]** Python o el script le pregunta internamente al kernel, eh, oye, confírmame bajo qué IPP y puerto local se ha establecido este nuevo archivo 4 y el kernel le confirma que está en el puerto 8080, en el 127001 y el resultado es correcto. Y por último, el script en

**[0:08:02]** Python lee el descriptor número cuatro, que como nos indica aquí está recibiendo exactamente 78 bytes. Eso corresponde exactamente con la cabecera típica de un get que podemos lanzar desde el cool y este centu está escribiendo en el file descriptor número 4 nuestra respuesta http que es un OK 200 con algo de

**[0:08:22]** información, el content type, algunas otras cabeceras y demás. Total 98 bytes, incluyendo el mensaje hola desde Linux que vemos de respuesta con nuestro call y finalmente termina el proceso, se liberan los recursos y aquí no ha pasado nada. Sockets de dominio Unix se usan para la comunicación interna entre

**[0:08:40]** programas que conviven en el mismo sistema operativo. Son los Reyes de la eficiencia en Linux, mucho más rápidos que los de internet, porque no tienen que ir capa por capa de red añadiendo o eliminando información. A diferencia de los sockets de red que usan una IP y un

**[0:08:54]** puerto, los sockets Unix usan un fichero de tipo socket. Sí, se representan en el sistema de ficheros del espacio de usuario. De esta manera para ver aquellos sockets de dominio Unix podemos utilizar de nuevo SS. Lo voy a ejeitar con su por delante y lo que hacemos es

**[0:09:08]** pasarle la flag X que los identifica de esta manera. Vale, lo voy a hacer más pequeño. ¿Veis la cantidad de conexiones socket internas que me ha devuelto? Vamos a analizar un par de ellas solo. -x filtra para mostrar solo sockets de tipo dominio Unix. Menos A, tanto los

**[0:09:22]** que están escuchando como los que están establecidos. Y el - P muestra el PID y el nombre que lo está usando. Lo vemos a la derecha. Aquí, por ejemplo, veis que tengo abierto Obsidian, que tengo abierto el OBS para grabar este vídeo, tengo abierto también el Brave, que es

**[0:09:38]** el navegador y otra serie de procesos que están utilizando estos sockets internos para comunicarse entre el kernel o incluso entre procesos, pero podemos crear nuestro propio socket de dominio Unix y vamos a hacerlo y no necesitamos ningún tipo de código Python ni nada por el estilo, a diferencia del

**[0:09:55]** socket de red que sí necesitábamos algo que hiciera de servidor. En este caso podemos utilizar la herramienta nativa archiconocida Netcat. Para eso hacemos un NC - LU mayúscula y le vamos a indicar dónde vamos a guardar el socket. L es el modo listen modo servidor. U mayúscula indica modo Unixomain socket

**[0:10:15]** que es el socket que queremos crear. y luego lo estamos guardando en tmp sockets en un archivo llamado prueba.so vale, ahí queda escuchando. Si me voy a otra terminal, pues estamos viendo que tenemos prueba.sock. Y fijaros en la parte del tipo. En nuestro ls nos indica que es una S de socket. Existe el tipo

**[0:10:32]** socket como fichero en nuestro sistema Linux. Para hablar con él simplemente hacemos un NC - U mayúscula. Toda la cadena que yo escriba abajo se va a enviar arriba y hemos establecido esa comunicación a través de un socket interno. Voy a pararlo y vemos que se pierde la comunicación y se cierran

**[0:10:51]** ambos. Vale, ahora lo que quiero hacer es algo parecido a lo que hicimos antes. Ese trace con ese - network simplemente nos va a mostrar las señales que nos interesan. ¿De acuerdo? Aquí vemos que eh hace prácticamente lo mismo, nos crea ese socket, pero fijaros la diferencia con el ejemplo anterior. Aquí el primer

**[0:11:07]** argumento es AF Unix y lo mismo, la asigna al descriptor de archivo número tres. Y después está haciendo este bind, es decir, está atando, ¿no?, el file descriptor número tres a el fichero tmpsoocketsprueba.so donde en lugar de esto, si fuera un socket de tipo red, estaría la IP y el

**[0:11:26]** puerto. Después hace un listen que lo que está haciendo es ponerse en modo escucha y el proceso se detiene aquí. Queda bloqueado esperando a que otra aplicación, otro proceso abra socket y haya algún tipo de comunicación. Ahí, por ejemplo, vemos que se ha establecido la conectividad y yo ahora puedo

**[0:11:44]** trabajar enviando información de un lado a otro. Cierro y nos quedamos sin terminar. Ahora, un detalle luego un poco más grande. Aquí estamos viendo que prueba. Es un fichero en el sistema, ¿de acuerdo? Y como veis, tiene asociados una serie de permisos. Si yo le cambio los permisos a este fichero, solamente

**[0:12:01]** va a ser legible, solamente vamos a poder operar con él a las personas o los procesos que tengan acceso al mismo de la forma convencional en Linux. En los sok de tipo red que vimos antes, esto no es así. Cualquier proceso del sistema, incluyendo un humano o otro proceso que

**[0:12:16]** esté corriendo en el sistema, va a poder establecer esa conectividad con él. TCP y UDP no entienden de seguridad, no entienden de permisos. Para sckets de tipo red se necesitarían elementos tipo IP tablets, un firewall a nivel de software o a nivel de hardware en el medio que controlará esa seguridad, no

**[0:12:32]** siendo así entre sockets de tipo Unix que podemos controlarlos con la seguridad típica de Linux sobre ficheros. La próxima vez que veas una dirección IP con un puerto o te cruces con un archivo de tipo shock, ya sabes exactamente qué es lo que está pasando. Si estos vídeos te están ayudando a

**[0:12:46]** entender mejor tu sistema Linux, dame un like y suscríbete, ya que necesito todo vuestro apoyo para seguir subiendo contenido técnico de este estilo. Cualquier duda te leo en comentarios. Soy Juan Septuyón y nos vemos en el siguiente vídeo porque habrá más. Un saludo.

