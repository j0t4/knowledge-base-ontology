---
type: raw-transcript
title: "¿Te explicaron bien lo que es un proceso en Linux?"
youtube_id: QWt2cgxQ_jg
url: https://www.youtube.com/watch?v=QWt2cgxQ_jg
slug: te-explicaron-bien-lo-que-es-un-proceso-en-linux
published: "2026-06-18"
duration: "13:00"
fetched_at: 2026-08-07
immutable: true
---

## Transcript

**[0:00:00]** Hoy voy a analizar contigo qué es un proceso. Eso que todos escuchamos constantemente, pero que quizás no conoces en profundidad. Da igual si llevas años en Linux o si acabas de llegar. Te explicaré qué es exactamente un proceso, cómo nacen y lo más importante, haremos una autopsia en

**[0:00:15]** directo en la terminal para destripar qué ocurre cuando uno está en ejecución. Quédate y te aseguro que este vídeo aclarará muchas de tus dudas. Vamos a ello. Lo primero de todo, ¿qué es un proceso? Un proceso es un programa en acción. ¿Qué es un programa? Es un conjunto de instrucciones que se

**[0:00:32]** interpretan por alguien, un actor, un ejecutor, en un momento determinado. La analogía con un programa puede ser una receta o una partitura. La receta contiene los pasos para cocinar un alimento. La partitura contiene las notas musicales para hacer sonar una melodía. En caso de una receta, el ejecutor será el cocinero. En una

**[0:00:51]** partitura, el músico. Un cocinero necesita ingredientes, utensilios, una fuente de calor. Un músico necesita un instrumento, un lugar adecuado, accesorios. Un programa en ejecución necesita recursos para poder llevarlo a la vida. El procesador de la máquina, espacio en la memoria RAM y un identificador que típicamente es un

**[0:01:10]** número que lo identifique de forma unívoca. Entonces, un programa es solo código estático, está muerto, es un libro de cocina en una estantería o una partitura en una carpeta. Por sí mismos no hacen nada, necesitan un ejecutor, que en el caso de nuestro Linux será, en última instancia el kernel. Y un proceso

**[0:01:28]** es esa receta siendo realizada, esa partitura siendo tocada, es el programa en acción. Pensemos de nuevo en que un programa es esa lista de instrucciones. Al igual que hay más de una forma de escribir una receta o una partitura, hay más de una forma de escribir un programa. Estos son los tipos de

**[0:01:46]** programas que puedes encontrar en tu sistema. Scripts dependen de un lenguaje intérprete que los traduce en tiempo real mientras se ejecutan. Este intérprete se llama BAS, Python, Ruby, Pearl. La ventaja es que los puedes entender directamente, los puedes modificar y ejecutar en el momento sin preámbulos. [música] Son legibles,

**[0:02:03]** fáciles de modificar y rápidos de probar. La desventaja son más lentos que los binarios, ya que el intérprete debe procesar el código al mismo tiempo que se ejecuta. Binarios es un programa ya traducido a lenguaje máquina, es decir, compuesto por unos y ceros. Esto se consigue utilizando herramientas de

**[0:02:19]** compilación como GCC o Celan. Crean un fichero binario que es directamente ejecutable por tu procesador. Ventaja, máxima velocidad. Desventaja. Cualquier cambio requiere modificar el código fuente, recompilar y ejecutar de nuevo. [música] Byite code utilizado por lenguajes como Java o Csarp. El código se compila en un lenguaje intermedio, no

**[0:02:38]** es un script y tampoco un lenguaje máquina puro. Y este lenguaje es ejecutado por una máquina virtual como la Java Virtual Machine. Es el punto medio entre portabilidad y rendimiento. En Linux podemos ejecutar cualquiera de estos tipos siempre y cuando tengamos el entorno y las dependencias necesarias. Ya sea haciendo doble clic o en un icono

**[0:02:56]** o escribiendo un comando en la, el resultado es el mismo. El sistema operativo orquestrará la creación de un nuevo proceso. No importa el origen del programa, todos terminan convirtiéndose en un proceso de una forma muy concreta y es precisamente lo que vamos a diseccionar ahora mismo. Ya sabemos que

**[0:03:12]** es un proceso y desde dónde viene una vez se ejecuta. Pero, ¿cómo nace? En Linux nada nace de forma independiente. Todo proceso tiene un padre y alguien en tu sistema es el padre de todos. Cuando tu Linux arranca y llega al espacio de usuario, el primer proceso que se carga

**[0:03:26]** es el proceso con PID1, conocido como INIT o sus sucesores modernos como System D. Es el proceso raíz, el ancestro de todo lo que corre en tu máquina, desde la red y el montaje de discos hasta tu entorno gráfico. Todos los procesos que ves en tu sistema son

**[0:03:40]** hijos o nietos del proceso uno. Cuando el usuario desencadena un proceso nuevo, el sistema operativo no crea nada desde cero. Utiliza un mecanismo de clonación de procesos. Pero, ¿cómo lo hace? Por diseño, un programa en ejecución en el espacio de usuario no puede acceder directamente a recursos como la memoria

