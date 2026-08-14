---
type: raw-transcript
title: "GRUB2 Guía Total"
youtube_id: DPuJogG09ak
url: https://www.youtube.com/watch?v=DPuJogG09ak
slug: grub2-gua-total
published: "2026-02-26"
duration: "1:12:41"
fetched_at: 2026-08-07
immutable: true
---

## Transcript

**[0:00:00]** Si vienes con urgencia porque has roto tu gestor de arranque group o ves un prompt o línea de comandos del estilo group o group rescue o simplemente ves un mensaje de texto que parece un error del cual no se recupera, vete directamente a este punto del vídeo. Allí voy a tratar de guiarte para que

**[0:00:14]** recuperes tu gestor de arranque lo antes posible. Y para el resto, este es el primer tutorial de la serie dedicada a gestores de arranque. Y empezamos directamente con el más tradicional, más antiguo y además el que más probado está group. En estos tutoriales ya no solo hablamos a cámara, sino que bajamos a la

**[0:00:30]** trinchera, nos metemos de lleno en la terminal, rompemos, arreglamos y tocamos conceptos algo más avanzados. He dividido el tutorial en varios bloques. El primero explica la configuración de group y vemos varios ejemplos o escenarios de reinstalación de group en diferentes entornos. El segundo es el bloque de emergencias. ¿Qué debemos

**[0:00:47]** hacer cuando nos encontramos con un prompt de group, group rescue o directamente un error y no podemos recuperarnos? El tercero es personalización. Vemos cómo podemos tunear de forma vistosa nuestro gestor de arranque, cómo podemos personalizarlo hasta el punto que nosotros queramos. Instalaremos un tema visual también para ver la diferencia que hay. Y el cuarto,

**[0:01:05]** funciones avanzadas de group. Me reservo espacio para explicar algunas funciones que no son tan conocidas dentro del gestor de arranque, pero tienen mucho potencial. ¿Vale? Vamos a conocer nuestro entorno. Antes de nada, tenemos que conocer los cimientos de nuestro sistema. Como este tutorial se divide en partes, es necesario que conozcas bien

**[0:01:22]** tu sistema, una serie de puntos que vamos a ver a continuación para saber bien lo que estamos haciendo. El primer punto, estamos en un sistema BIOS Legacy o UEFI. Esto es el frware de tu sistema. Dependiendo de la antigüedad de tu máquina, podemos tener dos tipos de firmware. Y esto para el gestor de

**[0:01:37]** arranque es necesario tenerlo en cuenta. Recordar que el firmware es la etapa previa o el paso previo al gestor de arranque. UFI tiene una partición pequeña al inicio de un sistema. Aquí lo estoy viendo con Garted y estamos viendo que efectivamente tiene una partición de 1 GB, se llama boot EFI y además el tipo

**[0:01:56]** es de tipo boot y ESP. ESP hace referencia a EFI System Partition y es un flag que se le pone a esta partición para identificarla como el lugar donde se guarda la gestión del arranque. Sin embargo, en una máquina que utilice BIOS no vemos ningún tipo de partición al

**[0:02:12]** principio. ¿Por qué? Porque los sistemas BIOS no utilizan una partición para guardar la información del arranque y la configuración. Ahí lo utilizan solamente el Master Boot Record, que es el primer sector de tu disco. Entonces, esto es una diferencia que ya con un programa como Garted o Partes de la consola

**[0:02:29]** podemos ver. Sin embargo, tenemos una consola, podemos ejecutar la siguiente instrucción que lo que hace es buscar si existe el directorio sis firmwarei. En caso de que sí, pues ejecuta esta instrucción y nos dice que es BIOS. Si lo vemos aquí, pues estamos en un sistema UEFI, ¿de acuerdo? También se

**[0:02:46]** podría hacer simplemente intentando hacer un LS de ese directorio concreto y veríamos que contiene información, con lo cual estamos en un sistema UEFI. ¿Vale? Segundo punto, particionado tradicional o LVM. El particionado tradicional es como tener habitaciones separadas por muros de ladrillo, no son fácilmente movibles. Sin embargo, con

**[0:03:06]** LVM sí podemos utilizar paneles para mover y redimensionar de una manera muy sencilla nuestras particiones de un disco. El comando LSBLK nos va a dar una relación de la información que hay en el disco y las particiones que existen con él. Aquí vemos que hay un boot fiem

**[0:03:23]** un disco en el que tenemos particiones de tipo LVM. En otro disco más sencillo no vemos nada de esto, simplemente part significa particón tradicional, mientras que LVM significa precisamente LVM. Y tercero, derivado del anterior. En este caso estamos buscando por esta entrada cript, pero no aquí en el tipo. Si

**[0:03:44]** utilizamos Cripto, está cifrado probablemente con Lu. En este sistema existen particiones LVM, como vemos aquí, dentro de una partición cifrada. Esto mismo lo podríamos ver en nuestro Garted. Y aquí vemos que efectivamente el tipo de sistema de ficheros es encriptado con LVM2 por debajo. Más adelante en este bloque tenemos un

**[0:04:05]** ejemplo de cada caso con el que vamos a trastear. Pero antes vamos a comprender cómo son los ficheros de configuración de group. Group tiene tres ficheros principales que tenemos que conocer y son bastante sencillos de ubicar. El primero de ellos es etcult. Vamos a hacer un nano de ese fichero

**[0:04:23]** etc. Default group. Lo podemos abrir directamente con un editor de texto, como es el caso. Y aquí vemos que hay configuración. Aquí es donde el usuario humano puede, no solo puede, debe modificar la configuración de group, como por ejemplo el tiempo de espera, la resolución de pantalla, el command line

**[0:04:41]** de group y otra serie de valores que algunos vienen comentados. Entraremos más en detalle un poco más adelante. Tenemos otro directorio importante en etcgroup.d. en el que vemos varios ficheros. Lo voy a poner en forma de lista y vemos que están numerados de cero en adelante. Estos son scripts que generan en cierto

**[0:04:59]** modo todo el futuro fichero final, que es el tercero que vamos a explicar después, que es directamente el fichero final de group que se guarda en boot. No debemos tocarlos a menos de que seamos un usuario avanzado, excepto en algún caso como es este 40 custom, 41 custom,

**[0:05:15]** en el que sí que nos permiten incluir algo de información que se va a almacenar, repito, en la configuración final de group, ¿vale? Por ejemplo, header configura el entorno, rutas de vídeo y ajustes visuales básicos. El 10 Linux busca los kernels que hay en las particiones de tu sistema y crea las

**[0:05:32]** entradas que necesita para ello. Y el 30 Prover lo que hace es buscar sistemas operativos en tu equipo y crea la información relevante con ellos. Y 40 custom. Aquí al final nos permitiría escribir nuestra configuración personal. Lo vamos a utilizar para añadir entradas personalizadas un poco más adelante, así

**[0:05:52]** que me lo reservo. Una cuestión, ¿por qué estos scripts están numerados de cero en adelante? Cuando ejecutamos el comando upgrade group, que genera el fichero final de configuración, va a ir en orden uno tras otro y debe seguir este mismo orden para gestionarse de manera correcta, ¿vale? En otros

**[0:06:07]** directorios de Linux que acaban en punto D tienen esta misma estructura para, bueno, pues generar información de la misma manera. Técnicamente también afecta al orden de las entradas en nuestro menú, pero bueno, lo veremos más adelante. Y finalmente tenemos el fichero boot group.cfg. Es el fichero que no debemos tocar nunca

**[0:06:27]** a mano y como veis tenemos que ser administradores para poder verlo. Ya nos lo avis aquí. Nos edita este fichero. Esta es la configuración que se genera con el comando group mk config o en su defecto también podemos utilizar update group. Cuando utilizamos este comando, este fichero se actualiza, es

**[0:06:47]** decir, todas estas partes se han ido generando a base de scripts y otras modificaciones que hemos hecho en la configuración en la que sí podemos tocar como usuario. Bueno, y aquí vemos código pass o código de la cel, algo complejo. Con todo esto se configura el menú de

**[0:07:00]** arranque. Mira, aquí estoy viendo ya una entrada, menú entry devian. Y también se especifica cómo cargar el kernel. Por ejemplo, esta línea de aquí no se debe tocar a mano, se debe realizar de la forma en la que nos indican, porque aunque lo modifiquemos a mano y sepamos

**[0:07:14]** mucho y lo hagamos con mucho cuidado, en cuanto ejecutemos de nuevo el comando que lo rehace o que lo cocina, vamos a perder la configuración que habíamos incluido. Y para terminar esta sección, simplemente de manera muy visual vemos cómo se actualiza la configuración de group de manera correcta. Nosotros como

**[0:07:28]** usuarios solamente podemos tocar o deberíamos solo tocar el fichero ETC default Group. Aquí está la configuración general como el time out, los segundos de espera del menú, el tipo de resolución, también el sistema operativo por defecto que queremos que cargue, el tipo de resolución. Seguidamente, el usuario con permisos de

**[0:07:47]** administración va a tener que utilizar el comando Update Group o group MK config, que son equivalentes, y con esto va a llamar al sistema para generar el fichero de configuración final. Este fichero de configuración final se ampara en dos cosas. el ETC default Group que hemos editado previamente con la

**[0:08:06]** información del usuario y los ETC Group D, todos los scripts que vimos antes, el header el 10 Linux para los kernes y las entradas y demás. Con todo esto construye el final que es bootgoup.cfg. Ahora vamos a considerar a group en diferentes escenarios de reinstalación. Con esto quiero decir que después de

**[0:08:27]** instalar un nuevo sistema operativo, que es el caso más típico, dual boot, triple boot, normalmente es necesario reconfigurar el gestor de arranque y aprovecharé a mostrar los matices de cada caso. Vamos a ello. Si tienes BIOS o UEFI con particionado tradicional, que es el caso general, ve a este minuto. Si

