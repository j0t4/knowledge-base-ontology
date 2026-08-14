---
type: raw-transcript
title: "Systemd-boot Guía Total"
youtube_id: hIcwbHWp_bc
url: https://www.youtube.com/watch?v=hIcwbHWp_bc
slug: systemd-boot-gua-total
published: "2026-03-10"
duration: "1:16:13"
fetched_at: 2026-08-07
immutable: true
---

## Transcript

**[0:00:00]** Rápidamente, si has roto tu gestor de arranque system debot, tienes un kernel panic o algún error similar del cual no puedes salir, vete directamente a este minuto del vídeo, porque allí voy a intentar ayudarte a que recuperes tu sistema de arranque lo antes posible. Este es el segundo tutorial profundo

**[0:00:16]** sobre la serie de gestores de arranque. El anterior fue Group y en este analizamos System D boot, el rápido y directo gestor de arranque de System D. De la misma manera que el tutorial de group, he dividido este en cuatro bloques iguales. El primer bloque explica la configuración de system de

**[0:00:31]** eboot, es decir, todas las tripas del gestor de arranque para entendernos y lo instalamos en un sistema triple boot, es decir, en un Linux Arch, un Devian y un Windows 10. En un segundo ejercicio hacemos una migración de un sistema que ya está utilizando group como gestor de

**[0:00:46]** arranque a uno que tiene System Debut como nuevo gestor de arranque. Y por último, vamos a utilizar una característica única de este gestor de arranque, lo que algunos consideran el futuro del arranque de Linux, que son las Uki Unified Kernel Images. Veremos un poquito más de esto en ese punto. El

**[0:01:04]** segundo bloque son situaciones de emergencia. Hay tres niveles de error y te enseño cómo deducir dónde estamos, en qué punto ha fallado y cómo podemos solucionarlo. El tercero es personalización. System debot. Honestamente es minimalista. Tenemos pocas opciones de personalización, sin embargo, allí las recorreremos y veremos de las que disponemos. Y el cuarto son

**[0:01:25]** funciones avanzadas. Enumeraremos algunas de las funciones avanzadas que tiene gestor de arranque system de boot, como el reconocimiento de particiones mediante el GUID o el ID de una partición, la cuenta atrás en el número de reinicios de una entrada del gestor de arranque que no está funcionando correctamente y veremos cómo maneja

**[0:01:42]** System Debot el arranque de un Devian instalado en una partición cifrada con Lux. Este es el bloque dirigido a los que os gusta urgar en las tripas de Linux para aprender el máximo posible. Así que bienvenidos. Ya vimos en el canal, en el otro tutorial, cómo dominar Group, el gigantón que lleva años con

**[0:01:59]** nosotros. Pero hoy vamos a dar un salto grande, vamos a hablar de System de Boot. Por comparar y entendernos, Grou es como una grúa de alta capacidad. Tiene sus poleas, sus engranajes, sus estructuras, pero es lenta de montar y además compleja. System D, en cambio, es como un ascensor. Va a aprovechar el

**[0:02:17]** hueco que ha dejado el arquitecto del sistema, en este caso la WEFI o la BIOS. y su única función es transportarte al piso que tú elijas pulsando un botón. Entras, pulsas el botón y de la forma más limpia y rápida ya estás allí. System de Boot es un componente oficial

**[0:02:34]** del proyecto System D, pero originalmente era un proyecto independiente llamado Gamy Boot. En 2015 el equipo de System D lo absorbió para integrarlo completamente en su ecosistema. Una de las ganancias de esto es que tu sistema no esté completamente ciego con respecto al arranque. Gracias a que es parte de System D, podemos

**[0:02:52]** pedirle, por ejemplo, mediante un comando la terminal que reinicie a otro sistema, por ejemplo, Windows, o que el propio sistema mida si el arranque ha sido exitoso y si no, vuelva atrás automáticamente. Es una sincronización que Group, al ser un ente independiente nunca puede alcanzar de forma nativa.

**[0:03:08]** System debot no es un sistema de arranque pesado, todo lo contrario. Podríamos simplificarlo diciendo que es simplemente un gestor de menús de la UEFI y es muy muy ligero. ¿Dónde vive este gestor? Todo ocurre en una partición especial del sistema, la partición EFI, la conocemos del tutorial anterior. EFI o ESP es una partición

**[0:03:27]** especial que se crea en sistemas UEFI al principio del disco y está en FAT 32. Almacena los cargadores de arranque Efi y otros ficheros que son necesarios para el arranque. Y esto ya impone una restricción. System debot solo está disponible para sistemas UFI. Si tu placa base es BIOS, no vas a poder

**[0:03:45]** usarlo. En esta partición Ei, normalmente montada en/efi oot, residen los archivos de configuración de system de boot. La configuración principal se almacena en loader.f, un archivo diminuto, de verdad, con muy pocas opciones, en el que le decimos cuánto tiempo tiene que esperar y qué sistema operativo arrancamos por defecto. Y

**[0:04:03]** luego tenemos otros archivos punto conf que pueden ser los botones de nuestro ascensor, es decir, las entradas de nuestro menú. Cada sistema operativo tiene su propia ficha de texto. ¿Quieres añadir un nuevo sistema en Linux que has instalado en otra partición? Creas un fichero de cinco líneas de texto, lo

**[0:04:18]** guardas y a funcionar. Y también voy a hacer mención a las Unified Kernel Images o las UKIS que hablábamos al principio. Son ficheros que lo engloban todo. Es un paquetizado de varias cosas necesarias para el arranque. Todo esto se empaqueta en un único binario con extensión. FIFI. Se almacena en una

**[0:04:35]** carpeta específica donde System Debot lo va a reconocer al instante. Las veremos más detenidamente al final de este bloque. En este escenario vamos a instalar todo absolutamente desde cero. Va a ser un triple boot entre Windows 10, Linux Arch y Devian. Veremos cómo disponer de las particiones del disco,

**[0:04:52]** la partición EFI y también otra llamada partición extendida que nos hará falta por una serie de razones. Vamos a instalar el gestor de arranque system debot y vamos a crear las entradas a mano y lo vamos a instalar todo desde cero paso por paso sin que nuestro sistema haya sido gobernado inicialmente

**[0:05:08]** por otro gestor de arranque distinto. ¿Vale? Tenemos una máquina UEFI con un disco duro de unos 70 GB aproximadamente donde vamos a instalar tres sistemas operativos. Windows 10, en este caso ya la he instalado. Ahora entraremos al detalle y necesitaremos espacio también para Arch y para Devian. Devian lo vamos

**[0:05:25]** a instalar con una opción de experto en su propia partición para evitar que instale group y vamos a instalar system de boot desde ahí. Y por último, Arch tendrá su propia partición a la derecha del todo del disco. Como vemos aquí, hemos instalado Windows 10 en todo este

**[0:05:40]** disco de 70 GB y como veis ha tomado absolutamente todo el disco sin dejar espacio para nada más. Son 128 MB que Windows se reserva para realizar operaciones en disco. Y por último, la partición Windows C, que es la partición principal de Windows C2 pun donde reside el sistema operativo Windows. Entonces,

**[0:05:59]** tenemos dos problemas. El primero es que Windows ha tomado la totalidad del disco y necesitamos hacer espacio para los dos Linux que vienen detrás. Y el segundo problema es que la partición FI es demasiado pequeña, son 100 MB. System debot necesita que los kernels de Devian residan en la misma partición EFI. Cada

**[0:06:17]** kernel de Linux junto con su init RAM FS, tanto de Devian como de Arch MB que sumados van a sobrepasar los 100 meg seguramente. Entonces tenemos dos opciones. La primera es el camino difícil. Utilizamos herramientas de particionado para ensanchar la partición ei de 100 MB a al menos 1 GB hacia la

**[0:06:39]** derecha, lo que implica mover la partición de Windows también hacia la derecha o hacerla más pequeño a la vez que recortamos por detrás para incluir el Devian y el Arch. Mover particiones de Windows es bastante arriesgado y es la ruta que puede generar más problemas después. Y la segunda opción, el camino

**[0:06:56]** oficial según System D. Dejamos la partición fi tal como está, que se apañe con Windows, pero creamos una segunda partición de arranque, una partición extendida llamada Xboot LDR Xboot Loader. Esa partición de 1 GB nos va a permitir funcionar como una partición extendida de la I original y ahí sí

**[0:07:15]** vamos a poder incluir nuestros ficheros de Devian y de Arch. Entonces vamos a ir con esta opción oficial y vamos a preparar el terreno. Entonces ya directamente desde aquí lo que vamos a hacer es reducir la partición de Windows. Hacemos un botón derecho y hacemos un shrink volume, que significa

**[0:07:31]** encoger el volumen. Vamos a reducirla 30 GB, por ejemplo. Vamos a crear esa partición fi extendida, Xboot Loader, y vamos a crear un nuevo volumen simple de 1024 bytes. No le asignamos letra de unidad, tampoco formateamos este volumen, lo haremos después desde el instalador de Devian. Y terminamos. Vale, aquí está. ¿De

**[0:07:59]** acuerdo? Y con este layout vamos a iniciar nuestra instalación de devian. Voy a arrancar desde un penendrive o desde una ISO arrancable en el sistema para tratar el resto. Vamos a instalar Devian aquí y también vamos a dar formato a la partición nueva Xboot Loader. Vale, nos vamos a las opciones

**[0:08:16]** avanzadas y utilizamos Expert Install. Escojo español España, la opción del teclado y cargamos componentes de instalador desde los medios de instalación. Vale, aquí no seleccionamos nada, avanzamos y aquí va a proceder a cargar una serie de componentes necesarios. Vale, configuramos la red de forma automática. Si tuviéramos alguna

