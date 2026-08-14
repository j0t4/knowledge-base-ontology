---
type: raw-transcript
title: "Why the Linux kernel needs a \"backpack\""
youtube_id: FriScK6b8y0
url: https://www.youtube.com/watch?v=FriScK6b8y0
slug: why-the-linux-kernel-needs-a-backpack
published: "2026-02-13"
duration: "12:00"
fetched_at: 2026-08-07
immutable: true
---

## Transcript

**[0:00:06]** El gestor de arranque ha cumplido. El kernel de Linux acaba de despertar en la memoria RAM, pero está completamente solo. Hola. Hola. Vale, veo la CPU, veo la memoria. Vamos a arrancar esto. ¿Dónde está el disco duro? ¿Dónde está el disco duro? Es un NVME. Es un SSD SATA. Necesito un driver.

**[0:00:33]** Espera, [música] si el driver para leer el disco está dentro del disco y no puedo leer el disco sin el driver, ¿cómo demonios entro? Hola. Juro que si no aparece alguien aquí ahora mismo con los drivers, tiro el sistema abajo. Entro en pánico, lo juro. Pierne el panic en TR

**[0:00:52]** dos 1. Ah. Uh. Un entorno temporal. drivers, scripts, herramientas de montaje. Es un Init Ram FS, menos mal. Pensaba que no salíamos de aquí. Esta escena que acabas de ver con un poco de drama añadido es exactamente lo que ocurre dentro de tu ordenador cuando llegamos a esta fase del arranque. Por

**[0:01:14]** cierto, que si quieres ver la secuencia de arranque completa de Linux, te dejo el vídeo original del que se deriva este por aquí. Es bueno que lo visites para tener la fotografía completa. Y te dejo también este otro más concreto sobre el kernel de Linux, pero si vas vuelve. El

**[0:01:28]** kernel despierta en la RAM, tiene el control de la CPU, pero está ciego ante el almacenamiento. Y aquí está la paradoja, el problema del huevo y la gallina, lo que casi provoca este kernel panic. Para que el kernel pueda leer tu disco duro principal, donde se encuentra tu sistema operativo real, necesita un

**[0:01:44]** driver. Y ese driver es específico, pero ese driver se encuentra dentro del propio disco duro que no puede leer. Si el kernel no puede leer el disco, no puede cargar el driver y si no carga el driver, no puede leer el disco. Estamos en un bucle infinito. O lo sería si no

**[0:02:00]** fuera por esa mochila que cae del cielo en el momento justo. Cuando el gestor de arranque Group, por ejemplo, carga el kernel en memoria, a su vez carga este fichero comprimido llamado Init RAM FS. Este Init RAM FS no es tu Linux final, es un mini Linux temporal, un entorno

**[0:02:17]** que al fin y al cabo será desechable. Antiguamente, los kernel de Linux incluían todos los drivers de todo el hardware habido y por haber dentro de sí mismos. Intentaban tener todos los drivers compilados en su interior, pero hoy en día con la cantidad de hardware infinito que existe, esto es

**[0:02:33]** prácticamente imposible. El kernel sería grande, lento e inmanejable. El kernel moderno es ligero y modular. no sabe nada de tu hardware específico hasta que abre esta mochila. Y esta es la mochila de la que hablábamos. Lo principal, el minisistema operativo Main. Es un entorno Linux completo pero comprimido.

**[0:02:53]** Tiene sus propios directorios BIN LIV y su etc. Es un escenario de cartón piedra que imita un Linux real para que el kernel se sienta como en casa. Dentro de este minisema hay un cerebro lógico que son init y scripts. Son una serie de scripts que le dicen al kernel, "Busca

**[0:03:08]** el disco. Si no lo ves, espera 5 segundos y si lo encuentras y por ejemplo está cifrado, pídele la contraseña al usuario. Y hay un extra parches de emergencia en las carpetas early. Antes de que el kernel haga nada, lee estas carpetas. Son parches para la CPU de Intel y AMD. Y si el hardware

**[0:03:25]** tiene un defecto de fábrica, por ejemplo, y se ha detectado a tiempo, aquí se corrige en memoria. Y ahora lo vemos en el propio sistema. No te asustes si no tienes experiencia, porque lo único que vamos a ver son ficheros y directorios, nada más. Init RAM FS normalmente está en tu directorio

**[0:03:40]** boot. Verás unos archivos que suelen empezar por init o init RAM FS. Este es un archivo de tipo CPIO. Aquí lo estamos viendo, CPIO. Y está generalmente comprimido con GZIP. Si lo abrimos utilizando un comando especial que es LS Init RAM FS, lo que vemos es una estructura de