**[0:08:44]** tienes BIOS UEFI con particionado LVM y con posible cifrado B a este otro minuto. Esta máquina tiene la siguiente geometría. Tiene, aparte de la partición Ei, que ya conocemos, tiene un Devian de 35 GB aproximadamente. Aquí tiene un Arch instalado sin entorno gráfico con estos 7,74 GB y a continuación tiene una

**[0:09:05]** partición NTFS con un Windows 10 de 26,37 GB, es decir, es un triple boot. Se han creado las particiones con GPET inicialmente a través de la ISO de Devian. Hemos instalado el sistema de vian en esta partición y eso ya ha generado el gestor de arranque con nada

**[0:09:22]** más una entrada. Esa información de gestor de arranque group se almacena en puti. Seguidamente y con otra ISO de Archorno muy pelado, sin interfaz gráfico de Arch en esta otra partición de 7,7 GB. Tras la instalación de Arch, el gestor de arranque no se ha actualizado, con lo

**[0:09:39]** cual al reiniciar solamente vamos a ver el acceso a Devian. Faltaría una entrada de Arch. Eso implicaría actualizar group. ¿De acuerdo? pero se ha aprovechado a instalar un tercer sistema operativo que es un Windows en esta partición NTFS de casi 27 GB y se ha hecho de forma intencional porque

**[0:09:55]** Windows 10 o Windows en general lo que hace es un secuestro de nuestro arranque. Se adueña de la partición Ei, quita todo lo que hay por el medio, no lo borra, esto sigue estando, pero ahora veréis que cuando reiniciemos Windows 10 tiene el control y no nos va a dejar

**[0:10:10]** acceder a los otros Linux que estaban instalados también en este sistema. Entonces, en este escenario, lo que tenemos que hacer es reinstalar Group para que podamos ver esos tres sistemas operativos en un único menú. Como digo, Windows ha secuestrado nuestro sistema. Voy a hacer un cierre, voy a reiniciar y

**[0:10:24]** lo vamos a comprobar. Directamente ya nos sale el menú de group y ahora Windows ha tomado el control del arranque. Si os fijáis, está aquí abajo cargando el simbolito de la rueda de Windows y no me va a permitir ver los Linux. Además, esto ocurre cuando hay actualizaciones. No sería la primera vez

**[0:10:41]** en el que hay una actualización de Windows importante y machaca el sector de arranque o machaca tu partición FI y se pone por delante dejándote ciego de los otros Linux. Bueno, vemos que Windows perfectamente funcional, ¿vale? Lo que ocurre es que si yo reinicio la máquina, por mucho que yo

**[0:11:00]** reinicie, no tengo forma de recuperar mis otros Linux. ¿De acuerdo? veis que ya está intentando entrar otra vez Windows. Entonces, hay dos formas de recuperarlo y es al inicio, desde nuestra UEFI existe una combinación para entrar y normalmente las UEFIS modernas nos permiten un acceso a un boot menu en

**[0:11:18]** el que podríamos llegar a seleccionar una de las distribuciones Linux que teníamos antes, por lo menos la de Devian, para poder acceder a Devian, actualizar group y volver a reestructurar el arranque y crear ese menú de arranque con Group de todos los sistemas operativos, no solamente Windows. Y la segunda forma que es

**[0:11:36]** arrancar desde un USB con un sistema Linux en el interior que podamos cargar en memoria y a través de un ritual que es el ritual de ch root podramos acceder al devian original y desde ahí poder modificar la configuración de group para que tenga en cuenta los tres sistemas

**[0:11:51]** operativos. Vamos a realizar la primera de ellas que es reiniciando. Voy a acceder al boot menu. Todas las bios tienen una combinación de teclas. Yo tengo que pulsar F2 o escape. Vale, una vez estamos dentro, tenemos un boot manager y aquí tengo, bueno, algunos gestores de arranque que hemos

**[0:12:06]** probado en otros tutoriales y lo que quiero acceder es a Devian. Si quisiera acceder a un USB, también podría hacerlo desde aquí, ¿de acuerdo? Veríamos group. La única entrada sería la de D devian. Y ahora vamos a ver cómo hacemos la configuración en este punto. Si yo reinicio, Windows vuelve a tomar el

**[0:12:20]** control, con lo cual vamos a cambiar eso. Vale, nos vamos a abrir una consola, lo voy a poner como root. Y ahora vamos a hacer un nano del fichero default group, que este sí podemos tocar. Por defecto, la opción que estamos buscando es esta y vamos a activarla para que OSP Pro funcione y

**[0:12:34]** podamos detectar los sistemas operativos que hay y genere una entrada automáticamente para cada uno de ellos. ¿De acuerdo? Así está activado. Guardo. Y ahora simplemente tenemos que ejecutar update group. Ahí vemos la salida generando el archivo de configuración. Aquí vemos que ha detectado un kernel de Linux y también ha detectado la

**[0:12:52]** partición o el boot manager de Windows y nuestra partición o nuestro sistema Arch. El comando anterior es equivalente a group MK config. Nos va a hacer exactamente lo mismo, ¿de acuerdo? Y hay que indicarle el objeto o el destino donde va a guardar nuestra configuración final, Group CFG. A partir de ahora

**[0:13:09]** utilizaré el primero group update. Por simplicidad existe también group 2 y hace exactamente lo mismo. Generalmente upgrade group 2 lo que hace es enlazar a update group. Y ahora vamos a utilizar un comando que es fi boot manager, solamente disponible en sistemas UEFI. Si yo hago esto, nos va a indicar el

**[0:13:28]** orden de arranque. Current, el que está seleccionado, el primero que es el 003. Vemos que es devian, eso es correcto. Luego vemos que hay algunos otros gestores de arranque y vemos que el siete es Windows Boot Manager. Queremos que esté el último porque Windows es un mal vecino y se va a poner por delante

**[0:13:44]** de todos los demás en cuanto tenga oportunidad. Ejecutar EFI Boot Manager con menos o y le vamos a indicar los ids que vemos aquí y el orden que queremos. 00301 005 y 007 que es Windows el último. Además si hacemos un LS de Boot Effi, pues ahí estamos viendo las diferentes

**[0:14:04]** entradas para Devian y Microsoft. Vamos a hacer un reinicio para comprobar que todo ha ido correctamente. Y aquí vemos el menú de group. Vemos que está Devian, está Arch, está Windows y hay algunas opciones avanzadas y el firmware WiFi, las settings que se han incluido por defecto. Podríamos

**[0:14:21]** eliminarlas y dejar esto un poco más limpio. Pero para empezar hemos recuperado todas las opciones. Vamos a iniciar arch para comprobar que se arranca correctamente. Ahí vemos que se está arrancando correctamente. Voy a volver a reiniciar. Vale, Debian previsiblemente arranca correctamente. De acuerdo. Voy a volver a reiniciar

**[0:14:51]** y vamos a ver Windows, que lo mismo. Y fijaros, preparing automatic repair. Está intentando recuperarse, pero en principio parece que Windows está arrancando correctamente. Ahí lo vemos. Voy a reiniciar. Vale, ya hemos reiniciado después de arrancar Windows y vemos que ya no estamos en la misma situación que antes,

**[0:15:11]** sino que podemos venir al menú y navegar entre nuestros sistemas operativos, ¿vale? Y volviendo a la misma situación de secuestro de Windows, lo que vamos a hacer ahora es utilizar la otra opción, la del penrive. Puedes utilizar la ISO de la distribución que quieras. Yo, en mi caso, voy a utilizar una ISO de Linux

**[0:15:25]** Mint para reiniciar desde memoria RAM con ella. Bien, aquí tenemos el menú de inicio de Linux Mint. Vamos a iniciarlo. Vale, ya estamos en Linux Mint. Una cosa importante, este sistema no está instalado en el disco, de hecho está cargado en memoria a través del USB. Si abro una cel, como es el caso, y hago un

**[0:15:42]** LS BLK, vemos que los discos que hay son los discos del sistema. Y ahora, desde aquí vamos a hacer el ritual de ch root. Para no hacer esta sección dos veces, yo me voy a adelantar, pero si necesitas ver el ritual de ch root, vete a este minuto en el que se hace, en el bloque

**[0:15:57]** de emergencia. Mi objetivo es llegar a tener una root sell, pero dentro de mi devian, que es este de aquí. Solo por el tamaño, ya vemos que es SDA2. Vale, vamos a entrar ahí. Vamos a hacer una reinstalación del gestor de arranque de group como hemos visto antes, pero esta

**[0:16:10]** vez desde el disco, desde la partición de Devian. Vale, he montado lo necesario y ahora lo que voy a hacer es cambiarme. Voy a utilizar ch root para cambiarme al director de donde yo he montado mi sistema Devian. Vale, ahí estaría. Porque sé que estoy en Devian. Bueno, si

**[0:16:25]** hacemos un LS de boot, vamos a ver aquí el kernel de D devian. Y ahora actuamos como si estuviéramos en nuestro Devian. Podemos utilizar este comando para hacer la reinstalación con un group install. Está haciendo la instalación. No ha habido errores y ahora podemos hacer un update group.

**[0:16:46]** Esto me va a generar de nuevo el gestor de arranque. Vemos que el boot order está así. Boot current del 006. 006 corresponde con el disco que es la imagen de Mint. Luego el siete, que es Windows Boot Manager y esto es lo que tenemos que cambiar igual que hicimos

**[0:17:03]** antes, Boot Manager. Y vamos a poner el primero a Debian, que es el 003 y después el resto. Vamos a poner a Windows el último. Así con ese men o y ahora ya vemos que nos lo ha actualizado. Vamos a reiniciar el equipo. Y ahora sí tendríamos que ver