**[0:08:48]** necesidad, algún proxy o similares, pues podríamos hacerlo aquí, pero en mi caso es suficiente. Nombre de la máquina, devian. Nombre del dominio, ninguno. Configuramos unos usuarios. Clave de superusuario. Creamos una cuenta normal. Configurar el reloj. Detectamos discos. Tiene que detectar nuestro único disco de 70 GB. Y ahora vamos al particionado. Y esta

**[0:09:25]** parte nos interesa. ¿Vale? Y aquí sí hay que tener cuidado con las opciones. Nos vamos al método de particionado manual. Lo vamos a hacer todo completamente desde cero. Vale, aquí estamos viendo las particiones, ¿verdad? Tenemos el NTFS, esta es la partición de recuperación de Windows, la partición SP

**[0:09:46]** o FI que veíamos de 100 meg escasos, la partición reservada de Microsoft y tenemos la partición de 43 GB que es el Windows en sí. esta partición que es nuestra partición Xboot LDR, la partición extendida y el espacio libre. Hay que decirle que la partición ESP o FI no la utilice como partición del

**[0:10:08]** sistema FI porque si la utiliza Debean lo que va a hacer es machacar lo que hay ahí y actualmente hay información de Windows para su arranque y tampoco queremos eso, no utilizar, ¿vale? La partición de 1 gig Xboot loader, vamos a nombre, le vamos a dar un nombre. Hm. Le vamos a

**[0:10:25]** dar el nombre Xboot LDR y le vamos a dar a utilizar como no usar. Vale, esto también lo vamos a hacer después desde la consola del instalador de Devian. Terminamos. Y en el espacio libre tenemos que crear una partición para Devian. Vamos a crear una partición de 20 GB. Le vamos a dejar

**[0:10:45]** 10 archipio. La vamos a llamar de 13. Dejamos el sistema de ficheros X4 y esto tal cual está. La terminamos de definir, ¿vale? Y esos últimos 10 GB quedan para Archemos Arch en el siguiente paso. Vale, finalizamos el particionado y escribimos los cambios a disco. Se queja de que no hay ninguna

**[0:11:12]** partición. El instalador está diciendo, "Te vas a quedar sin el arranque, pero sabemos lo que estamos haciendo." Le decimos que no. Aquí nos avisa de que no hay una partición swap. Le decimos que no. y escribimos los cambios a disco. Vale, ahora instalamos el sistema base. Ahora va a tardar un rato en instalar lo

**[0:11:31]** que es el Devian base. Nos pide un kernel, le voy a decir el primero. Vamos a crear un init RAM FS con los controladores necesarios para esta máquina. Vale, ahora, ya que hemos terminado de crear el sistema base, eh nos indican las siguientes opciones. No vamos a instalar el cargador de arranque

**[0:11:51]** group. Aquí tenemos la opción de generar o crear el system de boot directamente desde Devian, pero no lo vamos a hacer. Vamos a continuar sin cargador de arranque. Nos da un warning, pero sabemos lo que estamos haciendo. Y podríamos terminar la instalación, pero no lo vamos a terminar. Nosotros

**[0:12:08]** queremos hacer una serie de pasos para instalar system de boot a mano. Para ello vamos a ejecutar un intérprete de órdenes. Vamos a instalar system de boot totalmente a mano. Además tenemos que copiar el kernel de Devian a la partición extendida que hemos creado en el paso anterior. Así System Debot podrá

**[0:12:25]** reconocerlos y mostrarlos en el menú. Ahora sí nos ponemos los guantes de cirujano. Entramos en la parte más técnica de este tutorial, pero verás que entendiendo lo que hacemos no tenemos nada que temer. Vamos a ello. Vale, ejecutamos el intérprete de órdenes, nos dice cómo volver. Si hacemos un exit

**[0:12:40]** desde el mismo, volveríamos al instalador, con lo cual no perdemos nada. Y aquí me voy a situar arriba. Vamos a hacer lo siguiente. Lo primero es utilizar ch root, montar los bindings para poder acceder a esa partición de Devian, partición que ya está montada, por cierto, en Target. Esto lo hace el

**[0:12:59]** instalador de por sí. Y aquí vamos a encontrar el kernel y el Init RAM FS y los vamos a mover a nuestra partición extendida Xboot LDR. Vamos a ejecutar los binds. Vamos a asegurarnos de que los directorios importantes como Deb, proc, SIS, etcétera, están debidamente montados. y asociados. Para eso hacemos

**[0:13:17]** un mount menos o bind de dev y lo montamos a target dev pts a pts rock. Toda esta información montada en memoria la estamos pasando a ese devian. Nos aseguramos de que los directorios principales que están trabajando en memoria están mapeados, ya que tienen información del hardware de esta máquina

**[0:13:38]** a ese devian. Vale, voy a copiarme etcresolve.com de la memoria, es decir, del instalador, vamos a decirlo, a etcresolve.com para llevarnos la información de la red que extrajo el instalador a nuestro Devian y que sea capaz también de resolver, porque vamos a necesitar realizar algunas instalaciones una vez

**[0:13:57]** estemos allí, ¿vale? Y con esto hecho, hemos hecho un pequeño ritual de ch root y vamos a hacer el ch root final, es decir, vamos a entrar a el sistema de vian como si estuviéramos en el mismo target y lo hacemos con una sell de base. Vale, ahí estaríamos. Este es

**[0:14:16]** nuestro sistema Devian. Como necesitamos instalar una serie de paquetes en este Devian tan limpio, tan pelado, me voy a llevar el repositorio de Devian a nuestro sources list. ¿Vale? Aquí he cometido un error. He incluido una roba ahí, no es necesaria. Guardo, salgo y volvemos. Y ahora sí,

**[0:14:37]** voy a hacer un aptate. Vale, vemos que está accediendo correctamente a los repositorios de Devian y vamos a hacer un aptal men i de system debot. Aunque no se ha quejado, vamos a montar las fiars, como hicimos en el tutorial de group para que no haya problema comunicarse con la fi o con nuestra

**[0:14:57]** UEFI, con nuestra placa base. Y ahora vamos a utilizar FD Disc para darle el formato correcto a la partición extendida. T. La partición que estamos buscando es la cinco, la seis, recordar que es Devian. La cinco es la que creamos desde Windows, que es Xboot Loader 5. Le damos

**[0:15:20]** el tipo o el alias y aquí lo va a entender cuando le pongamos Xboot LDR, porque no es un nombre que me he inventado, sino que existe como tal. Aquí lo hemos visto, ha transformado Microsoft Basic Data, que es como estaba, a Linux Extended Boot, que es exactamente lo que queremos, y hacemos

**[0:15:36]** una W para escribir en disco. Los cambios ya han sido escritos, ¿de acuerdo? La vamos a formatear a FAT 32 mkfs.vfat. Aquí no nos encuentra el comando. Tenemos que hacer otro aptal 2 FS Tools. Vamos a ejecutarlo y efectivamente nos lo ha creado como fat y vamos a utilizar el comando boot ctl

**[0:16:00]** estatus. Hablaremos del más adelante, es nuestro comando aliado para ver cómo está el arranque desde nuestra cel, ¿vale? Aquí abajo vemos que ha encontrado el Windows, ¿vale? Y ahora vamos a la parte del trasplante del kernel de Devian. Ya sabéis que tenemos que moverlo a esa partición extendida.

**[0:16:15]** Antes de nada, como tenemos ocupados varios directorios, barraboot y demás, vamos a hacernos una copia de los ficheros a una carpeta temporal en barra temp, a un fichero temporal que se llame vm Linux, así sin toda la registra de versiones. initrd. Ahora vamos a montar la partición extendida SDA5

**[0:16:38]** directorio boot. He tenido que copiármelos al directorio temporal porque íbamos a ocupar de SDA5 con boot y es que boot necesitamos que sea boot para el próximo paso que vamos a hacer. Y ahora directamente hacemos un move o movemos los ficheros que hemos movido a temp de temp. Y ahora por último

**[0:16:56]** instalamos el gestor de arranque. Para eso utilizamos los dispositivos de bloque, las particiones y cómo están montadas. Necesitamos montar la SDA2 en EFI. Creamos primero el directorio y después montamos en ella la FIFI. De hecho, si hacemos LSDI, vamos a ver aquí información que ya había de antes de

**[0:17:18]** Microsoft, ¿de acuerdo? Y ahora sí, hacemos un boot C oición ESP PA/FI para instalarlo en la FI. Nuestro gestor de arranque system de boot va a estar almacenado en la FI en la partición SDA2. Y también le pasamos el parámetro boot path a boot y le hacemos un install.

**[0:17:43]** Hasta ahí todo correcto. Y ahora, antes de reiniciar tenemos que crear la entrada de Devian. Si no, no vamos a ver este sistema. Vamos a crearlo en la partición extendida por si no estaba creado ya. Vamos a editar un fichero que se llame devian. Y esto estamos creando ese botón en el

**[0:18:02]** ascensor. Hacemos un devian 13, por ejemplo, Linux/VM Linux, tal como lo llamamos antes, el initrd. Imag y aquí no lo sabemos todavía, tenemos que meter el UID de la partición de T devian y al final read para que veamos luego todo el arranque. ¿De acuerdo? Esto lo voy a guardar aunque sé que

**[0:18:26]** tengo que volver. Y para encontrar la partición de Devian o el UD de Devian, lo tenemos aquí. Dev SDA6 que es la partición de Devian, está aquí arriba 577 12. Vuelvo aquí y voy a escribir ese UID con mucho cuidado. Vale, aquí lo he escrito. Hay que tener mucho cuidado de

**[0:18:43]** no equivocarse con un carácter porque si no después no va a poder encontrar la partición que debe abrir el kernel y vamos a tener un kernel panic en el inicio. Y ya por último tenemos que configurar el menú, el archivo puncig. o loader. Config que vimos al principio en

**[0:18:59]** la explicación de los switcheros de configuración de forma muy prematura, luego lo mejoraremos. creamos la carpeta si no existe EFI Loader, tener en cuenta que está en nuestra partición SDA2, es decir, el los 100 meg de ei fi junto con Windows. Y aquí vamos a hacer un nano a