**[0:03:57]** RAM o los dispositivos. Todo debe pasar por el kernel, que es quien autoriza y gestiona el hardware de la máquina. La única forma legal de que un proceso pueda hablar con el kernel es a través de lo que se denominan llamadas al sistema o sis calls. May [música]

**[0:04:19]** son en esencia las únicas ventanas que tiene el proceso para pedirle al kernel. Necesito esto. ¿Me das permiso? Entonces, volviendo a la creación de un nuevo proceso, el flujo de llamadas al sistema es el siguiente. [música] Primero, fork. El proceso padre le pide al kernel, "Duplícame." El kernel crea

**[0:04:36]** un clon exacto del padre asinándole un nuevo PID, un ID de proceso. Es como si el cocinero hiciera una fotocopia perfecta de su receta, incluyendo el punto exacto de cocción. El padre y el hijo son ahora idénticos. Dos. Exec v. Aquí es donde la magia ocurre. El proceso hijo, que hasta ahora era un

**[0:04:52]** clon, le dice al kernel, "Ya soy un proceso independiente, pero quiero ejecutar algo distinto." Con ese v, el proceso hijo carga el código del nuevo programa sobre su propio espacio de memoria, borrando todo su pasado. [música] Es como si el clon se pusiera un disfraz profesional para empezar un

**[0:05:08]** trabajo totalmente nuevo. Wait. El padre se pone en pausa esperando a que el hijo termine. Si el padre no hiciera esto, el sistema se llenaría de procesos zombies, que son básicamente hijos que terminaron, pero nadie reclamó su salida. Exit. El hijo dice, "He terminado." El padre despierta del

**[0:05:25]** weight. El kernel libera la memoria del hijo, limpia la mesa y los recursos vuelven a estar disponibles para el sistema. Quizás os preguntéis, ¿por qué clonar primero y luego transformar? ¿Por qué no crear el proceso hijo directamente con el programa nuevo? Al hacer fork, el hijo hereda los

**[0:05:39]** descriptores de archivo, las variables de entorno, las conexiones de red de su padre. Es una forma más eficiente de que el kernel gestione la herencia de recursos antes de que el proceso hijo se convierta en algo totalmente nuevo. Pero ojo, un apunte, el esquema anterior es el tradicional, sin embargo, hoy día se

**[0:05:56]** emplean también otras llamadas además de Fork. Fork es una fotocopia que luego se vuelve totalmente independiente. Clone es una llamada al sistema más moderna y de bajo nivel que permite al proceso padre elegir qué compartir con el hijo. Espacio en memoria, descriptores de archivo. Es más versátil tanto para

**[0:06:15]** crear procesos ligeros como más pesados. VFK es una variante de fork. Antiguamente hacer un fork completo era carísimo en términos de memoria porque copiaba toda la memoria. VFK no copia nada. El hijo toma prestado el espacio de memoria del padre. Se usa en sistemas embebidos donde la RAM es crítica. Posi

**[0:06:34]** spawn es una función de biblioteca que el sistema operativo puede optimizar para lanzar el nuevo proceso sin tener que hacer una copia completa de la memoria del padre. Es la forma moderna y eficiente de crear un proceso. Kernel Fred. Los procesos del sistema, como los demonios que gestionan discos o procesos

**[0:06:51]** de red, no siempre nacen de mano de un usuario. A veces el propio kernel crea procesos directamente, lo que se llaman hilos del kernel, que nunca llaman a exec porque viven siempre dentro del código del kernel. Venga, pero vamos a hacer esa autopsia de un proceso en ejecución utilizando una utilidad

**[0:07:09]** llamada Srace. Ese trace lo que permite es ejecutar un comando y analizar o debuguear las señales y las llamadas al sistema tanto que envía como que recibe. Es decir, corre el programa que le especifiquemos hasta que termina o sale. Se registran el nombre de cada system call, sus argumentos y si devuelve algún

**[0:07:27]** tipo de retorno. Por ejemplo, cuando hacemos un comando tan sencillo como Huami, recibimos instantáneamente la salida por pantalla. Pero, ¿qué es lo que ha ocurrido entre bastidores? Para eso podemos hacer un s trace - f - e con la operación trace process [música] para hacer un tracking correcto de todos los

**[0:07:45]** subprocesos. Y ahora el comando que queremos ejecutar que es simplemente Huamai. Y aquí ya estamos viendo la siguiente información. Vemos que se ha ejecutado exec. Es aquí donde el kernel reemplaza la imagen del proceso actual por el binario de Huamai. Digamos, hemos hecho un clonado, una copia de nuestro proceso

**[0:08:04]** padre, que es la cell y la estamos llenando con lo siguiente, que es [música] el binario de Huamai. Sabed que Huami es un binario, un programa que se encuentra en nuestro user BIM. Después el parámetro o parámetros del programa, en este caso solamente hay uno, que es el propio nombre del programa. Y luego

**[0:08:20]** tenemos un tercer argumento que son los 63 bars. [música] Esto es el entorno. En este caso la cel está haciendo una copia o pasando todo el entorno con las variables de entorno y otras funciones, las variables path, LAN, home, user, todas esas variables que están definidas en nuestro entorno. Con esto el propio