**[0:17:22]** nuestro group menu otra vez. Y ahí lo tendríamos de nuevo. Escenario BIOS particionado de forma tradicional y sin cifrado. En este caso no tenemos particón. Como decíamos al principio, el gestor de arranque utiliza el primer sector del disco, el Master Boot Record. En caso de que ocurra lo mismo, un

**[0:17:43]** secuestro de Windows, o que tengamos que actualizar nuestro gestor de arranque con nuevas entradas porque se han instalado otros sistemas operativos Linux o demás, lo que hay que hacer es muy parecido, prácticamente el 100%, pero con un detalle. Bien, podemos acceder a través de la BIOS a un Linux

**[0:17:57]** que ya esté instalado y ejecutar una terminal, como es el caso, o bien podemos hacer el ritual del USB + CH root. En este caso es lo mismo. En el momento que tengamos una sel, lo que podemos hacer es lo siguiente. Hacemos un sudo para instalar el gestor

**[0:18:14]** de arranque con el comando group install. Hay que hacerlo con root. Sin embargo, cuando lo hicimos en un entorno wfi no nos dio este problema. Podemos ejecutarlo directamente. Esto es porque en un sistema UEFI no necesitamos especificarle el dispositivo de instalación final o el disco. Aquí sí. Y

**[0:18:31]** hay que tener en cuenta el layout del mismo, el LSBLK. Vemos los dispositivos que hay. Y bueno, en este caso solamente tenemos un devian, ¿de acuerdo? Es este de aquí, el mismo. Entonces, tendríamos que ejecutar group install y hay que indicarle el disco dev sda, ¿vale? Porque estamos en el disco SDA. Podría

**[0:18:54]** haber más discos, pero solamente se inserta en el disco de que utilizamos de arranque. Eso lo sabemos porque dev sda flag debot, ¿vale? Entonces, al hacer esto se instala correctamente. Es exactamente lo mismo. Los pasos que hemos hecho en el sistema WiFi se trasladan a un sistema BIOS, solo que

**[0:19:15]** hay que tener en cuenta que cuando hagamos la instalación hay que indicarle como un parámetro el disco donde vamos a instalar el gestor de arranque. ¿De acuerdo? ¿Por qué es esto? porque tiene que escribir en el primer sector de ese disco el código de group. Si hacemos un

**[0:19:28]** update group, pues volveríamos a tener el mismo resultado positivo. Entonces, en esta comparativa entre sistemas UEFI y sistemas BIOS Legacy, tenemos que hacer los siguientes pasos. Montaje extra, es obligatorio montar la partición FI. Eso se hace en el ritual de CH root, que veremos más adelante. En sistemas views, no existe, no hay

**[0:19:46]** partición, no hay nada que hacer. FIBARS es necesario montarse para sistemas EFI. Esto está explicado en el ritual de ch root y sistemas BIOS pues no existe, tampoco hay que hacer nada. La instalación group install sin más como hemos visto antes. Y en el caso de BIOS Legacy, Group Install y Deb SDASDB,

**[0:20:05]** el disco donde queramos instalar en ese Masterbot Record el código de group. Y el resultado pues se crea un archivo punto e fi con el código del gestor de arranque y luego el sistemas BIOS pues escribe el código en los primeros bytes del disco. Escenario UEFI con LVM y cifrado Lux. En

**[0:20:25]** este caso tenemos una máquina en el que acabamos de instalar un Devian desde un dispositivo USB arrancable. Durante la instalación, simplemente hemos definido la siguiente estructura que casi la hace él por defecto. Elegimos LVM como tipo de particiones y establecemos una partición principal de 15 GB S4, que es

**[0:20:44]** donde va a estar nuestro Devian, una partición swap que también va a ir dentro de ese volumen cifrado con casi 1 GB de tamaño y el volumen encriptado SDA3, ¿vale? con lux, es decir, tenemos una partición cifrada con contraseña en el que dentro hay una disposición LVM de

**[0:21:02]** varias particiones, en este caso solo estas dos. Seguiríamos esa instalación y tendríamos un sistema devian funcional, solo que al inicio del sistema Group nos va a pedir una contraseña. Esto lo vemos claramente en la propia máquina. Aquí ya he accedido a ese debian recién instalado proporcionando primero la

**[0:21:19]** contraseña. Vemos la siguiente disposición o geometría del disco. Vemos que la primera partición es la partición Ei, que es ESP, que ya la hemos comentado, que contiene la información del arranque. Tenemos una segunda partición barrabot de tipo X4 de casi 1 GB donde contenemos el Linux Kernel y

**[0:21:37]** también el Init RAM FS. Esto al inicio del sistema Group lo que hace es tomar de aquí estos dos elementos y cargarlos y posteriormente pedirá la contraseña para acceder al disco duro que es la parte de la derecha, el búnker. Vale, esto podría ir dentro del búnker también, pero bueno, he decidido ponerlo

**[0:21:55]** fuera por rapidez. Si estuviera dentro, lo primero que haría del gestor de arranque sería, antes que siquiera cargar el kernel o cargar Init RAM FS, sería pedirnos la contraseña en una consola muy fea. Y por último, nuestra partición cifrada. en la que dentro hay LVM2, ¿de acuerdo? De casi 13 GB. Vale, esto

**[0:22:15]** lo vemos aquí de la misma manera que en Gparted, pero en el comando LSBLK, partición EFI, partición boot y la partición cifrada SDA3 script. Y dentro los volúmenes lógicos de Devian con su partición swap. Y para adelantar un paso más, hemos instalado un nuevo sistema operativo en este entorno. Lo hemos

**[0:22:36]** introducido dentro del búnker, ¿vale? Podríamos haber creado otra partición SDA4 cifrada, pero en este caso he querido incluirlo dentro, es con vecino de Devian y van a compartir la contraseña de descifrado desde el arranque, ¿de acuerdo? Y este segundo sistema operativo que he incluido es un Alpines, una distribución de Linux muy

**[0:22:56]** muy ligera y la he querido incluir con 4 GB al lado o dentro del mismo contenedor LVM, dentro del contenedor cifrado al lado del Devian. ¿Cómo lo ha instalado? Se va un poco más allá del motivo de este tutorial de group, pero eh requiere de una serie de pasos técnicos. En este

**[0:23:14]** caso, como cualquier otra distribución, partimos de un penrive o una imagen arrancable en memoria y una vez estamos dentro, tenemos que descifrar el disco, es decir, para poder instalar el instalador en memoria tiene que acceder a este disco. Hacemos una serie de comandos para abrir el LVM, ensancharlo

**[0:23:33]** y hacer espacio de 4 GB para esta nueva distribución. Y una vez está, ya procedemos a instalarlo ahí. de inicio que tener en cuenta en el instalador que no podemos machacar la booti, simplemente añadir nuestra información aquí, pero en este caso yo he hecho la instalación de Alpine, he hecho un

**[0:23:49]** reinicio y al inicio del sistema no vemos Alpine dentro de la tabla de group, dentro del menú selector de group, con lo cual hemos llegado al punto en el que yo quería instalar o reinstalar group dentro de esta geometría de disco que es un poco más compleja. Y de hecho, si hacemos un

**[0:24:06]** reinicio, voy a hacer un reinicio sin más del devian. Vais a ver cómo se comporta desde el inicio. Veis que no vemos la entrada del nuevo sistema operativo Alpine por ningún sitio. Si intento abrir Devian y me está pidiendo la contraseña de la partición cifrada STA3. Se la proporciono. Entonces procede a

**[0:24:26]** abrirla y una vez accede pues el kernel puede arrancar el sistema abertivo que hay ahí que es un devian. Vale, estoy entrando de nuevo. Vale, entonces, ¿en qué consiste el ejercicio? Consiste en actualizar group para que incluya esa entrada de alpine que está dentro de un volumen cifrado por Lux y a su vez

**[0:24:44]** dentro de un volumen lógico en LVM. ¿Vale? Entonces, haríamos lo de siempre, ¿no? Me pongo como root para mayor comodidad y lo que haríamos sería un dos pun/us userbin para incluir los ejecutables de ese bin, ¿de acuerdo? Que es donde se encuentra dat group. Vale, si hago esto, pues en principio va a

**[0:25:02]** estar tomando los ficheros de configuración que ya conocemos de group y va a generar ese group.cfg. Ha encontrado el init y el Linux de Devian, pero sin embargo no estamos leyendo nada sobre Alpine. Como nos dice, OSProver no está activo. Vamos a activarlo. Simplemente bajamos hasta aquí, descomentamos esta línea, guardo y

**[0:25:22]** vuelvo a reejecutar. Vale, y aquí ya estamos viendo que ha encontrado una imagen o bueno, una partición de un sistema operativo al pine Linux y diríamos, bueno, pues con esto ya está, ¿no? Se ha actualizado el gestor de arranque, vamos a probarlo. Voy a reiniciar y vamos a ver si efectivamente

**[0:25:39]** funciona. Salimos. Bueno, vemos las nuevas entradas. Devian alpine y aquí estamos obteniendo un error de arranque. ¿Vale? ¿Qué es lo que está ocurriendo aquí? alpine no encuentra la forma de entrar al disco, es decir, esa entrada está apuntando algo dentro de un disco cifrado. ¿Qué ocurre? Que cuando intento

**[0:25:59]** acceder no sabe cómo acceder a ello. Para solucionar este problema necesitamos hacer tres cosas. Para ello nos vamos a ir a nuestro Devian, que ahí sí podemos acceder. El primero es tratar el algoritmo decifrado. Devian por defecto utiliza Argon 2 y D. group solo entiende un tipo de algoritmo decifrado