**[0:19:18]** loader.comf. Y como vemos ya existía y había algo. Vamos a aprovecharlo. Time out. Vamos a darle 5 segundos en lugar de tres. Y console mode le vamos a decir max para que aproveche todo el máximo de el tamaño de nuestra resolución de pantalla. Y ya, ¿por qué no? Vamos a

**[0:19:34]** decirle que default sea devian.com, que es nuestro fichero de configuración que hemos definido en la otra partición. Como veis, son particiones distintas, pero una es la extendida de la otra y nuestro configurador lo va a entender y nuestro gestor de arranque también va a buscar allí. Vale, hasta aquí hemos hecho todos los

**[0:19:53]** pasos necesarios. Ahora voy a salir del ch root. Si hago un exit, me vuelvo al instalador de Devian. No olvidemos que seguimos ahí. Y de nuevo hacemos un exit para volver al instalador. Le voy a indicar ya terminar la instalación. Y ahora veremos si todos nuestros cambios han surtido efecto.

**[0:20:16]** Vale, vamos a reiniciar. Y aquí estamos. Este es nuestro primer contacto con System debot. Como veis, un menú minimalista en el centro de la pantalla con color negro y blanco y un selector sencillo de entradas Windows 10 y Devian 13. Como vemos, Devian 13 es funcional. Vamos a ver que termine. Y ahí está

**[0:20:46]** arrancando. Estoy viendo System D. Se ha redimensionado la pantalla y llegamos al login del sistema que hemos instalado desde el instalador realmente. Vale, estaríamos ahí. Yo definí un par de usuarios. Vamos a ver si consigo entrar. Voy a volver a probar con root. Vale, ahí estaría. Vale, este es nuestro

**[0:21:09]** sistema de vian base. Ahora podríamos instalar un interfaz gráfico, por ejemplo, pero vamos a hacer una cosa antes. Vamos a comprobar que funciona Windows y además después vamos a instalar Arch en la última partición que nos queda. Parece que Windows está arrancando de forma correcta. No debería haber interferencias entre un sistema

**[0:21:25]** operativo y el otro. En teoría, con esta instalación deben convivir el uno y el otro. Vamos a hacer un restart de nuevo, pero bueno, esta vez ya le voy a incorporar el pincho o la imagen de Arch. Vale, voy a iniciar desde el pincho y vamos a instalar Arch. Como veis, Arch

**[0:21:45]** también tiene un system de boot de inicio. Vamos a esperar que inicie Arch. Recordar que estamos arrancando desde memoria. Todavía no hemos instalado nada, pero tenemos que utilizar una última partición. Vamos a utilizar CF disc de dev SDA para configurarnos la partición de 10 GB que nos queda al

**[0:22:07]** final este free space. Vamos a montar SDA7 en MNT, por ejemplo. Claro, no puede montarla porque no le hemos dado formato mkfs. Para Linux de SDA7. Ahí está. Y ahora sí vamos a poder montarla. Efectivamente, vamos a hacer un MKDR de barra MNT boot. Vamos a crear el directorio boot dentro de MNT, que es

**[0:22:36]** la partición 7, y vamos a montar nuestra partición extendida SDA5 en ese MNT boot. Eh, tendríamos que ver pues los ficheros que hemos copiado en este caso de Devian. Son esos dos, el Nitd núcleo, el kernel de Linux. Ahora utilizamos ya Packstrap Firmware, Linux Firmware. Vamos a indicarle así una

**[0:22:57]** serie de paquetes sencillos y nano para editar. Vale, bueno, ahí va a estar descargando un rato todo lo que necesita. Vale, acaba de instalar un montón de cosas. Ahora vamos a utilizar Zen FTAB y hacemos un ch root a el nuevo arch. Arch ch root. Este va a ser nuestro arch

**[0:23:18]** final. El anterior estábamos en la memoria. host name para darle un nombre a la máquina, al sistema y vamos a también cambiar la contraseña de root porque si no después pues no sé si podremos entrar. Perfecto. Y aquí estaría instalado ARS. Sin embargo, no podemos reiniciar todavía porque no hay

**[0:23:36]** una entrada en el gestor de arranque system debot para arch. Vamos a solucionar ese tema ahora mismo. Lo vamos a hacer de manera muy similar a como hicimos con Devian. Vamos a crear una entrada punto config en nuestra partición extendida y vamos a copiar nuestros ficheros de kernel y el RAM FS

**[0:23:56]** de nuestro futuro arch de este Arch. Bueno, lo primero nos quedamos con el UUID de la partición 7 que es la de Arch y la necesitaremos en nuestro archivo config. Y ahora vamos a crear nuestra entrada, nuestro botón en el ascensor para archemos un nano loader entries y

**[0:24:12]** vamos a agregar archcf y lo mismo. Init RAM fs options y lo mismo root read y lo dejo así. Podría añadir quieto me gusta ver el arranque y ver que todo va bien. Vemos que no hemos tenido que copiar a mano nuestro kernel y nuestro init RAM FS. Lo ha hecho el instalador

**[0:24:35]** de Arch, nos los ha incluido dentro de la partición que le hemos dicho. VM Linux Linux es el kernel de Arch. VM Linux si nada más es el kernel de Devian. Y luego están los initrd.imimage que es el Init Ram FS de Devian y Init RAM fs-lin. Image es el Init RAM FS de Arch. Vale, y

**[0:24:55]** si todo ha ido bien, ahora cuando reiniciemos esperamos ver una nueva entrada que se llame Arch Linux y al darle nos va a cargar correctamente el kernel de Arch, que a su vez lanzará el INIT RAM FS de Arch y a su vez cargará la partición con el UUID de Arch que es

**[0:25:14]** de SDA7 y arrancará el sistema operativo por primera vez. Vamos a verlo. Y ahora solamente tenemos que hacer un exit para salir del ch root. Volvemos a volvemos al instalador. Realmente vamos a hacer un mount de forma recursiva para el directorio MNT y hacemos un reboot. Y ahora vamos a confiar en que nuestro

**[0:25:35]** gestor de arranque nos muestre la tercera opción de Arch. Y ahí estamos. Tenemos Devian 13, Arch Linux y Windows 10. Vamos a probar Arch para ver que no hay ningún problema. Si hay algún problema, probablemente me he equivocado yo en el UID, pero estamos viendo que carga correctamente. Ahí está Sistem D a

**[0:25:51]** todo lo que da. Y ahora voy a poder acceder con mi usuario root y la contraseña que le di con el pass WD, ¿vale? Y ahí estoy en mi entorno arch, que es la primera vez que ve la luz. A continuación podríamos instalar ya más cosas, un interfaz gráfico y demás, pero

**[0:26:10]** hasta aquí quiero dejar el tutorial para que entendáis cómo hemos creado desde un sistema cero arrancando con Windows y dando espacio a los Linux y incluyendo toda esta arquitectura de particiones EFI que de alguna forma colaboran y además eh podemos instalar en ellas las entradas de forma manual, tanto de Arch

**[0:26:33]** como de Devian, ¿vale? con una serie de eh archivos de configuración muy sencillos que tienen que estar en la partición Efi extendida. Sistem de Boot, sin embargo, se instaló desde Devian y lo instalamos en la partición SDA2, que es la misma partición, que se comparte con Windows de tan solo 100 MB, ¿vale? Y

**[0:26:51]** así tendríamos una instalación correcta de triple boot con system de boot y eh partiendo de cero sin que ninguno de estos sistemas haya sido gobernado por otro gestor de arranque como Group. nada más que Windows desde sus inicios. ¿De acuerdo? Y hasta aquí este tutorial. En esta migración vamos a retomar una de las

**[0:27:11]** máquinas que utilizamos para demostrar el instalador group y vamos a transformarla completamente a system de boot. Vamos a aprovechar que tenemos una partición ei fi de 1 GB, lo cual es suficiente tamaño. Vamos a instalar system de boot como sistema de arranque y lo vamos a hacer directamente en ella,

**[0:27:27]** lo que va a convertirse en una especie de super ESP. El proceso consiste en migrar o trasladar los kernels y otros archivos como Nitram FS de las particiones Linux a esta partición EI, ya que System Debot solamente puede ejecutar ficheros que se encuentren en su mismo terreno físico. Finalmente,

**[0:27:45]** crearemos esos botones, esas fichas de texto con la configuración de cada entrada del menú, dejando de lado los scripts pesados de bas de group, haciendo así que el sistema se gestione de una forma sencilla y más mantenible. Si tuvieras el esquema de particionado típico, como vimos en el ejercicio

**[0:28:00]** anterior, Windows utiliza una partición FI de muy pequeño tamaño, 100 MB. Ya los propios kernel y los init RAM FS de las particiones de Linux van a ocupar mucho más de 100 MB, con lo cual esa partición se nos queda pequeña. En ese caso estaríamos obligados a crear una

**[0:28:15]** partición Xboot LDR solo para el ejecutable de gestor de arranque y las entradas de Windows, mientras que utilizaríamos una segunda partición, como hemos visto en el ejercicio anterior, extendida de al menos 1 GB de tamaño. Ahí incluiríamos los núcleos y los archivos de cada partición Linux. System debot es un gran escáner que va a

**[0:28:33]** analizar todo lo que pueda de tu disco. Esta arquitectura permite a system de boot buscar en las diferentes particiones y encontrar lo necesario para arrancar cualquier entrada, en este caso las de Linux. Así evitamos tener que redimensionar particiones, particularmente la partición inicial de Windows, que es muy sensible a que se

**[0:28:50]** pueda perder configuración o que se puedan perder ficheros y que pueden corromper el arranque original. Como vemos, este sistema es un sistema gestionado por un menú de group. Vamos a entrar en Devian. Bueno, como comentábamos, vamos a aprovechar el layout de esta máquina que ya está instalada. Tenemos una partición ei fi