**[0:04:05]** directorios que imita a un Linux real, pero en miniatura. Los archivos INIT RD modernos tienen truco. Los primeros bytes suelen ser microcódigo de la CPU, Intel o AMD y el resto es un sistema de archivo real. Existe un comando concreto que permite separar estas capas automáticamente. Voy a crearme el

**[0:04:22]** directorio en MKD TMP INIT RD, por ejemplo. Y el comando es un MK init RAM FS. Le indico el fichero que quiero descomprimir y el destino. Bien, ahí se está ejecutando. La salida del comando anterior ha sido exitosa. Y ahora vamos a hacer un triente para ver los ficheros

**[0:04:42]** que hemos descomprimido en una estructura de árbol, pero solamente hasta el nivel dos. Vale, y aquí estamos viendo la estructura principal. Tenemos dos directorios early, que ahora vamos a comentar y main. Como hablábamos al principio, early y early 2 son microcódigo. Vamos a mostrar hasta el nivel 4.

**[0:05:00]** Aquí el fabricante incluye parches críticos para tu CPU. El kernel los necesita leer lo primero de todo para corregir errores del hardware conocidos. Dentro de la carpeta Mine vemos un fichero init que es ejecutable. Este init es, sin embargo, en la fase temporal el dueño de todo. Será un init

**[0:05:18]** temporal que también morirá al final cuando ya se deseche init RAM FS. Si vemos el archivo con un paginador como les, pues vemos que contiene código y todo este código es el guion de toda esa película del arranque. Dentro de Mine también vemos la carpeta scripts. Es sin

**[0:05:37]** duda la parte más importante. Aquí vemos carpetas como local block, local top, NFS. Aquí es donde están todos esos hooks imprescindibles. Por ejemplo, si utilizas LVM o Ride, aquí existen scripts que le indican al kernel cómo activarlos antes de montar el disco. Por ejemplo, en LocalTop, pues estamos viendo scripts de LVM2, LVM.

**[0:06:01]** Este es indispensable si utilizamos discos cifrados con Lux. ¿Ves esa pantalla negra que te pide la contraseña para descifrar el disco antes de que se ejecute el sistema operativo o se cargu? Pues proviene de este script. No es tu sistema operativo, es precisamente el código que hay dentro de esta carpeta.

**[0:06:17]** Realmente es Init RAM FS el que te está pidiendo la contraseña para poder abrir la caja fuerte en la que se encuentra el disco duro y que así el kernel pueda acceder al sistema de ficheros descifrado. Y también nos encontramos con los módulos del kernel. Voy a ejecutar este comando fine para

**[0:06:32]** encontrar recursivamente todos los ficheros punk, que son realmente los módulos del kernel. Aquí hay tres tipos de ficheros importantes. Los módulos del kernel.co son drivers específicos para tus discos SATA, NVME, ride, luego scripts de montaje como instrucciones lógicas para encontrar la partición raíz y se incluyen también binarios básicos como

**[0:06:56]** LS, RM. Son comandos o aplicaciones que van normalmente incluidas dentro de Bushboox, que es un paquete muy muy comprimido y muy optimizado en espacio, ejecutable y diminuto. Pero, ¿quién construye Init Ram FS? El Init RAM FS es un producto local, se cocina en tu propia máquina y está hecho

**[0:07:16]** a medida para tu propio hardware. Dependiendo de una distribución u otra, tienes un programa que se encarga precisamente de cocinar este fichero. En derivadas de Devian como Ubuntu o Pop OS, el chef se llama Initram FS- Tools. En derivadas de Red Hat como Fedora se llama Dracat. Y en Arch Linux se llama

**[0:07:35]** MK Init CPIO. Este programa escanea tu ordenador. Mira qué teclado tienes, qué discos, qué memoria e introduce solamente lo necesario en el archivo final. Por eso, cuando mueves un disco duro de un PC viejo a uno nuevo, hay veces que no arranca. Esa mochila no tiene las herramientas para el nuevo

**[0:07:52]** hardware. ¿Y cuándo se actualiza? ¿Te ha pasado alguna vez al hacer un sudo aptade que ves que en la terminal se queda un rato largo diciendo update in RAM FS generating boot initram. image. Ahí es donde se está creando esta mochila. Y hay tres momentos sagrados donde esto ocurre. Uno, cuando instalas