**[0:26:17]** que es PBDKDF2. Y esto hay que cambiarlo, esto es lo primero que vamos a hacer. Entonces, vamos a añadir una llave compatible cript añadimos a nuestro devda3 que es la partición cifrada. Nos pide pass phrase y ahora opcionalmente podríamos borrar la vieja kill slot barra dev. Entonces, ¿qué

**[0:26:39]** hemos hecho con todo esto? Con los ocho slots que existen de llaves para nuestro para nuestra partición cifrada, hemos cambiado el tipo de llave que tiene. ¿Por qué? Porque group leerla y si no sabe leerla, no vamos a poder abrirla desde el gestor de arranque. ¿Vale? Esto es una necesidad que impone group. ¿Por

**[0:26:57]** qué? Porque group entiende el sistema de cfrado argonid. Tenemos que bajarlo a PBKDF2. Group es software ligero que vive antes de que se cargue cualquier sistema operativo y no tiene esas librerías necesarias para procesar argon 2D. Y con este otro segundo comando hemos borrado la primera, la de Argon 2ID. Segundo

**[0:27:20]** paso, Alpine no sabe ahora mismo cómo despertar dentro de LVM y para ello tenemos que recrear el init RAM FS con los módulos o los scripts necesarios. Aquí ahora mismo estoy en Devian. tendría que acceder a Alpine de alguna manera con nuestro ritual de ch root, por ejemplo, pero esto lo ideal hubiera

**[0:27:36]** sido hacerlo durante la instalación de Alpine para no tener que volver ahora. Pero bueno, lo volvemos a hacer sin problema. Vale, montamos dep maper devian vg root alpine esta de aquí en barra mnt. Correcto. Esto lo puede hacer porque Devian ya tiene visibilidad al disco encriptado. Si estuviéramos en un USB

**[0:27:56]** arrancable, tendríamos que primero descifrar y abrir el volumen. ¿Vale? Con esto montamos los directorios necesarios dentro de Mount. Y ahora sí, vamos a hacer un ch root para teletransportarnos dentro de Alpine. Y lo tenemos que hacer con Bin SH porque Alpine no tiene bas. de base. Vale, ahí estoy. Vale, y en

**[0:28:14]** principio estaríamos dentro de Alpine y ahora vamos a utilizar los comandos para rehacer ese Init RAM FS. Para empezar vamos a editar este fichero mkinitfs.com. N etc. Tenemos que añadir los módulos necesarios para descifrado de disco. Ahora vamos a identificar el kernel real. Si hacemos un ls modules,

**[0:28:35]** bueno, pues vemos que tiene ese nombre. Tenemos que hacer un make, un cocinado de init fs y vamos a utilizar exactamente la versión que tenemos aquí. Ahí está. Se ejecuta desde aquí. Vale, aquí está dando errores. Vamos a hacer un export del paz porque no lo está encontrando.

**[0:29:09]** Vale, ahí en principio lo ha creado correctamente. Vale, me voy a dejar esta consola ya que tengo abierto el acceso a al pine, pero en principio no debería hacernos más falta. y me voy a abrir otra en la que vamos a hacer el tercer paso. Vamos a crear una entrada manual

**[0:29:25]** de Alpine que precisamente desencadene todo este proceso y lo vamos a hacer en nuestro directorio etc group d como un script custom en ese 40 custom. Vale, aquí debajo vamos a añadir toda nuestra entrada a mano. Eso por ahí. Cargamos el módulo de Lux, cargamos el módulo de LVM. Vale, aquí le estamos

**[0:29:48]** dando las instrucciones que tiene que seguir esta entrada para poder acceder correctamente al sistema operativo alpine que hay detrás de el búnker y detrás de ese búnker dentro de LVM, ¿vale? Y aquí le decimos que haga un montado de e el búnker físico, ¿de acuerdo? Para eso tenemos que conocer,

**[0:30:06]** voy a abrirme otra terminal a falta de más de ellas. Si ejecuto aquí BLKID, necesitamos indicarle el UID de la partición cifrada dev sda esta de aquí, ¿vale? Cryptolux, esta de aquí y este es el UUID que tenemos que copiarnos. Me lo copio, me vengo aquí y se lo tengo que indicar

**[0:30:30]** así, pero sin guiones. Se los retiro. Con mucho cuidado todas estas modificaciones porque cualquier error va a hacer que no funcione. Ahora, dentro de esa partición vamos a localizar Alpine y necesitamos el UUID de la raíz. Vale, aquí tenemos alpine y necesitamos el UUID. Me lo voy a copiar hasta aquí.

**[0:30:49]** Y quitamos los guiones. Lanzamos el kernel Linux. Pues tenemos este, el que está dentro del boot de Alpine. Entonces lo ponemos tal cual. Root igual VG root y el nombre de la partición VG root alpine como read only. Y ahora más parámetros. Cript = UUID. Lo vamos a indicar lo

**[0:31:16]** vamos a referenciar por el UUID. El volumen cifrado Lux este de aquí. Pero esta vez sí lo dejamos con guiones. Script igual el nombre SDA3, este de aquí SDA3 script y le pasamos ese quiet por ahí. Y ahora el initamos también la imagen que precisamente hemos construido previamente y es esta de

**[0:31:39]** aquí, ¿vale? Esta referencia dentro de la partición, dentro de la ya del sistema Alpine. Y con esto tendríamos la entrada correcta. La voy a guardar. Voy a hacer un par de operaciones de limpieza nano etc. Default group. Voy a deshabilitar Osprover para que no recupere él solo todos los sistemas

**[0:31:59]** operativos y otras entradas que añade. Y vamos a añadirle también que lo deja más limpio. Vale, lo que quiero ahora es que el menú salga limpio con solamente las entradas que yo quiero. Para quitar esa entrada de UEFI firmware que sale, que tampoco la necesitamos para nada, utilizamos sudo ch mod, le quitamos el

**[0:32:18]** permiso de ejecución a este fichero, etc. UEF firmware. Con esto ya cuando rehagamos el menú ahora no lo va a incluir. Y finalmente el comando estrella update group. Vale, y con todo esto, en principio, si reiniciamos deberíamos ver nuestro menú correcto y poder acceder al pine ya desde una entrada que hemos creado a

**[0:32:38]** mano. Vemos, eh, podíamos haber quitado el recovery mode, pero bueno, hemos dejado Devian y hemos dejado Alpine. Aquí ya vemos un cambio con respecto al error de antes. Ya parece que sabe lo que necesita. va a intentar descifrar la partición GPT3, bueno, la partición 3 realmente y para eso necesita la

**[0:32:56]** contraseña que se la acabo de proporcionar. Y ahora, si todo va bien, después de descifrarlo va a encontrar el sistema operativo, que es el alpine que tiene que cargar y empezará el proceso de carga normal del sistema. Vale, nos está dando otro error que es boot mm Linux LTS not found. Vale, había

**[0:33:20]** un pequeño error, como digo, habría que iniciar en Devian de nuevo. Había un pequeño error aquí. Aquí sí que nos permite los guiones y por eso no estaba encontrando e la partición root esta de aquí, la de Alpine, ¿vale? Y volvemos a hacer un update de Croup. Como veis, es sers sensible. Vale, voy a

**[0:33:40]** reiniciar a ver si evitamos otro kernel panic. De acuerdo, hemos saltado pass phrase de nuevo y estamos en una sel de recuperación. Estupendo. Nos falta indicarle al final de la línea de Linux SDA3 script y hay que indicarle el tipo de sistema de ficheros root fs 4. Aquí lo que le estamos diciendo es

**[0:34:06]** que busque este e este volumen de maper de Devian VG Root Alpine y que además es de tipo est 4. Vale, esto va a ser lo que nos ayude a solucionarlo. guardo, salgo, rehago group y ahora voy a hacer un reinicio más. Vale, pine. Vamos a ver. Vale, y ahora sí lo encuentra. Y ahí

**[0:34:34]** vemos que está cargando Alpine Linux, ¿vale? Y aquí estoy en Alpine Linux. Esto fue lo que yo instalé desde el principio y bueno, pues estamos en un sistema super minimalista, pero hemos conseguido acceder después de instalarlo y rehaciendo todo el sistema de arranque con el búnker de además el EVM y que

**[0:34:54]** todo se reconozca desde el arranque. Y ahí tendríamos los dos sistemas operativos corriendo de forma correcta y además en una partición cifrada. Como veis, es bastante sensible a cualquier detalle que nos podamos olvidar en la configuración. Realmente lo que estamos es dándole las instrucciones manuales desde la entrada de Alpine que hemos

**[0:35:12]** creado en Group para que sea capaz de abrir el búnker cifrado con Lux y a su vez encontrar la partición del LVM, el volumen lógico de Alpine. Es una caja dentro de caja y claro, desde el gestor de arranque tiene que saber hacerlo. Echa un vistazo a esta guía rápida en

**[0:35:31]** pantalla y busca el error que te está dando Group. Existen dos casos muy claros. Los que se pueden reparar en caliente, que es el grupo A, y los que necesitan más trabajo, o grupo B. Hay un pequeño tip que hay que tener en cuenta. Si ves un número como tal en el error o

**[0:35:45]** en el mensaje de group, intenta el grupo A. Si es un texto corto, entonces ve directo al grupo B. No borres particiones o reinstales sistemas operativos porque eso puede agravar el problema. Tu sistema probablemente sigue ahí y podrás recuperarlo o al menos los datos que contiene. Por lo menos lo

**[0:36:01]** vamos a intentar. Otro apunte, no importa si utilizas WiFi, BIOS o si tienes un disco cifrado con Luxe, Group te hablará con los mismos códigos. Lo que sí que cambia es la herramienta que utilizaremos para rescatarlos. Si es un problema de idioma, de configuración, utilizaremos el propio teclado. Y si ya