**[0:29:06]** de 1 GB en este caso, que es la que vamos a utilizar para nuestro instalador de system debot. Después también tenemos la partición de Devian, que es esta de aquí, la partición de Arch y por último la partición de Windows. Todas ellas funcionando correctamente mediante el sistema de arranque group. Y lo que

**[0:29:22]** vamos a hacer es migrarlas a un sistema de arranque system deput. Aquí lo tenemos listo. Vemos que ya automáticamente de base al iniciar de bienan está montada la partición SDA1, que es esa partición boot o boot Ei, donde en teoría tiene que estar la información del arranque actual, es

**[0:29:38]** decir, group, la información del arranque de Windows y demás. De hecho, si hacemos un ls de boot y echamos un vistazo lo que hay en EFI, pues bueno, vemos que hay Microsoft, Devian, Boot. Aquí está toda la información del arranque actualmente, ¿vale? De hecho, la información de group está dentro de

**[0:29:54]** esta carpeta devian, que por alguna razón se instaló así, pero lo que vemos por aquí es el fichero de group config tan importante y todos los de acuerdo. Vale, el primer paso lo que vamos a hacer es instalar el gestor de arranque. Sin más en esta máquina lo que vamos a

**[0:30:07]** hacer es aptal apt porque estamos en un entorno devian system de boot y esto se va a encargar de instalar las dependencias necesarias para el nuevo arranque. Y ahora sin más hacemos un boot ctl que es ese comando importante dentro de las utilidades que nos da System debot para hacer el install. Ya

**[0:30:28]** que tenemos la partición fi montada aquí, pues boot ctl install va a instalar nuestro gestor de arranque system debot dentro de la partición. Así, muy fácil, muy sencillo. Hemos instalado el gestor de arranque sin tocar los ficheros de group ni tampoco los de Windows. Ahora mismo está todo

**[0:30:47]** junto. Vale, vamos a echar un vistazo. Efi. Vale, lo primero que vemos aquí es esto de aquí. ¿Qué es esto? Lo acaba de crear Devian ahora mismo con ese UUID. Vamos a ver qué hay dentro. Bueno, y vemos que está el kernel de Devian aquí dentro, es decir, ya ha

**[0:31:04]** hecho la copia por nosotros. El siguiente paso, según lo que comentamos al principio, íbamos a hacer una copia de los kernel y los initram FS de aquellos sistemas dentro de esta partición EFI para que sean reconocidos después por system debot. Pero en este caso Devian ya lo ha realizado y esto

**[0:31:21]** está muy bien porque ahora cada vez que Devian se actualice va a actualizarse el kernel y además se va a copiar directamente a la partición barraputi, con lo cual no tenemos que hacer nada manualmente cada vez que esto ocurra y no tendremos posibles problemas en actualizaciones. Y para arch sí vamos a

**[0:31:36]** tener que hacer una serie de cambios. Vamos a tener que entrar en Arch. Lo podríamos hacer de dos maneras. Yo lo voy a hacer desde el propio Devian en el que estamos para no tener que reiniciar e intentar llegar al sistema Arch desde el boot. que por cierto ahora como ya

**[0:31:48]** hemos instalado system de boot, podemos tener problemas, puede estar por delante, por detrás de group, eh, no sabemos muy bien qué va a pasar. Ya os digo que es mejor hacerlo desde aquí, ya que estamos haciendo toda la configuración desde un único sistema operativo. En mi caso, Debian es el

**[0:32:01]** principal. Entonces, lo que vamos a hacer es montar la partición SDA3, que es la partición de Arch aquí mismo, y vamos a hacer esa copia manual a boot Effi de los ficheros de kernel y Nit RAM FS. en MNT Arch. Vamos a hacer un mount de deb SDA3 a MNT Arch. Y ahora una vez

**[0:32:19]** estamos ahí, simplemente tenemos que hacer una copia de MNT Archot y el fichero del kernel que es VM Linux Linux a nuestra partición booti, la SDA1, por ejemplo, así. ¿De acuerdo? Y lo mismo con RAM FS. Hacemos un desmontado de MNT Arch. Ahora tenemos que configurar el bootloader a

**[0:32:41]** un mínimo para evitar que esa pantalla del system D al principio pues salte directamente a la partición o al sistema por defecto, que en este caso será de bien. Loader, loader conf, que ya lo hemos visto. Aquí le vamos a añadir 5 segundos console mode y le vamos a poner max. El

**[0:33:02]** sistema de arranque me va a indicar la partición de Devian, que era esta que veíamos que había creado el propio Devian cuando instalamos el bootloader, y va a empezar siempre poniéndola por defect. Tenemos que configurar entrada manual para Arch y lo hacemos en boot f loader entries arch al lado de la de D

**[0:33:19]** devian y aquí simplemente le añadimos título Arch Linux Linux le indicamos la ruta en este caso es absoluta desde aquí a nuestro fichero del kernel que renombramos a guion arch si recordáis hace un segundo init rd lo mismo, guion arch tiene que ser exactos y luego le vamos a indicar el uid de la partición

**[0:33:39]** de arch para que pueda arrancar el sistema operativo una vez inicia el kernel, ¿de acuerdo? Este UUID sale de aquí, es este de aquí. Y con esto quedaría la entrada grabada. Con Windows hacemos algo parecido. Creamos la entrada Windows Conf, exactamente al mismo nivel que las otras, y le decimos

**[0:33:59]** que Windows 10 le añadimos el fichero fi. Ya sabéis que Microsoft va por su lado porque esto lo encontramos fácilmente. Si miramos en los ficheros, hacemos un LS aquí y, bueno, pues estamos buscando en los ficheros que existen. Ahí lo tendríamos, ¿vale? Este de aquí lo dejamos enlazado en la propia

**[0:34:17]** entrada de Windows. Ahora sí, vamos a hacer un reinicio muy rápido para ver en qué punto estamos. Y aquí estamos viendo nuestras tres entradas. Voy a iniciar en archón porque vamos a explicar un asunto relacionado con la actualización de kernels. Hay muchos que creen que system de boot

**[0:34:36]** necesita de actualización manual cada vez que se actualiza el kernel del sistema. es decir, copiar esos ficheros importantes a la carpeta de boot o a la partición EI, pero nada más lejos de la realidad. Hemos visto que Devian se ha configurado automáticamente, ¿vale? No hemos tenido que hacer nada más porque

**[0:34:52]** hemos hecho toda la configuración del gestor de arranque nuevo desde allí, pero en Arch. En Archí tenemos que hacer un par de ajustes, pero son muy sencillos. Simplemente tenemos que tocar el fichero etc stab. En este fichero se almacena información de qué es lo que se tiene que montar al inicio del sistema.

**[0:35:09]** En este caso, la propia partición de Stacemos un LSBLK, lo vamos a ver aquí, aquí abajo mejor, aquí arriba, ¿vale? Ahí vemos, ahí vemos el identificador de la partición UUID. Necesitamos el UUID de la partición uno. Esto ya sería suficiente. Lo ha hecho él solo desde el inicio. Si no, tendremos que indicarle

**[0:35:29]** que la montara siempre para tenerla disponible en caso de que hubiera una actualización del kernel de forma manual o de forma automática. también esté avisando al gestor de arranque, asystem debot de que eh debe copiar los ficheros del kernel nuevo a para que sea arrancable, ¿de acuerdo? En este caso,

**[0:35:46]** yo creo que es correcto y no hará falta. Bueno, y ahora que vemos que todo funciona correctamente, lo que vamos a hacer es eliminar todo rastro de group. Para ello, el primer paso vamos a hacer un sudo apt. Vamos a purgar todos los sos de group, todos esos de ahí que os sonarán del

**[0:36:03]** tutorial de group, que espero que hayáis visto. Nos dice que no deberíamos eliminar archivos esenciales o críticos del sistema, paquetes críticos, porque podría romper el sistema. Bueno, eliminamos hasta donde nos deja y luego directamente vamos a hacer un borrado en la carpeta o mejor dicho en la partición

**[0:36:21]** boot fi de la carpeta correspondiente a group. Vamos a buscarla en boot group. Esta de aquí ya no nos hace falta, no se va a utilizar más. Nos la cargamos. Haciendo un ls a boot fi vemos que hay más ficheros que tenemos que eliminar. En este caso estamos buscando todo lo

**[0:36:38]** relacionado con group. En esta gestión de carpetas, el fichero que queremos eliminar es este, toda esta carpeta de group config, que es se llamó devian por alguna razón, yo la voy a eliminar. Menos RF. Y ahora ya para terminar tenemos que hacer un boot mgrar cuál es nuestro arranque. 006

**[0:37:02]** indica que es un Windows Boot Manager, pero realmente no lo es porque está accediendo a este group. ¿no? Eliminamos la entrada, la tres, y podríamos eliminar alguna más, pero bueno, en este caso no hace falta. Vamos a hacer un reinicio y vamos a comprobar que todo es correcto.

**[0:37:18]** Debería serlo porque no hemos hecho más que eliminar ficheros antiguos, ¿de acuerdo? De group. Y vemos que en este caso pues está funcionando Devian, Arcelinus y Windows 10. Vamos a ver que funcionan todos ellos. Vemos Windows iniciando. Vamos a reiniciar otra vez en Arch. Acabamos de entrar y en Devian

**[0:37:36]** hemos entrado previamente, con lo cual damos la instalación por correcta. Es decir, hemos hecho una migración de un sistema triple boot en el que había varias entradas manejadas desde el gestor de arranque group, pero lo hemos migrado todo a system debot con un par de comandos. La verdad es que es mucho

**[0:37:52]** más sencillo una migración que una instalación desde cero, como vimos en el ejercicio justo anterior. Y si pudiéramos empaquetar todo esto que hemos visto en un único fichero, así no necesitaríamos tantos ficheros de configuración diseminados por ahí para configurar nuestras entradas del arranque. Y como habíamos anunciado antes, esto se puede conseguir