**[0:08:11]** un kernel nuevo. Cada versión del kernel necesita su propia mochila compatible. No puedes usar la mochila de la versión 6.1 del kernel para la versión 6.5. Dos, cuando instalas drivers críticos, un ejemplo claro es Nvidia. Si instalas drivers privativos que el kernel necesita desde el inicio, el sistema

**[0:08:28]** regenera Init RAM FS para poner estos módulos dentro. y tres, cuando haces un cambio profundo en el sistema, si por ejemplo decides cifrar tu disco duro o cambiar el sistema de ficheros a Btrfs, por ejemplo, se tiene que regenerar de nuevo este fichero para incluir los nuevos scripts de montaje. ¿Vale?

**[0:08:46]** Entonces, ya conocemos de dónde sale este Init RAM FS, que es lo que contiene y que su objetivo es apoyar al kernel para iniciar el sistema operativo real. Ahora vamos a cerrar el círculo y vamos a mostrar todas las interacciones que tiene el kernel con este Inram FS hasta

**[0:09:00]** que se desvanece. El gestor de arranque no solo lanza el kernel, antes de desaparecer hace dos cosas. Uno, copia ese kernel en una dirección de memoria RAM. Copia la mochila init rd.imimage en otra dirección de la RAM y le pasa al kernel los parámetros de arranque que incluyen dos cosas: la dirección de

**[0:09:19]** memoria en la que está la mochila que necesita y el identificador del disco real físico donde teóricamente se encuentra el sistema operativo real. Entonces el kernel arranca, inicia la CPU y lo primero que hace es buscar en esta dirección de memoria donde está esta mochila. Crea un sistema de

**[0:09:35]** archivos temporal llamado root fs y descomprime ahí el contenido de init RAM FS. Ojo, todavía no hemos tocado un solo disco de la máquina, seguimos viviendo en la memoria RAM. Seguidamente, el kernel busca de esa carpeta descomprimida el archivo init. Su misión es ejecutar todos los scripts que vimos

**[0:09:53]** antes, top levels, modules, etcétera. Aquí es donde se cargan los módulos punk o los drivers. Es el momento en el que aparece el logo del fabricante o donde se te pide la contraseña si el disco duro está cifrado. Este script Init utiliza todas las herramientas que hay dentro de Init RAM FS para buscar la

**[0:10:09]** partición real de tu disco duro. Una vez la encuentra, normalmente la monta en una carpeta especial llamada slroot y ahora mismo tenemos un sistema dentro de otro. La raíz real es la propia RAM y tu disco duro está montado en slashroot dentro de esta RAM. Y ahora llegamos a

**[0:10:25]** uno de los momentos más interesantes del diseño de Linux. El sistema tiene que mudarse de la RAM al disco duro sin detenerse. Este proceso se llama Switch Root y hace tres cosas muy rápidamente. Mueve los montajes críticos como dev, proc, sis, de la RAM al disco duro real.

**[0:10:41]** Cambia la raíz del sistema. Lo que antes era slash root, ahora es simplemente slash o el directorio raíz. y borra este sistema de archivos temporal de la memoria. La mochila desaparece. Adiós Init RAM FS. Gracias por participar. Y justo en este preciso instante, el kernel ejecuta ese bin init, pero esta

**[0:10:59]** vez el verdadero, el que está en tu disco duro, que normalmente es System Day y lo veremos en algún futuro vídeo. Este pequeño Linux ha muerto para que el nuevo Linux nazca. El Init RAM FS es ese héroe olvidado. Es el andamio que permite construir el edificio y que se retira después sin que

**[0:11:17]** lo veas. Sin él tendríamos que compilar kernels enormes con multitud de drivers para todas las placas base que existen en el mundo. Pero gracias a este pequeño archivo flexible y que se cocina en el sistema de cada uno, Linux es universal y también flexible. ¿Y sabes cuánto tarda en cumplir su cometido en esta

**[0:11:33]** fase del arranque? Menos de 2 segundos. Si este vídeo te ha servido para entender mejor tu sistema, dale un like y suscríbete. Es la mejor forma de apoyarme para seguir trayendo contenido técnico de este estilo. ¿Alguna vez te has quedado atrapado en el prompt de Init Ram Fs? ¿Lograste salir o tuviste

**[0:11:48]** que reinstalarlo todo? Te leo en los comentarios. Realmente os leo a todos porque de vuestras batallas salen los futuros tutoriales técnicos de este canal. Gracias por quedarte hasta el final. Nos vemos en el próximo.