**[0:36:18]** es un problema más grave como de estructura, el disco está roto, mal instalado, entonces tendremos que utilizar un USB. Grupo A, solución en caliente. Los errores del grupo A ocurren cuando group funciona, pero no encuentra el camino. Sueles ver una línea de comandos group o group rescue. En este caso voy a iniciar Arch Linux en

**[0:36:35]** esta entrada de aquí y vemos que HD0 GPT9 no encontrada. Esto es que ha habido algún tipo de desconfiguración con las particiones. Típico problema cuando hacemos un uso de Garted para modificar o redimensionar particiones. Puede que algo se haya reconfigurado y no se haya indicado nada al gestor de

**[0:36:54]** arranque. La partición de Arch, la que no conocemos, pero bueno, ya sabíamos de otras veces, va a ser la partición número tres, pero para comprobarlo podíamos hacer un LS de HD0 GPT3 indicándole además la ruta boot. Vale, y ahí vemos, bueno, no nos dice mucho, sabemos que aquí debería estar Arch

**[0:37:14]** porque las otras son Windows, EFI y Devian. Set root HD0 GPT3 y hacemos un Linux boot root igual de SDA3 read y init rdsdi vale hacemos un boot y en principio vamos a poder acceder a Arch Linux cuando antes no podíamos. Inmediatamente cuando acabemos lo que tenemos que hacer es un update group,

**[0:37:44]** ¿de acuerdo? Aquí ya podría logarme y entrar. Este error, que es el error 22 suele ocurrir porque group es muy estricto con las numeraciones. Si borras una partición lógica, todo número cambia. Todas las de atrás suben un número, por ejemplo. Y group se pierde porque tiene referencias estrictas. Y no

**[0:38:01]** es que se haya borrado el sistema, es que el mapa de group no está actualizado, está apuntando donde no debe o no está bien referenciado. Y como veis, es posible con la tecla C indicarle un par de comandos a group y arrancar manualmente. Es como si sacáramos la manivela y lo hiciéramos a

**[0:38:16]** mano. El grupo B requiere de una solución elaborada. Ocurren cuando ha habido un error crítico, por ejemplo, instalar un Windows que ha pisoteado el sector de arranque del Linux o una instalación en la que los archivos de configuración o archivos esenciales se han escrito a medias. También redimensionamiento de particiones,

**[0:38:32]** kernels que se han podido corromper, etcétera. Si se te fue la luz cuando estabas actualizando algo importante, probablemente estés también en este grupo. Aquí necesitamos ayuda externa para al menos lanzar una sel y ejecutar una serie de comandos de reparación, pero es más fácil de lo que crees cuando

**[0:38:46]** entendemos exactamente qué es lo que estamos haciendo. Aquí directamente nos ha sacado una consola de group sin pasar siquiera por el menú de arranque. No hemos podido seleccionar ninguna entrada. Esto realmente es un error 17, es decir, que ha habido un cambio estructural en particiones o un cambio

**[0:39:01]** estructural de geometría grave que ha afectado a cómo group estaba, digámoslo así, referenciando las particiones y no entiende directamente. No hemos pasado ni por el menú de arranque, nos ha sacado a una consola de group o de group rescue como esta. En mi caso he forzado este error, el error 17, corrompiendo la

**[0:39:19]** primera parte de la tabla de particiones de Devian. Entonces, no solo falla debian, que ni siquiera vemos todo lo demás, ¿vale? Si hubiera sido otra de las particiones, el inicio de la partición de Arch, por ejemplo, pues veríamos el menú de arranque porque no es el sistema operativo principal.

**[0:39:34]** Entonces, ¿qué ha ocurrido? Group se ha cargado de forma básica, pero al intentar leer la partición de Devian para cargar el menú Cru.cfig, falla silenciosamente y como no tiene ningún tipo de instrucción al respecto, pues nos suelta directamente a la consola de group. Si hacemos un LS aquí, pues

**[0:39:51]** estamos viendo que hay particiones, de hecho están ahí todas, la uno, la dos, la tres y la cuatro en el disco HD0. Y ahora la diferencia es que si intentamos mirar dentro de Devian, era HD0 GPT2, nos dice que el sistema de archivos es desconocido. Y esto ya es un error

**[0:40:09]** estructural. Aquí no vamos a poder cargar a mano nada porque no tenemos siquiera acceso al sistema de ficheros. Entonces, desde aquí sí que necesitamos ayuda externa. no tenemos posibilidad de arreglarlo desde esta consola de group. Entonces, ¿qué debemos hacer? Debemos arrancar un sistema Linux desde un penrive, desde una memoria flash y desde

**[0:40:27]** memoria realizar el ritual de CH root, que lo vamos a ver en concreto ahora, y reparar el gestor de arranque. Esa distribución tiene que arrancarse en el mismo modo en el que está la máquina. Si es BIOS, BIOS. Si es UEFI, UFI. Si no, vamos a tener luego un problema a la

**[0:40:43]** hora de hacer el ritual. Generalmente las ISOs modernas utilizan ya un sistema híbrido que reconoce si estás en modo Wi-Fi o en modo BIOS. El firmware de la placa base va a detectar cuál de ellos es el correcto y va a arrancar de esa manera. Y esto también se puede forzar

**[0:40:58]** en la propia BIOS que tendrías acceso desde el inicio. Otro truco rápido es que lo podemos ver aquí directamente en la consola. Si tenemos GPT, lo más normal es que sea UEFI, ya que utiliza la tabla de particiones GPT. Si fuera en vez de GPT3, GPT2 fuera MS2, sería algo

**[0:41:15]** relacionado con la BIOS. Entonces, de un vistazo estaríamos comprobando qué tipo de sistema tenemos desde aquí. Entonces, yo voy a insertar un penendrive con Mint y lo voy a arrancar desde ese sistema operativo en memoria y desde ahí vamos a realizar el ritual. Vamos a ello. Vale, estamos en Linux Mint en memoria. Ojo,

**[0:41:32]** me voy a cargar una cell y aquí vamos a hacer un lsblk y aquí estemos viendo los dispositivos de bloques del sistema anfitrión o del sistema host, digamos. Es decir, el real, el que está instalado, ya lo conocemos, pero en tu caso, si no lo tienes claro o ha pasado

**[0:41:48]** mucho tiempo, pues tienes que tener en cuenta qué particiones tienes instaladas y qué sistemas puede haber en ellos. En este caso habíamos visto que SDA es EI SDA2 de 35 GB quizá por el tamaño, por la etiqueta, por el tipo de partición. Puedes deducir de qué tipo de sistema

**[0:42:04]** operativo hay instalado dentro. Eh, este era nuestro Arch y este SDA4 era nuestro Windows 10. BLKID te da algo más de información también, el tipo de sistema de ficheros, también alguna label, Arch, Win 10, pues son bastante descriptivas. Y en nuestro caso, como sabemos que está corrupta la

**[0:42:24]** tabla de particiones o la partición de devian, lo que tenemos que hacer es repararla. Voy a entrar como como root fsck. Extra partición de devian es un ext. Este chequeador del disco nos va a buscar los superbloques y va a intentar restaurarlos. ¿De acuerdo? Y ahora vamos a hacer el ritual de ch

**[0:42:47]** root. Esto te vale para multitud de ocasiones. En este caso, yo voy a entrar en una partición de Devian para intentar repararla, pero para eso vamos a hacer todo el ritual. Lo primero, reconocemos si nuestro sistema es UEFI o es BIOS. Vale, vamos a utilizar este comando simplemente ver si este directorio

**[0:43:06]** existe. Si existe entonces es que estamos en WiFi. Vale, primera cosa realizada. Ahora vemos el la geometría de nuestro disco y la partición que queremos montar nosotros es SDA2, ¿vale? Lo que vamos a hacer es hacer un mount de de SDA2 a directamente el directorio MNT. Y ahora hay que montar una serie de

**[0:43:26]** directorios importantes de un sistema a otro, ¿de acuerdo? Hacemos un lo podríamos hacer línea por línea, pero bueno, lo podemos hacer utilizando un bucle for directamente en la seld de bas que es más rápido. Montamos dev pts, procis y run. Y a esto hacemos un do mount de dólar y por

**[0:43:47]** cierto es un mount men b a barra mnt i es decir nos estamos llevando estos directorios cargados en memoria al montaje en MNT. punto y coma done. Ahora, si el sistema es UEFI, es recomendable hacer estos pasos a mayores. Vamos a montar la partición EFI, porque si luego realizamos algún

**[0:44:08]** tipo de modificación, como puede ser el caso en una actualización del gestor de arranque, pues necesitaremos que esté montada. Hacemos un mount de directamente dev SDA1 porque esta partición SDA1 es la partición fi de casi 1 gig MNT boot fi asegurar las variables fbi. Esto qué quiere decir? A veces dentro del ch root

**[0:44:32]** el sistema no puede hablar con la placa base y necesitamos este montaje extra, ¿vale? Mount, muy sencillo, mount - t fi bar fs fi bar fs de nuevo y le decimos dónde. En MNT SIS, directorio SIS firmwares. Vale, y ya por fin, ahora ya sí, tenemos todo dispuesto para hacernos ese

**[0:44:55]** teletransporte. Hacemos un CH root a MNT. ¿Y qué esperamos con esto? Vamos a hacer nuestro teleport, nuestro teletransporte a el sistema que estamos intentando montar con el ritual de CH root, es decir, en este caso es SDA2 donde tengo un devian instalado. Si hago esto, veis que me devuelve una cel de

**[0:45:14]** root y si hago un LS, pues estoy en lo que parece un directorio raíz de algo. Para saber que estamos en el correcto, yo voy a hacer un ls debot donde se ven los eh bueno, los nombres del kernel y en este caso Deban 13. Pues estoy en mi