**[0:38:09]** utilizando Uki o Unified Kernel Images. un ejecutable con extensión punto que combina el cargador de arranque fi o un fi stab, el kernel de Linux, el Unit RAM FS de ese kernel de Linux y la línea de comandos del kernel o los parámetros que se le pasan al kernel en el momento del

**[0:38:27]** arranque. Es más seguro, es más limpio y lo mejor de todo es que requiere menos configuración que el resto de mecanismos. El cargador de arranque simplemente ve estos archivos pun ejecutables en la partición de arranque y nos los ofrece en el menú. Es una integración grácil, amable, entre el

**[0:38:44]** hardware del sistema y el software. Entonces, ahora en el próximo ejercicio vamos a generar los ficheros UKIS o los punto fi de los sistemas de Vian y Arch. Windows no lo necesita porque ya genera su propio ei y system debot lo detecta perfectamente. Y después borraremos el resto de configuración que hemos

**[0:39:00]** arrastrado hasta aquí para dejar el menú completamente limpio. Tenemos nuestro triple sistema configurado con entradas tipo conf, pero queremos utilizar la versión de los UKIS Unified Kernel Images y vamos a crearlas en cada uno de ellos en los Linux. Windows va aparte y lo hace él solito. Vamos a entrar

**[0:39:19]** primero en Arch, ¿vale? Las herramientas que nos permiten generar UKIS de forma directa suelen ser system de UKFi. Vamos a instalarla con Pacman System de UKFi. ¿De acuerdo? Ha realizado la instalación. Nuestras imágenes Uki o nuestros punto fi se almacenan en la partición extendida. Xboot loader, ¿vale? Aquí en barra en slashboot. Y

**[0:39:41]** para eso vamos a crear la carpeta si no existe ya Linux que probablemente sí exista. ya existe. Y dentro vamos a utilizar ya el comando Yukify. UKFI recibe una serie de parámetros para crear ese archivo compacto y guardarlo en un destino que también le pasaremos por parámetro. Entonces hacemos Yukify build. ¿Qué

**[0:40:04]** imagen del kernel de Linux vamos a utilizar? Pues le damos la ruta hasta ella. Luego, ¿qué imagen de init? Y lo mismo, boot init RAM fsinux.imimage, que son las dos de Arch. El tercer parámetro es cmd line, que es ese parámetro o esos parámetros que debemos pasarle al kernel para que cargue el

**[0:40:24]** sistema operativo en la partición que sea, ¿no? Aquí le incluiremos el UUID. Aquí hay que introducir el UID, que no lo sabemos, lo tenemos que copiar. Y le ponemos, por ejemplo, read y enquiet para que no muestre los mensajes de carga del arranque del sistema. Y ya por

**[0:40:41]** último le hacemos un output para decirle dónde tiene que guardar la imagen o el formato fi que vamos a construir con este comando. Linux.fi. Comprobamos los UIDs de las particiones. Necesitamos el de la partición número 7 SDA7 SUID ahí 2F47. Vamos a incluirlo. Vale, he incluido el UUID correcto, que es el de la partición

**[0:41:05]** de Arch para que nuestro kernel sepa arrancarlo. Y ahí está creándolo. Nos ha creado archlin.efefi, que era lo que pretendíamos, ¿vale? Y en Devian tenemos que hacer algo parecido. Hacemos una instalación aptall de la utilidad system de Yukify. Vemos cómo está actualmente nuestros montajes, ¿vale? Vemos que está aquí en

**[0:41:29]** FI montado correctamente y SDA5 no está montado, con lo cual tenemos que hacer un mount. Vale, vamos a montar SDA5 para lo mismo, poder incluir dentro nuestro fichero punto e fi, ¿vale? Haríamos otro mkadir - P de FI Linux, pero ya existe. Y lo que haríamos es utilizar de la

**[0:41:47]** misma manera el comando UKFy, ¿vale? Utilizamos BLK, no nos encuentra la orden, esto es por un tema de paz. Export del path igual bin seguramente. Y ahora sí vamos a tomar el ID de nuestra partición devian que es la partición 6 si no me equivoco. LSK SDA6. Aquí estamos. La partición

**[0:42:10]** raid SDA6. Buscamos el UID. En este caso vamos a poder copiarlo desde Arch porque era modo consola, pero aquí tenemos el clipbard del interfaz gráfico que nos permite hacer esa copia, gracias a Dios. Y ahora utilizamos el comando Yukify. Yukify build menos Linux igual el Linux de Devian. Init RD igual init RD con

**[0:42:33]** toda la ristra de Devian por detrás. Lo mismo. Utilizamos root igual UUID igual. Y ahora el UUID que hemos copiado previamente, read Quiet, por ejemplo. Y ya por último, el output en FIFI Linux me faltaba por montar SDA5, que es donde vamos a almacenar el resultado de ese

**[0:42:55]** Yukify. Y en output le vamos a incluir barra mntinux y devian.fi sin más lo ejecutamos. Ha creado ese fichero ahí. Vamos a hacer un LS y lo estamos viendo al lado del de Arch que creamos desde Arch, con lo cual ya estarían incorporados a nuestra partición extendida y nuestro system de

**[0:43:17]** boot debería ser capaz de detectarlos. ¿De acuerdo? Ahora ya lo tenemos. Vamos a hacer un reinicio sin más, ¿vale? ¿Y qué estamos viendo en nuestro menú de entrada? Estamos viendo que hay un Arch Linux Rolling, un Devian Genu Linux 13 Trixy, hay otro Devian 13 y otro Arch Linux y un Windows 10 que no

**[0:43:36]** hemos tocado. Estas dos entradas nos sobran. Es decir, ¿qué estamos viendo aquí? Estamos viendo una configuración por Uki o Unify Kernel Image en esos Efi que hemos creado con Yukify y estamos viendo dos entradas que vienen heredadas de cuando hemos utilizado ficheros de configuración o entradas manuales, esos

**[0:43:54]** ficheros de texto que hemos creado a lo largo de todo el tutorial. Estas dos se pueden eliminar y eso lo podemos hacer fácilmente desde cualquiera de las distribuciones que ya tenemos acceso, ¿no? Desde de Ban, por ejemplo, montamos de SDA5, nuestra partición boot extendida y hacemos un CDE. Y aquí

**[0:44:11]** podríamos hacer un borrado de las entries, loader, entries, todo lo que hay ahí. Esas dos entradas ya no son necesarias, de hecho, las vamos a eliminar. Y también eliminamos todo. Esto es eliminable. Cuidado no eliminar algo importante como loader RD de cualquier tipo, ¿de acuerdo? Y ahora pues estaríamos con esto más limpio. O

**[0:44:34]** sea, hacemos un reinicio ahora mismo y vemos efectivamente que todas ellas son funcionales. Y hasta aquí la instalación por UKIS, mucho más sencilla que la instalación por ficheros de configuración, aunque análoga. Y como veis, pueden convivir, aunque quizás no es lo más recomendable. Mejor tenerlo todo de una manera.

**[0:44:54]** Existen tres niveles de error en system debut, el nivel de BIOS o Wi-Fi. No veo el menú. El error está en la NV RAM o en el orden de la placa base. El segundo nivel es nivel bootloader. Veo el menú, pero me faltan entradas. El error está bien en la carpeta entries o en Effil

**[0:45:11]** Linux o en los ukis generados en tu partición, en este caso de 1 gig. Y por tercero y último el error a nivel de kernel. Elige una opción y sale un kernel panic, es decir, se nos atasca el arranque en algún punto. El error está dentro de la configuración de ese punto

**[0:45:26]** fi o ese uki o bien en la configuración de los archivos punto config. Y normalmente suele ser un UUID cuando identifica las particiones, pero no spoileo nada. Reiniciamos la máquina y por alguna razón no nos aparece el gestor de arranque siquiera y nos da este mensaje. Se ve que ha fallado en

**[0:45:42]** cargar el Windows Boot Manager de la, entiendo, de la vertición Windows y también Put2. que es el encargado del bootloader, del UFVox hard disk, en este caso de esta máquina virtual. Entonces, para solucionar este problema, como no tenemos margen de acción, iniciar el sistema desde un USB bootable con un

**[0:46:00]** sistema Linux que nos valga para hacer la reparación. En este caso, yo como otras ocasiones, voy a iniciar un Linux Mint, ¿vale? Y desde aquí en memoria vamos a diagnosticar qué ha pasado con nuestro entorno, ¿no? Nuestro gestor de arranque. Vamos a crear ese directorio inicial y vamos a montar nuestra partición dos

**[0:46:18]** que es la del gestor de arranque o la partición, ¿vale? Y vamos a utilizar un comando de diagnóstico muy interesante desde aquí, desde Linux Mint está disponible, que es boot CTL con el parámetro ESP Path. Es decir, estamos indicando a boot CTL cuál es la partición de arranque mdtfi y status.

**[0:46:41]** Vale, no está instalado, pero Linux Mint es muy listo y nos deja instalarlo. Un update y ahora sí hacemos un boot ctl con ese path a mntfi y status, ¿vale? Y aquí ya estamos recibiendo información de lo que ha podido ocurrir. En la sección Current Boot Loader nos dice que product na no

**[0:47:05]** existe. Es decir, el cargador sí que está físicamente en MNTFI porque lo hemos visto, está ahí, pero la BIOS no tiene entrada en su memoria, no es capaz de detectarlo. Lo solucionamos muy fácil. Hacemos un boot CTL men ese pad igual, exactamente igual, referenciando a nuestro o más bien nuestra partición

**[0:47:24]** fi donde está el bootloader de system de boot. Y en lugar de un status le hacemos un install para que reinstale el gestor de arranque. Después de reiniciarlo deberíamos volver a ver nuestro menú de arranque correctamente. Y ahí estamos viéndolo. De acuerdo. Hemos recuperado el gestor de arranque con un simple