**[0:08:39]** programa si tiene que hacer uso de alguna de ellas, pues las tiene en copia en esta llamada. Aquí vemos la salida, que es exactamente la que vimos anteriormente, mi nombre de usuario, y vemos un Exit Group cer. Esto indica que el proceso ya ha terminado indica el código de salida que es cero. Ya sabéis

**[0:08:54]** que el cero en exit status significa éxito. Distinto de cero significaría que ha habido algún problema, pero hemos visto el S3 sencillo. Mirad lo que pasa cuando bajamos un peldaño. Le pasamos este comando a Juamai, lo volvemos a ejecutar y aquí vemos una gran cantidad de información. Voy a volver hacia

**[0:09:11]** arriba. Aquí vemos que Linux no arranca un programa porque sí tiene que hacer todo un ritual antes de ejecutar ni una sola línea de código de ese programa. Aquí ya vemos el exec. Fijaros, aquí nos está dando toda la información de las variables de entorno y funciones que

**[0:09:26]** tenemos en el entorno de la CEL. Pasada a las variables, vemos que hay un Mmm. El proceso no llega y se instala directamente, sino que pide espacio en memoria. Luego vemos que está haciendo un acceso, está cargando las librerías dinámicas. Estas librerías dinámicas son recursos que necesita el programa que

**[0:09:42]** hemos llamado Juamai. Sin esto, Huamai no sabría ni por dónde moverse. Es como si tuvieras que ir a la biblioteca, el libro que te hace falta para poder escribir el texto que te han mandado hacer. A todo esto, podéis echar un vistazo a este sorteo de humor en el

**[0:09:57]** que se ve cómo funciona el directorio Liv en el que ocurre la magia de la carga de librerías. Aquí vemos como van cargándose, abriéndose y cargándose muchas librerías. So. Un poco más abajo, ya cerca del final, vemos esta llamada Open Ad, que precisamente está abriendo el fichero ETC passwD. Es decir, ¿cómo

**[0:10:16]** sabe Juamai cuál es mi nombre verdadero? Pues porque tiene que abrir este fichero y comprobarlo. Aquí vemos que hace una lectura read 3 y vemos que está leyendo todo ese fichero aquí. No nos lo pone completo. Es decir, ha tenido que leer mi identidad del fichero para luego

**[0:10:31]** mostrarlo en la pantalla. Y por último, al final lo único que hace este proceso tan sencillo Huami es escribir ese nombre que ha recuperado del fichero etc pas WD en pantalla. [música] Se limpia la memoria y el proceso deja de existir. Y ahora te hago una pregunta, ¿sería lo mismo que hacerlo

**[0:10:49]** desde un script de bas? Por ejemplo, este script tan sencillo, hacemos un eco, ¿quién soy de ese string? Y además invocamos juamai. Si yo hago la ejecución, pues obtenemos esa salida esperada y tan sencilla, ¿no? Pero fijaros, ahora vamos a hacer la misma invocación que hicimos antes con ese

**[0:11:04]** trace, pero en este caso va a ser MyScript. Voy hacia arriba. El kernel en este caso no ve un programa, veo un fichero de texto pun sh que en el fondo es un script bas. Por eso, un poco más adelante, a partir de las variables, vemos que este proceso está llamando a

**[0:11:20]** user local sbins, es decir, a nuestro binario de bas, para que sea capaz de interpretar el script que se le pasa por parámetro. Vemos que aquí está abriendo myscript. Y si veis aquí la llamada está escribiendo quién soy y seguidamente pues está haciendo acceso al programa Huai, ¿no? Como vimos anteriormente.

**[0:11:39]** Pero fijaros, no se lanza directamente ese Huai. Lo que estamos haciendo es un clon y tenemos aquí la llamada. En este punto el padre queda esperando, crea un clon de sí mismo y lo carga con el proceso de este caso crea el ID 31927. Aquí termina escribiendo mi nombre de

**[0:12:00]** usuario por pantalla y si veis se va cerrando el proceso, elimina y libera los recursos que se utilizaron para cargarlo. Veis que el proceso padre está recibiendo la señal si Child que le indica que el hijo ha terminado, cierra todos los recursos y nos devuelve el control al padre de todo ello, que es

**[0:12:16]** nuestra cel. Y aquí la tenemos. Evidentemente he elegido un comando bastante sencillo y aún así vede, qué cantidad de librerías se cargan y cómo va manejando el proceso, subprocesos van muriendo, van liberando recursos y van devolviendo el control unos a otros en esa jerarquía padre e hijos. Y hasta aquí la autopsia. Ahora

**[0:12:38]** ya sabéis qué ocurre realmente bajo el capó de Linux. La próxima vez que un proceso os dé guerra, no reiniciéis. Abrir una terminal, lanzar un S3 y mirad qué es lo que realmente está pasando por debajo. Si queréis seguir perdiéndole el miedo a la terminal, suscribíos y dejadme en los comentarios qué queréis

**[0:12:53]** que analicemos en el próximo vídeo. Os leo por aquí. Soy Juan Sectuyón y nos vemos en la próxima. Cuidaos. Co?