**[0:45:29]** devian 13. En tu caso, pues lo puedes comprobar de esta manera o hay otras opciones. ¿Vale? Ahora, en mi caso, voy a hacer una reinstalación del gestor de arranque porque hemos tenido algunos problemas, ¿vale? Pero en tu caso puede ser esto o cualquier otra acción que tengas que hacer en el sistema al que

**[0:45:44]** por alguna razón no puedes acceder. Boot f. Aquí le estoy pasando los parámetros para que haga la instalación de cero. Boot loader. Vale, termina sin errores. Y ahora hacemos nuestro comando update group. Y con eso estoy regenerando el menú correctamente. ¿Vale? En el caso de EFI podríamos comprobar el orden. Vemos que el actual

**[0:46:11]** es el 006, está apuntando al 6 que es Linux Mint, nuestro CD RAM, pero el orden sería el 3, que es devian, el 5, otro gestor de arranque que hemos instalado y demás. Bueno, aquí lo podríamos definir, ¿vale? Si quisiéramos redefinirlo, pues haríamos unos o y le indicaríamos el

**[0:46:28]** orden que queremos, pues 1 separado por comas 003, el que fuera. ¿De acuerdo? En mi caso es correcto. Si tu caso es BIOS, hasta aquí no has tenido que hacer los pasos que he mencionado que son solo para UFI, pero si quisiéramos reinstalar el gestor de arranque habría que hacer

**[0:46:44]** un group install sin todo esto y directamente apuntándole al disco de SDA. ni SDA1 ni SDA2, no, directamente al disco, porque lo que hace Group Instal en un sistema BIOS es escribir en el Master Boot Record, es directamente en el sector de arranque del disco. ¿De acuerdo? Es la diferencia que tiene con

**[0:47:07]** FI. Y ya para terminar, los últimos pasos son exit. Y aquí me saldría del ch root, es decir, me teleporto de nuevo a una cell del sistema anfitrión, que en este caso es mint. Aquí estoy y hago un sudo, un mount de forma, digamos, adecuada y recursiva de todos esos

**[0:47:26]** directorios que montamos al principio para que se desmonten correctamente. ¿Vale? Esto desde directorio MNT hacia dentro había varios montados, pues con esto los desmonto todos y listo. Ahora solo queda reiniciar y ver que todo funciona correctamente. Vamos a reiniciar. Vale, reiniciamos y ya vemos nuestro menú de group recuperado. Vale, un

**[0:47:52]** detalle, si en lugar de nuestra partición del sistema operativo principal, en mi caso Devian, hubiera sido Arch, hubiéramos llegado hasta aquí sin notar ningún problema. Pero al intentar hacer un ingreso en Arch Linux, nos saldría ese error de que no encuentra la partición o nos sacaría a como hemos visto técnicamente aquí al

**[0:48:08]** menú o no nos dejaría avanzar. En ese caso no necesitas un penrive porque como tenemos otro sistema Linux desde el cual podemos hacer el ritual de ch root, no iríamos a debian y lo haríamos desde ahí haciendo el ch root sobre la partición de arch que es el que queremos reparar

**[0:48:24]** del mismo modo, simplemente cambiando las rutas adecuadas. Bueno, y con esto hemos cubierto algunos de los errores. Es imposible cubrirlos todos, pero espero que esto te ayude para intentar solucionar los tuyos. Si es un error liviano, digamos, del grupo A, lo vas a poder hacer probablemente desde la

**[0:48:39]** consola de group. ¿De acuerdo? Si es un error más grave, lo primero intenta saber qué es lo que ha pasado, cuál ha sido la última actualización, que es el último movimiento que se ha hecho en tu sistema operativo para intentar deducir que está fallando. Si has estado jugando

**[0:48:52]** con particiones, si has estado jugando con elementos del sistema operativo o de la geometría del disco que pueden hacer que falle estrepitosamente el arranque. De todas formas, el ritual de CH root y la reinstalación del group suele ser la forma de solucionar todos los problemas, ¿de acuerdo? Y una cosa muy importante, tus sistemas

**[0:49:12]** están ahí. Quiero decir, salvo una catástrofe muy gorda, que no suele ser el caso, puede haber algo que no está mapeado correctamente. Imagínate que group es un mapa, un mapa con las indicaciones a dónde tiene que iniciar cada sistema operativo. Si ese mapa no se actualiza, porque los sistemas

**[0:49:28]** operativos cambian, cambian su localización o cambian su forma de referenciarse, pues Group se pierde y te va a dar problemas. Y si esa de referenciación es demasiado profunda, como un cambio de particiones, un cambio de UUIDs o un cambio de referencias, pues el problema es más grave y hay que

**[0:49:44]** solucionarlo mediante un ritual de ch root a través de un penendrive o a través de otra partición que sí funcione correctamente. Si el cambio es más liviano, podemos sacar la manivela y directamente hacerlo a mano desde la consola de group, como hemos visto en los ejemplos anteriores. Sobre todo lo

**[0:49:59]** que no debes hacer es reinstalar sistemas porque puedes estar machacando o pisando lo que ya tenías antes y perder datos. Y con esto espero haberte ayudado en esta sección. En este bloque vamos a aprender a personalizar nuestro gestor de arranque. Vamos a probar las opciones disponibles, entender dónde podemos cambiarlas y

**[0:50:16]** también, ¿por qué no?, vamos a descargar temas oficiales predefinidos de internet para instalarlos en nuestro sistema. De primeras vemos nuestro menú group muy sencillo, con estilos muy básicos y con un fondo de pantalla. En este caso es de Devian XFCE que ha incorporado porque sí. Nosotros podríamos cambiar esto.

**[0:50:32]** Vamos a entrar directamente a nuestra máquina Devian. El cambio más directo y el más rápido suele ser cambiar ese fondo de pantalla o fondo de group por una imagen que podamos descargar de internet. Yo me he bajado esta de aquí con unas dimensiones adecuadas para, bueno, mi escritorio. Y lo que tenemos

**[0:50:49]** que hacer es muy sencillo. Vamos a copiarnos esta imagen a el directorio Boot Group porque ahí, bueno, es lo mejor para evitar problemas. y lo vamos a mover a boot y lo voy a llamar bckc.png. Un detalle sobre el formato, es mejor que sean formatos PNG porque están

**[0:51:07]** mayormente soportados por group. Pueden ser JPG, pero tienen bastantes limitaciones. En cuanto al formato del fichero en sí, a la compresión JPG, algunos son soportados, pero no todos. Entonces, en ese caso, si tienes una imagen JPG, la puedes convertir a PNG fácilmente con GIM o con cualquier otro

**[0:51:22]** programa o software de edición de imágenes. Pero bueno, en este caso siempre mejor utilizar PNG, ¿de acuerdo? Me la copio allí. Y ahora vamos a actualizar nuestro default group y la instrucción que tenemos que darle es group background, la ruta absoluta, bootc.png. Aquí tiene que estar la ruta exacta o

**[0:51:43]** vamos a tener problemas después, no la va a encontrar. Y además vamos a cambiar el GFX mode, porque aquí le podemos indicar el tamaño que queremos que tenga nuestro menú de group. Eh, porque la resolución de la imagen puede no coincidir con la que group tiene y en

**[0:51:58]** este caso puede no cargarla. Entonces, lo que le hacemos es darle la resolución de nuestro monitor. Mi caso es 1920 por 1080. guardo, hago un update de group, lo construyo, nos ha encontrado la imagen que le hemos añadido y en principio si reiniciamos directamente deberíamos ver el fondo de pantalla que

**[0:52:17]** le hemos incluido. Vale, ahí lo veríamos. Es un cambio muy sencillo, pero muy notable. Si en vez de esta imagen, pues otra, la que nosotros queramos. Y ahora vamos a ver las opciones de configuración que nos ofrece group. Están extraídas del manual y las he aplicado directamente sobre nuestro ETC

**[0:52:32]** default Group. y vamos a ir una a una comprobando qué hacen, ¿vale? Y luego lo probaremos eh actualizando group y viendo el resultado en el reinicio. La primera, Group Default indica el sistema operativo o la entrada por defecto. La podemos numerar de cero en adelante o podemos proporcionar el nombre exacto de

**[0:52:50]** la entrada o en este caso la palabra reservada saved que me va a indicar aquel que ha sido utilizado la última vez. Save default depende de default. Si default es save y está a true, group recordará siempre la última elección. Group time out 5, pues es la espera de

**[0:53:07]** cinco segundos que tiene la pantalla de group antes de entrar en la entrada que esté seleccionada. Podemos ponerla a cualquier número de segundos, podemos ponerla a cero, que es arranque instantáneo, o la podemos poner a -1, que es espera infinita. Va a esperar a que el usuario introduzca la entrada que

**[0:53:23]** quiere. Group Timeout style, si está al valor menú, lo que me va a mostrar es precisamente el menú de group que conocemos, pero tiene varios valores. Se puede poner a hidden o a countdown y lo que va a hacer es ocultar el menú entero, salvo que pulses la tecla ESC.

**[0:53:38]** Group Distributor lo que permite es, aparte de poner un literal como tal, va a poderse ejecutar un comando que, pues, por ejemplo, indique la versión del sistema operativo concreto, el SBA release o alguno similar para poder tener algo más descriptivo en las entradas del menú. Group Command Lline

**[0:53:55]** Linux default, en este caso está Aquiet Splash, son parámetros que se pasan al kernel, en la línea de carga del kernel y son siempre los mismos para cada entrada de group. Es decir, aquí estamos replicando Quiet Splash. Quiet me va a ocultar todos los mensajes durante el arranque hasta el login. Así evitamos