**[0:47:41]** comando. No hemos tocado ni dentro de las particiones ni dentro de los sistemas. Solamente hemos reinstalado ese cargador de arranque que por alguna razón se había quedado desvinculado. Vale, en este otro nivel de error nos falta una entrada. Estamos viendo Archinus y Windows 10, pero hemos perdido la entrada de Devian. Aquí ya no

**[0:47:58]** es a nivel de Bíos, sino estamos a nivel de bootloader o el gestor de arranque. Las entradas en sí no desaparecen por arte de magia. En el mundo real suele ocurrir por varias causas. Por ejemplo, una de ellas es falta de espacio. La partición se ha llenado de kernels y

**[0:48:12]** otros ficheros que van ocupando ese espacio y el nuevo no ha podido aterrizar, con lo cual la entrada desaparece. O ha habido algún tipo de desconexión. Se ha actualizado el sistema con la partición de arranque sin montar y quizás no se nos ha ido la mano limpiando archivos de nuestra partición

**[0:48:28]** de arranque. Hemos borrado algún archivo algún archivo de configuración y por eso no estamos viendo la entrada. Como tenemos acceso a otro Linux, en principio Arch, podemos utilizar Arch para intentar lanzar los comandos de recuperación de esa entrada de Devian que hemos perdido. Una vez dentro vamos a ver qué está montado y qué no. Vamos a

**[0:48:46]** montar la partición dos en este directorio, ¿vale? Vamos a utilizar de nuevo el comando boot ctlp path, lo mismo, a a el boot path es boot y hacemos un list. Vale, estamos confirmando que nos falta la entrada de Devian. Vale, con todo ello montado, podemos hacer una inspección de los ficheros en EI va. En

**[0:49:10]** boot, por ejemplo, estamos viendo que están las imágenes de Devian y de Arch correctamente. Si hacemos una inspección de ei y aquí no estamos viendo absolutamente nada. Vamos a ver dentro de loader entries. Y bueno, ahí estamos viendo que arch.com funciona correctamente. Aquí vemos un devian.bback back que manualmente se ha

**[0:49:31]** renombrado y por eso no está funcionando. Entonces, muy sencilla la reparación. Hacemos un CD hasta aquí, hacemos un mv de devian.com.back y lo renombramos a devian.com sin más. De hecho, si hacemos un cat de devian.com vemos que la configuración es correcta. Si este fichero no existiera, lo podríamos crear a mano. Estamos en un

**[0:49:52]** sistema en el que estamos funcionando por ficheros de configuración, con lo cual tiene que estar creada la entrada para que esto funcione. ¿Vale? En este caso pues se había renombrado, podía haber desaparecido, podía no estar creada porque sí y tendríamos que repararla pues como hemos visto en otros

**[0:50:08]** tutoriales, creando la entrada de nuevo con los datos correctos, ¿de acuerdo? con el UID, como veis aquí, dean 13, el donde está el kernel, donde está el Initram FS, asegurándonos de que están, yo los estoy viendo aquí, están correctos, el UID correcto y demás. Entonces, habiendo reparado esto, si

**[0:50:26]** hacemos un reboot ahora inicialmente deberíamos volver la a ver la entrada de Debian 13 aquí y sería una entrada funcional. Siempre conviene hacer la prueba de que podemos entrar correctamente al sistema recién rescatado, evidentemente, y nos va a salir el login de Devian en unos breves instantes. Ahí está. Vale, iniciamos la

**[0:50:47]** máquina, accedemos a Devian, pero va a llegar un punto en el que no termina de cargar y lo que es peor, nos va a dar un kernel panic, nos va a saltar a una consola, en este caso una consola de init RAM FS y veremos qué error nos arroja. ¿Qué es

**[0:51:04]** lo que ha ocurrido aquí? El kernel ha iniciado, estaba intentando encontrar dónde está el sistema operativo, en este caso de Devian, pero no lo ha encontrado y nos dice que alerta el UID que estamos viendo aquí abajo no existe y nos está lanzando a una cel, a una cell de nram

**[0:51:19]** fs que no nos sirve para nada, ¿vale? No podemos repararlo desde aquí. Eso sugiere que SUID está mal formado, no se incluyó correctamente. Este tipo de fallo puede estar a nivel de la configuración, del archivo de configuración, en este caso de Devian. Entonces vamos a reiniciar, ¿vale? Como tenemos archí.

**[0:51:39]** ¿Cuándo se puede producir un fallo de este estilo? Pues cuando estamos haciendo, por ejemplo, un Yukify y se nos corta por alguna razón el comando a mitad, rutas absolutas tipo dev sdx, eso puede dar un problema si tenemos un penendrive enchufado, pero todas las particiones pasarían a nombrarse de otra

**[0:51:56]** manera. Puede ocurrir el arranque, con lo cual no encontraría la que necesita y eso no arranca. obtenemos los UIDS de todas las particiones. Hacemos un LSBLK para comprobar que está montado y que no. Vamos a no nos hace falta montar nada. Vamos a entrar en la partición de

**[0:52:12]** boot boot loader entries. Vamos a comprobar que existe devian. Vamos a hacer un cut de devian. Y vamos a comparar ese uid con el que vemos arriba. Sa, tiene que ser SDA6, ¿vale? 6a y acaba en 6z. Bueno, pues lo reparamos fácilmente. Quitamos esa y ponemos una a ser el fallo. Y ahora si

**[0:52:41]** hacemos un reboot, pues en principio veríamos nuestro devian de nuevo y al hacer una entrada en esa entrada de devian, deberíamos poder pasar a el login. Ya vemos que hemos saltado ese paso y está arrancando correctamente el sistema. Ahí lo tenemos. Comparado con otros gestores de arranque como Group,

**[0:53:00]** System debot tiene muchísimas menos opciones de personalización. Esto es todo lo que podemos modificar como usuarios. Desde nuestro sistema de vian mismamente vamos a entrar en nuestra partición boot loader y vamos a hacer un nano de ese loader. Para ver las opciones que tenemos de configuración en el mismo. Bueno, timeout especifica el

**[0:53:21]** número de segundos que va a esperar el gestor de arranque hasta entrar en la entrada que esté seleccionada en ese momento como por defecto, ¿no? Estos son número de segundos. Podríamos indicar el que quisiéramos. Le podemos poner el número cero para indicar que ni siquiera aparezca el gestor de arranque. Va a

**[0:53:37]** entrar directamente en la entrada por defecto. También podemos forzar a que aparezca el menú de arranque si utilizamos la tecla de espacio pulsada repetidas veces en el momento adecuado. Vale, lo voy a dejar a 10 segundos. El parámetro modo de consola controla la resolución, digamos, de las dimensiones

**[0:53:52]** del gestor de arranque. Tiene varios valores. El valor cero es una consolita estándar de 80x 25. El valor un poco más 80* 50. 2 es la máxima resolución soportada por tu monitor, es equivalente a max y tiene también un valor keep que mantiene la resolución que trae del

**[0:54:11]** firware, es decir, la hereda del firware y en este caso utilizar la que viene heredada. ¿De acuerdo? Voy a dejarla max. Default define la entrada por defecto. En este caso estábamos especificando un fichero de configuración. Se puede indicar el nombre específico que tiene que coincidir exactamente o se pueden

**[0:54:29]** utilizar también patrones de asterisco o arch asterisco. ¿De acuerdo? Y luego tenemos una opción de editor que no viene aquí, que normalmente no se utiliza por cuestiones de seguridad y esto nos va a dar la capacidad de editar parámetros en el arranque, parámetros al kernel. Esto lo veíamos en group cuando

**[0:54:48]** utilizábamos la tecla E para acceder al menú y poder cambiar eh ciertos parámetros de arranque dentro del kernel. Y esto supone un problema de seguridad porque eh podríamos incluso lanzarnos una cell con privilegios dentro del arranque de esa distribución, la que fuera, y poder alterar el contenido de ese sistema operativo. Por

**[0:55:09]** seguridad se debe poner no. Yo en este caso lo voy a dejar a yes simplemente para verlo. Voy a salir y directamente voy a reiniciar. Vamos a hacer un reinicio y vamos a comprobar que los cambios que hemos hecho funcionan. No hay ninguno más, son los únicos. ¿De

**[0:55:22]** acuerdo? Bueno, ahí veíamos que nos ponía 10 segundos. Si yo hago la tecla E, pues fijaros, me está permitiendo cambiar algo aquí. Otro lugar de configuración es dentro de cada entrada tenemos opciones muy muy limitadas, pero se puede hacer algo más, como por ejemplo, lo vamos a ver en las entradas

**[0:55:40]** que tenemos en este caso de Devian. Por ejemplo, hacemos un nano de devian.com y vemos tenemos título devian 13 con un string. Se podría agregar un version. La entrada de version nos da una segunda cadena de texto que acompaña al título. En este caso, lo ideal sería ponerle

**[0:55:56]** eso, la versión exacta de Devian. Opciones son los parámetros que le pasamos al kernel cuando este se inicia. Aquí no lo hemos comentado, pero se puede incluir quiet splash para hacer un arranque limpio, es decir, que no nos muestre ningún mensaje del arranque del sistema para hacerlo totalmente sencillo

**[0:56:13]** y limpio. Se le pueden dar parámetros específicos del hardware, por ejemplo, con una tarjeta Nvidia para establecer el modo de esa tarjeta y incluso un resume con un UUID para hibernación. Es decir, existe una serie de ellos que nos van a permitir pasarle parámetros, aunque esto ya no es configuración o

**[0:56:33]** personalización como tal, digamos, a nivel estético, pero nos permitiría pasarle cualquier opción al kernel desde aquí. Con respecto a personalización, en cuanto a imágenes, iconos y demás, no hay mucho. De hecho, hay prácticamente cero personalización en este aspecto. Dentro de System Debot es una de sus carencias. dentro de nuestro directorio