**[0:54:12]** que la pantalla se llene de texto y Splash me va a mostrar probablemente la distribución o el logo de la distribución que se está cargando. Group Commandline y Linux, pues lo mismo, serían más órdenes que se pasan en esa línea al kernel. En este caso, ninguna más. Group terminal output es donde se

**[0:54:27]** va a dibujar el menú. En este caso, GFX Term es lo que necesitamos. Lo necesitamos para ver imágenes y temas que explicaremos después. Group GFX Mode es la resolución de pantalla. Group GFX Paylot Linux con Keep se mantiene la resolución no solo para el menú de group sino cuando cargamos el kernel de Linux.

**[0:54:45]** Group Background pues sirve para cargar una imagen. Lo acabamos de ver anteriormente. Existe otra que no está aquí que es group theme del tema. Lo veremos después cuando veamos los temas descargados. Group Disablea Prober. Lo hemos visto en los anteriores bloques. Lo que hacemos aquí es decirle que haga

**[0:55:00]** o no haga una búsqueda de otros sistemas operativos en todos los discos, ¿vale? Eso va a generar entradas de forma automática. En este caso está a false, con lo cual está activo. Daros cuenta que es group disable. Si está a false es que no está deshabilitado, con lo cual

**[0:55:15]** está activo. Group disable submenú a yes lo que me hace es eliminar cualquier tipo de submenú. Por razones históricas a veces se agrupan determinados kernels antiguos o versiones anteriores de Linux en submenús dentro de group. Con esto eliminamos esa opción y no aparecerían. Group disable recovery igual a true. Si

**[0:55:33]** os fijáis, eh, a veces se generan en group algunas entradas que son tipo modo de recuperación del sistema operativo X. Bueno, pues si lo ponemos a true aquí no las necesitamos, no las queremos y no aparecerán en el menú. y Preload Modules eh precarga módulos posiblemente necesarios como part GPT para

**[0:55:51]** particiones de tipo GPT, MS2, FAT para un sistema de ficheros, es decir, y también pues podríamos encontrar algo tipo Lux o Cryptodisk, LVM, todo esto es necesario precargarlo para asegurarnos de que Group entiende lo que le vamos a pedir después cuando accedamos a una de las entradas de menú. Entonces,

**[0:56:09]** directamente hacemos un update group para leer ese fichero de configuración. Aquí genera nuestro fichero config final de group y ahora simplemente cuando termine lo único que hacemos es reiniciar para ver los cambios. ¿Vale? Bueno, pues estamos viendo algunos cambios, otros no son apreciables. E hemos cambiado la imagen

**[0:56:28]** de fondo y luego el menú se ve un poquito mal ahí arriba. Y como veis, eh desde las opciones básicas de group no hay opción a hm crear, digamos, un aspecto muy distinto del menú group típico años 90. Eh, lo que tenemos que hacer es utilizar otro mecanismo que sí

**[0:56:47]** que ofrece group, en el que se ha extendido bastante, que es la utilización de temas. Y aquí sí vamos a ver mucha diferencia, muchos estilos, mejoras estéticas bastante aceptables. Y vamos a ello. Cuando descargamos temas, hay que tener cuidado de dónde los descargamos, siempre de fuentes confiables. En este caso, una de ellas

**[0:57:05]** es genomenlook.org. Y aquí encontramos bastantes temas que podemos utilizar en nuestro group. En group Themes vamos a encontrar una selección de ellos que en principio están probados y bueno, no contienen ningún tipo de código malicioso, ¿de acuerdo? tenemos muchos y son descargables directamente de esta web. En GitHub también hay bastantes

**[0:57:25]** repositorios de otros creadores que también se han dedicado a crear el tema en group y podemos seguir sus instrucciones y descargarlos. En este caso, yo voy a descargarme este que es bastante recomendado y bastante utilizado de forma general y vamos a ver cómo se instala. Nos lo descargamos como

**[0:57:41]** un zip. Yo ya lo tengo descargado. Hacemos una descompresión y nos genera esta carpeta, nuestra carpeta descargas. Bueno, vemos que hay varios ficheros y también vemos que existe un scriptinstall.sh. En la propia página nos indican las instrucciones para ejecutarlo, que es esto de aquí. Directamente lo podemos ejecutar así.

**[0:58:00]** Nosotros vamos a utilizar el tema tela en color, en la resolución que tenemos. Bueno, y aquí hace una serie de acciones él solo. ¿De acuerdo? Vemos que esto es una actualización de group. Me imagino que ya haya copiado esto al directorio group donde tenga que incluirlo y ya

**[0:58:16]** estaría instalado. Vamos a reiniciar sin más y vamos a comprobar que se ha aplicado el tema. Bueno, pues ahí lo vemos, un tema bastante minimalista con las entradas de Devian, Windows, Arch. Bueno, estas ya podíamos haberlas eliminado también modificando el fichero. Y abajo, fijaros, nos salen opciones para el

**[0:58:34]** intro, para entrar en la entrada que seleccionemos, una E para la configuración, en este caso, en este caso la entrada de Arch Linux. Volvemos atrás y la tecla C para entrar en la consola de group. Vamos a instalar otro simplemente para ver la cantidad de cosas que se pueden

**[0:58:50]** conseguir con un tema de group. H este de aquí. Vamos a dar a files, nos descargamos el tar y después simplemente seguimos los pasos de instalación del autor. En este caso nos indica que hay que copiarlo a esta ruta y hay que actualizar nuestro default to group con

**[0:59:07]** esta regla group them y indicarle dónde está la ruta al lo que es el el tema txt que necesita para cargar este tema. Y por último, actualizar group, como hicimos antes. Nos descargamos ese tar, lo descomprimimos aquí mismo, hacemos una copia, bueno, de forma recursiva de el directorio CBER XS, que es el tema, a

**[0:59:28]** Boot Group Themes, que es donde nos decía que teníamos que copiarlo. Añadimos esta línea, group theme, hasta la ruta absoluta Bootgoup Thims cyber exs y luego añadimos este them.txt. Esto es siguiendo las instrucciones del autor. Y ahora directamente lo único que hacemos es hacer un update group. Se regenera. Por aquí nos indica que se

**[0:59:54]** ha encontrado el tema. Y fijaros, nos ha encontrado el de tela porque está al final del fichero. Este lo tengo que comentar, que es el tema anterior y vamos a dejar solamente el cyber XS. Lo guardo. Vuelvo a generar group. Vale, y ahora sí nos está encontrando el

**[1:00:12]** tema que queremos, ¿de acuerdo? Y ahora nada, simplemente cuando termine pues vamos a reiniciar y ver el resultado del nuevo tema. Bueno, y aquí lo tenemos, un poco más Cyberpunk de hacking de Viangenu, Windows y Arch Linux. De acuerdo, por supuesto, funcional. Si echamos un vistazo la estructura del

**[1:00:37]** tema, bueno, pues vemos varias carpetas de iconos. Eh, aquí, bueno, estamos viendo que de alguna forma mapea los principales sistemas operativos a un icono Debian, Chrome OS, CentOS y demás. Luego vemos también la imagen de background que acabamos de ver eh funcional dentro de nuestro menú de group. Algunas otras imágenes por aquí

**[1:00:57]** en PNG y luego realmente tenemos un archivo maestro que es este them.txt txt, que si lo vemos desde aquí, pues vamos a ver cómo son las instrucciones que hay que dar para crear un tema en group. Y bueno, una serie de instrucciones eh que de alguna manera permiten el crear ese menú en esas

**[1:01:17]** condiciones. Boot menu, los tamaños de los iconos, la altura, la anchura, crear un tema se sale del objetivo de este tutorial, pero bueno, podría ser un buen ejercicio a futuro. Y con esto concluimos la personalización de group. Eh, con las opciones básicas de group es que no hay color con respecto a cómo se

**[1:01:35]** puede cambiar utilizando un tema. Puedes crear tu propio tema partiendo de uno ya hecho que más o menos te guste y puedes jugar con estas variables o eh utilizar uno que ya exista y que te llame la atención. No tiene más. Y terminamos este bloque de personalización y espero

**[1:01:49]** que te haya servido. Vamos al siguiente. Y ahora vamos con algunas funciones avanzadas de group que quizás no conocías. Vale, para este primer paso vamos a descargarnos una ISO rancable desde la página de Gparted. Podría ser cualquiera, podría ser Clonzcilla, podría ser incluso una imagen de otra distribución que arranquemos desde una

**[1:02:07]** ISO. En este caso, bueno, esta es una utilidad interesante tener a mano cuando andamos modificando particiones del disco o lo hacemos de manera habitual o incluso como un sistema de rescate en caso de catástrofe, ¿vale? De aquí se descarga de la página de downloads y eh yo la tengo aquí descargada ya.

**[1:02:24]** Gepartit. Lo que vamos a hacer es crearnos un directorio en nuestro directorio boot que se llame ISO y nos lo vamos a copiar allí. Y ahora vamos a crear una entrada para esta ISO en nuestro menú desde nuestro script 40, si recordamos que era 40/ custom. Recordamos que estaba en group D

**[1:02:47]** etc. Y aquí teníamos un 40, ¿vale? Aquí al final podemos agregar una entrada y lo vamos a hacer de la siguiente manera. Vamos a llamarla así. Menú entry, Garted leave ISO de rescate. Y ahora vamos a indicarle las instrucciones. Garted.O. Eso por un lado. Por otro hay que hacer

**[1:03:04]** un montaje. Loopback. Utilizamos HD0 para referirnos al disco en el que estamos. HD0 es el disco actual, no hay más en esta máquina. Y GPT2 hace referencia a Devian, la partición de Devian. Y aquí dentro simplemente pues sería esta ruta. La podemos referenciar con una especie de dólar como hace bas y

**[1:03:25]** le decimos ISO file, que realmente es el nombre de una variable. ¿Vale? Y ahora hacemos la instrucción de carga del kernel. Find ISO y esta es la instrucción principal y la más importante. Y ISO file de nuevo a esa variable. Y por supuesto, no nos olvidemos de initrd.

**[1:03:50]** Hago un update group, reconstruyo. Vamos a seguir trabajando en el tema que vimos en la parte de personalización. No haría falta más que reiniciar. Bueno, vemos que se ha generado una nueva entrada llamada Harted ISO. Cuando yo hago intro y selecciono, va a cargar esa ISO tal cual, tal cual la hemos

**[1:04:13]** especificado, ¿vale? Y aquí estamos viendo que está cargando precisamente GParted. Vamos a esperar hasta el final para ver que efectivamente carga. Además carga un escritorio muy minimalista, muy feoncho. Bueno, aquí hay varias opciones de configuración y bueno, aquí vemos que nos ha cargado Garted, ¿vale? tendríamos una opción de

**[1:04:34]** rescate. Aquí vemos las particiones como ya las habíamos visto en los otros módulos, en los otros bloques. Y bueno, tendríamos esta utilidad o cualquier otra accesible desde nuestro menú de group. Otro apunto interesante es que nuestro menú de group ahora mismo no tiene ningún tipo de seguridad. Podemos

**[1:04:51]** incluir una contraseña para evitar precisamente lo que voy a hacer ahora. Si otra persona accede a nuestra máquina, inicia la máquina en sí y accede al menú de group utilizando la tecla E, aquí va a poder cambiar de manera directa la línea en la que se carga el kernel. Si lo ejecutamos de la

**[1:05:06]** siguiente manera, yéndonos al final, ahí vemos un raid only, lo vamos a cambiar a read para que se cargue el sistema con permiso de lectura y escritura. Y al final vamos a decirle un init igual bin sh o binbas. Lo que pasa es que binas no está siempre disponible. Bin

**[1:05:27]** sh. Si hago un control X para guardar y salir en lugar de cargar devian, fijaros lo que ocurre. Vale, me está devolviendo una sel. Si hago un juai soy rot y lo peor de todo estoy en la partición de Devian que es mi partición principal. Ahí lo vemos. ¿Qué ocurre?

**[1:05:49]** Que cualquier persona desde aquí con permisos de root podría cambiar cualquier cosa en mi sistema operativo. Para eso está la opción de group de incluir una contraseña por delante. Vamos a ver cómo se hace. Vamos a realizar una serie de pasos. Vamos a utilizar group MKWD en PBKDF2, que es el algoritmo

**[1:06:08]** decifrado. Y si hago esto, me indica una contraseña. Yo voy a introducir una, me pide que la reintroduzca, ¿de acuerdo? Y sale este has, tenemos que copiar todo este hash sin dejarnos ningún carácter, con mucho cuidado de inicio a fin. ¿De acuerdo? Yo voy a darle aquí a copiar desde crew.Pb PB

**[1:06:30]** todo esto hasta el final. Ahora, eso sí no lo he comentado, pero lo vamos a hacer de forma inteligente, es decir, vamos a dejar que cualquier persona pueda seleccionar cualquier entrada del menú. No queremos que la contraseña salte antes del menú de group, sino cuando alguien realmente está intentando

**[1:06:44]** acceder a esa tecla E y intentar modificar las opciones de carga de cada entrada de group. Entonces, ahí será donde debe saltar el bloqueo. La primera que vamos a modificar es nuestra entrada de GPED. Luego vemos el resto, ¿de acuerdo? Aquí simplemente lo que tenemos que hacer es esto. Set superusers admin,

**[1:07:04]** un nombre de usuario. Admin, está bien. Password PBKDF2 admin. Y ahora espacio y el hash que habíamos copiado antes. Eso es. No puede faltar ningún carácter, ¿de acuerdo? que empiece por group y el resto. Guardo y salgo. Y ahora vamos a ver el resto de particiones, la de D devian, la de Arch

**[1:07:23]** y la de Windows. Para esto tenemos que editar el fichero 10 de ese mismo directorio, ¿de acuerdo? 10 Linux. Y aquí estamos buscando unas líneas en concreto. Para ayudarnos antes de editar nada, yo voy a utilizar Grab para buscar la frase menú entry. Tenemos dos en dos líneas, la 140, que es la referente a

**[1:07:44]** uno de los sistemas operativos. y la otra en la 142. ¿Vale? Entonces, bueno, más o menos sabiendo eso, nos vamos, ¿vale? Aquí estarían las dos y lo que tenemos que hacer es simplemente añadir antes de este class hay que indicarle guion gu un restricted. Esto va a hacer

**[1:08:01]** que solamente salte la contraseña en esta entrada del menú cuando intentamos darle a la e dentro de esa entrada de menú. ¿De acuerdo? Y lo mismo en la otra. Si tuviéramos más entradas de menú, pues habría que modificarlas todas. ¿De acuerdo? Guardo y hacemos nuestro update group. ¿Vale? Y ahora simplemente reiniciamos

**[1:08:23]** para comprobar que los cambios son efectivos. ¿Vale? Vamos a intentar hacer lo mismo en Devian, por ejemplo, hacemos una E y aquí veis que me está pidiendo el nombre de usuario. Si yo le digo admin y le digo la contraseña, me va a dejar trabajar aquí. Evidentemente, si yo fallo con la

**[1:08:42]** contraseña o el usuario, no me va a dejar pasar. Me devuelve al menú de group, lo cual está muy bien. Aquí lo mismo y en todas ellas. Y así hemos añadido una capa de seguridad por delante, no para alguien que quiera entrar de forma normal, porque yo de

**[1:08:58]** forma normal puedo acceder, sino para alguien que quisiera cambiar la entrada del menú para, por ejemplo, lanzar una cell con permisos de root, cosa que es bastante peligrosa. Imagina que estás en Linux compilando un kernel o renderizando un vídeo, pero necesitas entrar a Windows un momento para revisar

**[1:09:13]** un documento o echar una partida. No quieres cambiar la prioridad de tu gestor de arranque para siempre. Simplemente quieres que en el próximo reinicio entremos directamente a Windows y luego se restablezca como estaba. Editamos etcultemos que asegurar de que la opción group default saved está activa. Vale, en mi

**[1:09:30]** caso ya la tengo activa. Reconstruiríamos group con update group. Y ahora simplemente para el comando que vamos a ejecutar, estamos buscando un comando concreto. Vamos a utilizar grab de menú entry o de submenú de el fichero group.cfg, 12 FG, el que no podemos tocar porque lo que estamos buscando es

**[1:09:49]** simplemente el nombre que le da para poder lanzarlo desde nuestro comando. Aquí tenemos esta, pero nosotros necesitamos este. Este es el menú entry, ¿de acuerdo? Voy a copiarme el nombre, tal cual sale aquí con incluso el onde dev sd3. Copiar. Y ahora el comando que estamos buscando es

**[1:10:09]** este sudo o en este caso root. Hacemos un group reboot. Lo ponemos entre comillas dobles y a continuación con un ampersan doble reboot. Esto qué va a hacer? Pues me va a indicar que cuando hagamos un reboot, esta opción me va a guardar la opción Arch Linux para ir a arch directamente y

**[1:10:28]** luego hacemos un reboot desde aquí. ¿Vale? Si lo ejecuto ahora, pues nos lo haría, pero quiero hacer un paso previo antes, que es añadirme esto a un alias. Yo me lo copio, me vengo a mi usuario, que es con el que normalmente trabajo, no trabajo como root. Voy a editar mi

**[1:10:42]** fichero BAS RC para incluir un alias tal que así que se llame to arch para ir a arch igual. Y aquí voy a incluir el comando que hemos visto. En este caso tengo que tener cuidado con las comillas, así y así. Eso es. Entonces, con esto creamos un alias que cuando yo

**[1:10:59]** lo use, pues me va a ir directamente a Arch y en Arch podría tener el mismo comando con el nombre correcto de, por ejemplo, Devian, que sea tu Devian. Y haríamos lo mismo de una forma directa. Ahora lo vamos a ver en acción, pero tenemos que hacerle sudo por delante,

**[1:11:13]** ¿de acuerdo? es un comando del sistema y tenemos que hacerlo así con sudo. Hacemos un source, hacemos un alias, pues vemos que ya está creado con sudo por delante y eh directamente ejecutamos toarch. Me pide la contraseña. Aquí estamos igual. Voy a hacer un export del paz para evitar ya el

**[1:11:33]** problema. Esta máquina estaba sin configurar, pero bueno. Vale. Y ahí vemos que está funcionando, está cargando y nos tiene que meter directamente en arche. ¿Veis que se ha seleccionado la entrada y sin tocar nada esos 5 segundos corren y me está llevando a Arch? Y bueno, es un pequeño detalle que se

**[1:11:52]** puede configurar para tener estas opciones así más a mano. Sí es verdad que nos movemos bastante entre distribuciones. Y con todo esto, amigos, cerramos el círculo. Tenéis todos los comandos escritos y todos los ficheros en el enlace que hay en la descripción del vídeo. Hemos pasado de lo más oscuro los

**[1:12:09]** errores de group en el arranque, el temido prompt entender con creces el software que primero toca tu sistema. Si habéis seguido el tutorial completo, ahora mismo groupele con un menú, es una herramienta de precisión que entiendes cómo funciona. La próxima vez que os topéis con una pantalla negra de group ya no será un

**[1:12:27]** motivo para el pánico. También recordar que romper cosas en Linux es la mejor forma de aprender a arreglarlas y hoy hemos aprendido a arreglar unas cuantas. Si te ha servido, dame un like y suscríbete. Os leo en comentarios y nos vemos en el próximo.