**[0:56:54]** boot, donde se encuentra nuestra imagen EFI o nuestros archivos de configuración de cada entrada de sistema operativo. Esto nos crea ese directorio. En teoría, si introducimos ahí una serie de iconos que tengan el mismo nombre que nuestros archivos de configuración o nuestros fichero Finales de cada sistema operativo, algunos firmware serán capaz

**[0:57:12]** de mostrarlos, ¿vale? Porque luego de colores no hay ningún tipo de sistema de coloreado o de cambiar el fondo y demás, como veíamos en group. Texto blanco sobre fondo negro. Luego de una serie de comandos del menú, puedo utilizar la tecla T para aumentar el número de segundos. Lo estamos viendo

**[0:57:30]** ahí abajo. ¿Veis? Estoy subiendo los números de segundos. Si le doy a la T mayúscula, los estoy disminuyendo. Tenemos la opción E para editar la entrada, como habíamos visto antes, eh, igual que hacíamos en group para editar el parámetro que se le pasa al kernel cuando este se inicia, ¿vale? Que esto

**[0:57:47]** puede suponer un problema de seguridad. V para ver la versión de system debot. Ahí lo tendríamos. Y luego tengo la opción de darle la tecla D para marcar una entrada como defecto. Vale, ahora mismo estaban desactivadas. Si utilizo D sobre ella, la activo o la desactivo y dejo una de ellas como la entrada por

**[0:58:07]** defecto ya modificada dentro de nuestro gestor de arranque. Una característica principal son los UKIs Unified Kernel Images. Las hemos visto en este minuto. Nos permite encapsular todo lo necesario dentro de un único archivo ejecutable que el sistema de arranque ve y es capaz de lanzar y nos lo muestra como una

**[0:58:24]** entrada del menú. Esto permite quitarnos de otras configuraciones y de archivos diseminados por una partición. Otra característica es Xboot LDR o la partición extendida. La hemos visto en este minuto. Es realmente una partición extendida desarrollada por System D que sirve como alternativa y o complemento a la EI original. Su objetivo principal es

**[0:58:46]** mejorar el soporte para configuraciones multiboot. Por ejemplo, cuando tenemos sistemas Windows y sistemas Linux en la misma máquina o en el mismo disco, evitando conflictos entre sistemas operativos. Ya sabemos que Windows especialmente agresivo a la hora de agenciarse un sistema para él mismo. Estas son dos características muy

**[0:59:04]** interesantes y sobre todo avanzadas de system debut. Vamos a ver alguna más. Autodescubrimiento de particiones. Esta es una característica bastante interesante de System Deboot. Como hemos visto, existe un paso en el que hay que pasarle al kernel el lugar o la zona en la que supuestamente está el sistema

**[0:59:20]** operativo, ¿no? A través de ese root igual, etcétera. También se almacena dentro de nuestro fichero puntofi o Uki. Normalmente le pasamos el UUID o el ID de la partición. Sin autodescubrimiento, lo que hace System Debut es lo siguiente. Lanza el punto fi o utiliza configuración manual de ficheros. El

**[0:59:38]** kernel arranca y seguidamente lanza el Init RAM FS. toma el parámetro root igual, encuentra esa partición, la monta y continúa con el arranque del sistema operativo. Con la funcionalidad del autodescubrimiento de particiones, el flujo es el siguiente. System Debut lanza el punto FI o utiliza configuración. El kernel lanza el nit

**[0:59:58]** RAM FS. Como no hay un parámetro root igual a lo que sea, el generador de System D, System D GPT Auto Generator, escanea toda la tabla de particiones buscando un código concreto, un GUID concreto de partición. Busca el código de Linux root, encuentra la partición, la monta y continúa el arranque. Esto

**[1:00:17]** quiere decir que si tu partición raíz tiene el GUID correcto, el gestor de arranque va a ser capaz de encontrarla, montarla y proseguir el arranque. Solamente tenemos que marcar la partición con el GUID correcto. Vamos a verlo. Las particiones tienen un ID que corresponde con el tipo de partición.

**[1:00:34]** Ese mapeo ya está hecho, está formalizado y cuando una partición tiene ese ID concreto, ya se reconoce como tal. ¿De acuerdo? Entonces tenemos que indicarle a nuestras particiones el tipo de GUID que necesita para que el autorreconocimiento de System Debot surta efecto. utilizando este comando, el SBLK men sol, estoy indicando

**[1:00:55]** solamente que me muestre estos campos del toda la tabla, pues estamos viendo nuestras particiones, el tipo de partición que son y luego el ID concreto que hablábamos, el GUID, como vemos SDA2 es una partición de tipo system y este es el ID asociado que ya existe, que está formalizado, partición boot

**[1:01:15]** extendida, está ya también configurada correctamente con su ID adecuado, pero luego tenemos dos sistemas temas operativos que simplemente se llaman Linux File System y tienen un ID concreto o aleatorio que no corresponde con nada identificado. Vamos a cambiar estos dos IDs para darles otro tipo de partición para que sea autorreconocible

**[1:01:34]** por system debut. Ese es el objetivo. Vamos a hacer SG disk y vamos a decir la partición devian tiene que ser de tipo 8304. Eso nos la va a convertir en lo siguiente, Linux root. Con este identificador y este ID, system debot va a ser capaz de escanear las particiones

**[1:01:52]** y no le va a hacer falta pasarle ningún parámetro al kernel dentro del root. Vale, voy a hacer lo mismo con arch. Ahí tendríamos las dos correctamente identificadas para arreglar el arranque o digamos habilitar esta funcionalidad. En caso de estar en un sistema con archivos punto config para las entradas,

**[1:02:09]** iríamos a cada una de esas entradas, iríamos a la opción de options y en el options dentro del root habría un root igual UID y demás. Todo eso podríamos eliminarlo porque ya no nos hace falta. Vamos a delegar eso en la funcionalidad de autodescubrimiento y dejaríamos solamente los parámetros extras como RW,

**[1:02:28]** Quiet, Quiet Splash, lo que haya a continuación exclusivamente. Y en el segundo caso, que es en el que estamos ahora mismo, sería rehacer los Uki o las imágenes punto fi de ambos sistemas operativos para no incluir esa opción del root, ¿de acuerdo? Esto lo haríamos tal que así. Con el comando que teníamos

**[1:02:46]** de Ukify, lo que vamos a hacer es dejar todo exactamente como estaba, pero en nuestro cmd line nos podemos eliminar todo lo referente al root igual UID y demás. Y lo dejaríamos así. Esto va a construirlo, lo va a sustituir, va a crear nuestro devian.fi y habría que hacer lo mismo de este

**[1:03:06]** arch, ¿de acuerdo? con el Yukify de Arch desde aquí entrar por un ch root arch y hacerlo allí mismo. Y ya para mayor Inry, para dejar el sistema totalmente delegado al autodescubrimiento de system debot, lo que vamos a hacer es modificar nuestro fichero ETC STB. Aquí lo que

**[1:03:22]** vamos a hacer es comentar la línea del UID. Aquí, claro, si hacemos esto, no se va a montar el directorio raíz al inicio del sistema, pero esto va a reforzar la idea de que System Debot es capaz de encontrar la partición. adecuada a la entrada del menú de arranque. Vamos a

**[1:03:40]** hacer un reinicio. Vamos a comprobar si esto ha funcionado. ¿Vale? Y nos ha dado un kernel panic. Eso es que algo de la configuración que hemos cambiado no le ha gustado nada. Y esto realmente tiene que ver más con Devian que con la función de autodescubrimiento de System Debot. Y es

**[1:03:58]** que Devian es más tradicionalista. Tenemos que hacer una serie de pasos a mayores para que eh funcione correctamente, ¿vale? Pero era intencionado para que vierais que no todos los sistemas al final se comportan de la misma manera y su filosofía afecta. Voy a volver para atrás y volvemos a instalarlo lo necesario.

**[1:04:14]** Debian utiliza Init RAM FS Tools, que son una serie de scripts muy ligeros, muy rápidos, pero realmente está esperando una orden o unos parámetros a través de ese cm de line. Si no se los proveemos, pues ocurre lo que hemos visto anteriormente. Entonces esto choca directamente con la función de

**[1:04:30]** autodescubrimiento, con lo cual no nos sirve. Y existe la filosofía dragat que te sonará el comando quizás. Es el estándar de Fedora, Arch y Suse. No son solo un puñado de scripts, es un sistema modular que mete una instancia de System Dio arranque. Y necesitamos un componente de System D activo en ese

**[1:04:48]** punto que se llama System D GPT Auto Generator. En Itam FS Tools no lo incluye y sin embargo Dracat lo incluye. Con lo cual vamos a rehacer una serie de ficheros para construirlo correctamente. Vamos primero a instalar en este Devian que no lo tiene. Vamos a hacer un appt,

**[1:05:06]** vamos a hacer un appt esas tres dependencias ya decimos que sí. Una vez instalado, lo que tenemos que hacer es modificar un archivo de configuración para hacer que dentro de RAM FS, cuando lo generemos, se cree esa capacidad. Vamos a hacer una modificación en un archivo de configuración de Dracat

**[1:05:24]** y vamos a forzar que se incluyan ciertos módulos en el init RAM FS. System D, System Dead UD. Podríamos incluir incluso el módulo de criptáramos con particiones encriptadas y host. Yes, que es para que esa imagen Initram FS se construya optimizada para nuestro sistema. Y ahora vamos a generar ese

**[1:05:44]** Init RAM FS con estos módulos incorporados. Vamos a forzarlo. Tracat men force y lo vamos a construir en TMP, por ejemplo, init RD drcat. Image, simplemente de forma temporal. Y hay que pasarle el name por sustitución de comandos - R. Vale, ahí está ejecutándose, incluyendo los módulos. Ahí vemos

**[1:06:09]** algunos de ellos. Y ahora tenemos que utilizar ukifile para volver a generar el fi. Estamos en un sistema que hemos utilizado esos UKIS, esos punto EFI, en lugar de punto config, no hay problema. En RAM FS sí que tenemos que cambiarlo. Vamos a hacer referencia al que hemos creado nosotros

**[1:06:25]** con DraCat. que está en TMP. Ahí está initdat.imimage. Ahí que se vea un poco mejor. En el CM line no le incluimos nada. Podríamos incluirle, bueno, podíamos incluirle quiet splash y el resultado final al mismo lugar. Vale, ahí está creado. Y ahora podríamos hacer un reboot. Ahí está funcionando correctamente. No

**[1:06:56]** hace falta pasarle la línea del CMD line indicándole el UID de la partición que tiene que arrancar esa entrada porque automáticamente la detecta. Interesante. Vale, system de boot y cifrado. Cifrado de tipo Lux en Linux. El gran dilema, System de Boot es extremadamente simple y no sabe desencriptar discos. A

**[1:07:16]** diferencia de group, que sí que puede leer particiones encriptadas, aunque eso sí, lentamente, system debot necesita que el kernel y init RAM FS estén en una partición sin cifrar, una partición Efi. Lo que vamos a hacer en el siguiente ejercicio es resetear nuestra partición Devian dev sd6 y vamos a volver a

**[1:07:33]** instalar Devian en ella, pero esta vez siendo una partición cifrada. Desde Archinstalación de nuestra partición de devian con un devian mínimo pero en una partición cifrada de tipo lux y luego vamos a hacer todo lo necesario para que nuestro gestor de arranque system deboot sea capaz de verla, activar los módulos

**[1:07:53]** necesarios y permitir un descifrado de la misma al inicio, como veíamos en group. ¿De acuerdo? Vamos a ello. Lo primero hay que tener mucho cuidado con qué estamos formateando o qué estamos cifrando. Vale, estamos en SDA7, la partición de Arch y vamos a cifrar la partición de Debian, que es SDA6.

**[1:08:10]** Hacemos un cript setup de de tipo lu. Este comando va a hacer que todo lo que haya en la partición de Devian sea irrecuperable, con lo cual si había algo importante ahí, lo vamos a eliminar. Preferiblemente hay que sacar los datos de ahí antes de eliminarlos. ¿De acuerdo? Hago esto. De hecho, fijaros en

**[1:08:27]** la cantidad de warnings que nos pone. Le digo que sí y no me ha dejado hacerlo porque tengo que hacerlo en capital letters, como me dice ahí. Debo hacerlo con capital letters. Y ahora sí me ha dejado. Voy a darle un pass phrase genérico a esta nuevo volumen cifrado.

**[1:08:42]** Ah, no machean, perdonar. Lo vuelvo a hacer. Yesen capital letters. Vale, ahí lo ha hecho. De acuerdo. No vamos a ver nada. En principio, todo sigue igual. Vamos a hacer una apertura de este volumen, de esta partición cifrada a algo que se llama devian/crypt. Por ejemplo, me pide el password para

**[1:09:02]** descifrar. Y ahora tenemos que dar formato a esa partición porque la hemos destruido, digamos. No tiene ningún tipo de formato. Vamos a darle un formato al sistema de ficheros que contiene. MKFS X4 A de Mapper. Es aquí donde se almacena Devian Crit. ¿De acuerdo? Vale, ahí lo ha hecho. Ahora ya

**[1:09:22]** podríamos montar la partición, no va a tener nada, pero podremos hacer un mount, por ejemplo, MNT. Vamos a crear el directorio MNT Boot FI para que esté disponible cuando hagamos la instalación de Devian más adelante y vamos a montar en ella para que desde dentro de esta partición

**[1:09:40]** Devian cuando se instale sea capaz de ver cuál es nuestro gestor de arranque, nuestra partición FI de arranque, ¿de acuerdo? Boot F. Y lo mismo con la partición extendida y hacemos un mount de dev SDA, en este caso es la 5, a MNT boot fix boot lader. Y ahora vamos a

**[1:09:58]** hacer una instalación mínima por consola de Debian dentro de esta partición cifrada que ahora mismo tengo abierta. Para eso tenemos que instalar debut strap. Ya decimos que sí, ¿vale? Y una vez instalado, vamos a ejecutarlo de la siguiente manera. Con este comando le estamos indicando a Arch que instale en

**[1:10:16]** la partición MNT, en este caso la que tenemos montada en MNT, que es la partición cifrada, eh una instalación mínima de devian. Vamos a esperar porque lleva un rato a que instale todo esto. Voy a hacer un BLK ID para obtener los UIDS de las particiones. Y ahora vamos a

**[1:10:31]** hacer el ritual de CH root. Nos vamos a ir a esa partición MNT. Nos vamos a ir, fijaros en la estructura. SDA6 tiene Devian Crip dentro, que es esa partición, ese volumen cifrado en Lux y vamos a entrar en MNT, pero vamos a llevarnos lo que tenemos ahora mismo de

**[1:10:48]** nuestro sistema, los directores principales mediante un CH root a dentro de esa partición, de ese futuro devian mínimo. Entonces vamos a preparar el terreno para un CH root y trasladarnos al nuevo Devian para realizar una serie de acciones dentro de él, pero para ello tenemos que pasarle. Esto es ritual de

**[1:11:07]** ch root que hemos visto muchas veces hecho. Y ahora sí hacemos un ch root a mnt para meternos dentro, perdón, ch root para meternos dentro de nuestra instalación mínima de devian en ese lu. Vale, ahí estaríamos dentro de ese volumen cifrado lux devian, tenemos que configurar el fichero etc cripta tab

**[1:11:32]** tab. Así, UUID y el UID que hemos extraído antes de nuestra partición de SDA, ¿vale? Y a continuación del UID le incluimos non y lux. Guardamos. Vamos a hacer un cambio de contraseña porque ahora mismo este sistema no la tiene. Pass WD. Vamos a hacer un nano también

**[1:11:54]** de etc stab. Aquí le vamos a incluir la línea para que sea capaz de montar dev como read only. 0 y 2 y vamos a decirle que monte también automáticamente la partición dev sda que es nuestra partición boot. Vamos a hacer otra modificación, tener en cuenta que este

**[1:12:13]** sistema está completamente pelado, no tiene nada. Vamos a hacer una modificación de resolve.com y le vamos a añadir por lo menos los name servers. Aptate, ¿vale? Y hacemos una instalación de estos paquetes. Linux image, AMD64, Dracat, Dracat Core, System de Yukify, Crip Setup, Init RAM FS. Ahora mismo

**[1:12:32]** estamos dentro de Devian, no nos olvidemos de eso. Y esto lo vamos a instalar en ese Devian, ¿de acuerdo? Nos van a hacer falta para más adelante. Vamos a dejar que lo instale, ¿vale? Y una vez ha terminado, lo que vamos a hacer es un paso que hicimos antes, que

**[1:12:44]** es crear ese Init RAM FS con la información de Lux, lo que necesita luego el kernel para poder preguntarle al usuario el password y descifrar el contenedor Lux y entrar en el DBAN, ¿de acuerdo? Para eso sencillo. Vamos a hacer primero lo siguiente. Necesitamos modificar un fichero de configuración.

**[1:13:01]** nano etc. dracat.d fichero lux. Y dentro simplemente le vamos a decir que nos añada los módulos que vimos antes, host y para que nos acuñe este initram fs al sistema en concreto, que lo haga a medida. Vamos a crear con Dracat S initram FS, es decir, nos vas a

**[1:13:26]** crear el Initram FS en la carpeta TMP. Vale, parece que se está ejecutando correctamente. Y ahora con Yukify habría que crear ese fichero punto fial que va a ir dentro de la partición extendida. Pasar línea de parámetros al kernel, pero lo vamos a hacer de la siguiente manera. Esto sí es importante, ¿no?

**[1:13:47]** Vamos a ponerle root, pero sí hay que indicarle rd.lux. Name igual uid de SDA6. El nombre que le dimos, Devian Crypt about fi que ya lo tenemos montado, debeangiopro. Fi. Vale, vamos allá. lo ha creado. Y como último paso, habría que crear un hook en apt de este Devian para que

**[1:14:15]** cuando se actualice el sistema operativo, se actualice el kernel y otros ficheros como En RAM, FS y demás, se incluyan dentro del lugar correcto en nuestra FI, en nuestra partición extendida, ¿de acuerdo? Pero bueno, voy a obviar ese punto porque esto es simplemente una prueba de instalación para ver cómo funciona System D con

**[1:14:33]** volúmenes encriptados, ¿vale? Con lo cual yo ahora mismo voy a hacer un reboot. Pues le vamos a indicar Devian Genu Linux 13 Trixi. Vale, disculpar, había un error aquí. Es tiene que instalarlo en Bootloader FI. Linux devianpro.f. Ahí. Vale, aquí estamos viendo el primer síntoma de que lo hemos hecho bien. Nos

**[1:15:12]** está pidiendo la pass phrase o el password para el disco de Devian 13, de ese Devian Crypt. Voy a introducirla, ¿vale? Y aunque nos pone Arch login porque lo heredó del sistema que estábamos utilizando como anfitrión para instalar Devian, nos ha dejado entrar al login. Voy a utilizar

**[1:15:31]** root y voy a indicar el password. Y ahí estaríamos. De hecho, esto es un devian porque si hacemos un LSD boot, vemos todos los ficheros de 13 que vemos por aquí y así estaría instalada. Y con esto hemos terminado otro tutorial más. Como siempre, si te ha gustado y te

**[1:15:52]** ha servido, dame un like y suscríbete si quieres encontrar más tutoriales de este estilo en el canal. Leo todas vuestras sugerencias en comentarios y planifico un poco en función del tiempo que dispongo. Así que nos vemos en el próximo, que por cierto, ya os adelanto, va a ser Refin, el mítico.

**[1:16:10]** Un saludo. Ciaau.

