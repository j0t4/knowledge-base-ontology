---
type: raw-transcript
title: "How to Unlock SUDO on Your Linux PC Using Your Mobile Fingerprint (Termux + PAM)"
youtube_id: gPDoHMVg14I
url: https://www.youtube.com/watch?v=gPDoHMVg14I
slug: how-to-unlock-sudo-on-your-linux-pc-using-your-mobile-fingerprint-termux-pam
published: "2026-07-21"
duration: "15:00"
fetched_at: 2026-08-07
immutable: true
---

## Transcript

**[0:00:00]** Abro una terminal, ejecuto, sudo Huamai, se requiere huella, recibo una notificación en el móvil, incluyo mi huella dactilar y el comando es correcto. Me he autenticado con mi huella dactilar en un teléfono móvil hacia mi PC de sobremesa. ¿Podemos usar el lector de huella del móvil como un

**[0:00:20]** mecanismo para autenticarme en mi PC de Linux? Sí se puede y en este vídeo te enseño cómo hacerlo. Cada vez que ejecuto sudo en mi terminal, mi PC y mi móvil se coordinan para avisarme de que mi huella dactilar es necesaria. Pero no estamos hablando de una simple

**[0:00:32]** notificación de adorno. Detrás de este invento tenemos varias cosas. Primero, un teléfono Android antiguo con lector de huella trasero con termux instalado y acceso a la red wifi local. Un proceso de fondo automatizado en Android con control de suspensión profunda o wiglock para que el sistema responda al

**[0:00:49]** instante, incluso con la pantalla del móvil apagada. una comunicación mediante sockets de red segura SSL entre el móvil y el PC y un mecanismo de autenticación propio para el módulo PAM que lo veremos en este vídeo. Ese que gestiona los mecanismos de autenticación de los usuarios del equipo. Nos olvidamos de

**[0:01:04]** escribir la contraseña en nuestro equipo para siempre de una vez por todas. No creo. Pero sígueme y te enseño cómo puedes hacerlo para que la huella de tu dedo sobre un móvil viejo con wifi sea una alternativa a teclear tu contraseña. Vamos a ello. La idea base es la

**[0:01:18]** siguiente. Por un lado, tenemos un móvil. En mi caso, voy a reciclar un viejo Xiaomi Mi A2 de 2018 que tiene lector de huellas trasero y red wifi donde he instalado Thmux, que es básicamente una terminal Linux para Android. La configuración de Thmux y el acceso desde mi PC por ADB al móvil ya

**[0:01:33]** lo hicimos en el vídeo anterior y te recomiendo que lo veas primero. En este tutorial partiré ya con esto configurado. Por el otro lado tenemos nuestro PC Linux conectado a la misma red. En mi caso utilizo mi PC personal con Pop OS. Sí, uso Pop OS porque me

**[0:01:47]** facilita la vida para creación de contenido. ¿Qué pasa? Como ambos equipos conviven en la misma red, pues pueden hablar entre ellos. En el PC tendremos un script Envas que se comunicará con el teléfono y esperará el veredicto de la huella. Este script lo engancharemos directamente en el motor PAM,

**[0:02:02]** concretamente dentro de la configuración de sudo, para que el sistema lo invoque de forma automática cada vez que requiremos de privilegios. Mientras tanto, en el móvil habrá otro script corriendo de fondo que recibirá esta llamada, despertará el lector de huellas del teléfono y mandará el resultado de vuelta al ordenador. Toda esta magia se

**[0:02:19]** coordina a través de sockets de red desde los scripts en bas. Inicialmente os reconozco que pensé en la vía rápida, utilizar Netcat, un puerto de escucha y con el comando con un eco okay enviamos el resultado OK o co de la huella. Pero claro, esto tiene un peligro enorme.

**[0:02:33]** Netcat no implementa ningún tipo de seguridad, inyecta los datos en texto plano por toda la red. Cualquiera que esté usmeando tu wifi o que conozca el puerto de escucha podría falsificar un paquete con la palabra OK o la que fuera, enviarlo a tu PC y saltarse la biometría por completo. Y estando en

**[0:02:48]** este canal, ¿qué hacer las cosas bien? En Casa del Herrero, cuchillo de palo. Pues aquí no. Vamos a securizar y cifrar de extremo a extremo la comunicación entre los scripts utilizando certificados SSL y SOCAT. A mi derecha el móvil por ADB y a mi izquierda vamos a hacer una conexión SSH a este móvil

**[0:03:05]** para tener una consola mejor. Ahí estaríamos. V mi máquina local vamos a crear los certificados que hemos estado comentando con Open SSL creamos un certificado para 365 días que llame PC. CRT y le he puesto el common name PC Linux spam, por ejemplo. Esto genera un par de ficheros, el certificado público

**[0:03:23]** y el privado. Los vamos a juntar ambos para crear un PC.Pem y les vamos a dar permiso 600 a ambos. Y lo mismo, creamos los certificados para el móvil con el CN mi lite móvil para identificarlo. Aquí se crean los dos certificados. Lo mismo vamos a juntarlos en un PEM tal que así.

**[0:03:40]** Y ahora solamente hay que transferir los necesarios al teléfono móvil. Aquí me estoy transfiriendo móvil.pipc. Al teléfono móvil, usuario IP y la ruta donde vamos a guardarlos temporalmente. Incluyo la contraseña y ahí se transfieren. Si hacemos un LS aquí, pues estamos viendo que tenemos móvilpen y pc. Voy a crear un directorio ths y los voy

**[0:04:01]** a mover dentro tal que así. Ahí los tenemos. Un pequeño inciso, este reto nació directamente en nuestra comunidad de Discord. Tienes el enlace abajo en la descripción. Vente porque allí estamos todo el día debatiendo sobre el mundo Linux, probando distros, compartiendo cacharreos como este y echando una mano

**[0:04:15]** si te encallas con cualquier problema. Y ahora seguimos. Seguimos configurando nuestro móvil y vamos a incluir nuestro primer script y lo vamos a guardar en la carpeta fingerprint. Pero primero vamos a ver de qué se trata muy rápido. Scriptmobilsecure. Vamos a establecer dos puertos. Un puerto de escucha en el propio teléfono

**[0:04:32]** 5002 y un puerto en el PC que será el 5001. Incluimos la IP de nuestro PC, la red local y aquí incluimos el certificado del móvil, el punto PEN y la CAP PC. Las dos son rutas a los ficheros que hemos copiado previamente. Lo que va a hacer este script es escuchar en un

**[0:04:47]** puerto cualquier notificación que venga del PC. Para eso utilizamos un bucle infinito, un bucle while y fijaros, estamos escuchando esta petición mediante un comando shocat. Lo que hace básicamente es establecer una conectividad por TSL utilizando los certificados que hemos creado previamente. Utilizamos también el common name para que no dé problemas con

**[0:05:05]** el nombre del host. Cuando recibimos una petición a este puerto 5002, lo que vamos a hacer es analizarla. Si contiene el string rec, hemos recibido una petición cifrada legítima. El primer paso es levantar o despertar el teléfono y para eso vamos a hacer esta instrucción AM y llamamos a la

**[0:05:22]** aplicación de Termux, que es la que veis ahora en pantalla. Damos un pequeño margen para que se espavile, 0,4 segundos y hacemos un par de acciones, ya que Termus nos lo permite. Hacemos un vibrate para que el teléfono vibre. Hacemos una notificación para que incluso me salga un sonido, luego lo

**[0:05:37]** veremos. Y después ya lanzamos el lector de huellas, Termus Fingerprint, que esto es muy sencillo. Puedo haceros la prueba aquí. Si hacemos un termous fingerprint directamente en el teléfono, pues vemos que me pide autenticación y yo puedo utilizar el teléfono, agregar mi huella y ahí estaríamos obteniendo un resultado

**[0:05:54]** de correcto. Si lo hubiera hecho y hubiera o hubiera esperado demasiado tiempo sin incluir mi huella de dactilar, el script falla y me devuelve un resultado un además veis que me ha da un time out. Ese Jason que hemos visto se almacena aquí en resultado. Si el resultado tiene la cadena success.

**[0:06:14]** Para eso utilizamos la función sendback, que es básicamente utilizar de nuevo Open SSL, esta vez con el destino del PC, puerto del PC, con ese esa cadena OK que nuestro otro script recibirá, luego lo vemos. Y lo mismo, si no enviamos un fail en nuestro móvil instalamos socat y

**[0:06:30]** dentro de nuestra carpeta fingerprint lo que vamos a hacer es un crear con nano el script mobilsecure.sh y le vamos a dar permisos de ejecución todo en la misma en línea y aquí dentro simplemente copio el contenido que acabamos de ver, guardo, salgo y ahí vemos el script. Y ahora vamos a hacer

**[0:06:45]** una prueba de este script. A la derecha tenemos el móvil por ADB, que es lo mismo que tenemos aquí en una consola por SSH desde mi PC local. Y aquí abajo tenemos dos terminales locales desde mi PC. Lo primero que vamos a hacer es ejecutar el script y lo voy a hacer

**[0:06:58]** aquí. Ahí está ejecutándose servidor criptográfico activo en el puerto 5002. Y ahora lo que vamos a hacer es lo siguiente. Vamos a establecer un puerto de escucha en nuestra máquina local que reciba el mensaje de nuestro script Mobile Secure desde el teléfono y desde otra consola vamos a hacer un envío de

**[0:07:13]** la señal rec que veíamos. Entonces, vamos a comprobar todo el proceso de forma manual. Nos ponemos en escucha en el puerto 5001. Ahí está a la espera de recibir resultados, ¿vale? Y en segunda instancia, lo que hacemos desde la última terminal es enviar la palabra reservada rec, que es la que está

**[0:07:28]** esperando mi servidor criptográfico aquí arriba que veíamos en el script. ¿De acuerdo? Si hago esto, habéis visto que mi móvil me ha pedido que me autentique. Si yo incluyo mi huella, respuesta segura enviada. Y en nuestra recepción, nuestra máquina local del PC, hemos recibido el OK. Voy a hacer el caso de

**[0:07:44]** uso fallido, es decir, que no proporciono mi huella. Entonces, de nuevo, vamos a volver a mandar la palabra rec. Veis que mi teléfono vibra y además emite un sonido, como le dijimos en las instrucciones, y ahora mismo está esperando a que yo me autentique. No lo voy a hacer. Vamos a

**[0:07:57]** dejar pasar el tiempo. Y vemos que ha recibido el fail. Lo he hecho de forma manual, pero esto va a ser todo gestionado por el siguiente script que vamos a ver dentro de nuestro PC. Ojo, porque el móvil debe tener algunos ajustes de energía configurados, que la pantalla no se duerma, que no tenga un

**[0:08:12]** bloqueo, etcétera. Muchos los vimos en el vídeo anterior, pero además hay que configurar los siguientes, al menos en mi caso. Opciones para desarrolladores, pantalla siempre encendida y tenemos que ir a aplicaciones. Tenemos las tenemos aquí ya sería Termus si lo que queremos hacer es en avanzado mostrar sobre otras

**[0:08:29]** aplicaciones permitido y lo mismo con Termus Appi. Y luego una cuestión con el bloqueo de pantalla que quede configurado solamente con ese patrón. Aquí veis que tengo la huella digital correctamente creada. Esto es un paso previo que hay que hacer. Entonces, aquí el objetivo es que el teléfono no quede

**[0:08:42]** bloqueado del todo, que las notificaciones interfieran con la pantalla de bloqueo inicial y tampoco queremos que quede encendida la pantalla siempre para que la batería le dure lo máximo posible. En función de tu dispositivo, tendrás que buscar la configuración que te ofrezca el mejor equilibrio. A mí esta que os enseño es

**[0:08:56]** la que mejores resultados me ha dado hasta ahora. Y damos paso a configurar el PC. Para eso tenemos otro script envas que va a ser este de aquí. Vamos a crear checkfingerprint.sh SH y lo vamos a guardar en la ruta user local BIN, ¿de acuerdo? Pues es una ruta estándar para

**[0:09:09]** incluir scripts, en este caso propios. Lo mismo, solo que esta vez estamos en el PC, no en el móvil. Vamos a incluir la IP del móvil, que es esta. Una cosa que no he comentado es si queréis que las IPs del móvil y del PC no varíen cada vez que se conectan o se

**[0:09:22]** desconectan de la red, lo que podéis hacer es incluir la asociación de IP concreta a la Mac dispositivo. Eso se hace en el modem de vuestra red local. Establecemos los puertos, el puerto de escucha y además agregamos un time out de 15 segundos. Esos 15 segundos van a

**[0:09:37]** ser los 15 segundos que tenemos para autenticarnos con la huella. Tener en cuenta que este script lo va a consumir el módulo PAM, que lo veremos luego. Incluimos los certificados en la ruta, en este caso, en este caso, en mi home thirds. Un mensaje según se ejecuta, que

**[0:09:50]** vendrá muy bien a la hora de hacer la prueba. Y aquí vamos a utilizar un fichero temporal, que además lo vamos a escribir en dev. este sistema de ficheros temporal en memoria para escribir un fichero que nosotros desde el script podemos confirmar si se ha escrito o no para

**[0:10:03]** tomar decisiones. ¿Vale? Primero nos ponemos a la escucha con un comando socat como hemos visto hasta ahora, pero tiene varias diferencias. Primero tiene el time out por delante, es decir, que deben cumplirse la escucha en menos de 15 segundos, ¿de acuerdo? Si no, dará un fallo. Y además el resultado, que será

**[0:10:19]** ese OK o ese fail, va a ir a un fichero temporal que hemos visto previamente, que es Fingerprint X en nuestra memoria. y además lo ejecutamos en background para que no nos bloquee el resto del script, ¿de acuerdo? Hacemos una pequeña pausa para darle tiempo y después hacemos el envío al teléfono móvil de la

**[0:10:35]** misma manera, un sock con todos los certificados al móvil y además le estamos pasando, por este caso es un gear string, le estamos pasando el string dentro del cuerpo de ese mensaje rec. Una pequeña comprobación, si el resultado anterior de esta operación no es cero, entonces tenemos un problema

**[0:10:52]** porque el móvil está apagado, porque no está conectado a la red, es decir, no hay conectividad con el móvil, con lo cual vamos a dar, eliminamos recursos y salimos con un código distinto de cero, es decir, un error. Si todo va bien, entonces lo que hacemos es esperar.

**[0:11:05]** Realmente estamos esperando a que se haga la interacción con el móvil o salte el timeout de 15 segundos. Y por último, recibimos la respuesta. Entonces, lo que vamos a hacer es leer el archivo temporal en memoria y después lo eliminamos. Esa respuesta la analizamos. Si contiene el string, okay, salimos con

**[0:11:20]** un resultado de cero. Esto, pam, lo va a leer y va a decir, "Ah, vale, pues se ha autenticado, vamos para adelante." Y si no, pues utilizamos un código distinto de cero para indicar error. Vamos a crear el fichero, check fingerprint en user local bin. Le damos permisos de

**[0:11:33]** ejecución y ahora vamos a incluir el contenido que hemos visto previamente. Guardo y ya lo tendríamos. Y ahora vamos a hablar de Pam. Pan significa plugable authentication module y es aquel que gestiona la autenticación en el sistema. La configuración de mi máquina está en pan.d. Aquí vemos que hay varios

**[0:11:49]** ficheros. El que estamos buscando es el de sudo. Para eso vamos a comprobar el fichero etco. Y aquí vemos lo que tiene tal que así. En esta posición vemos autenticación con huella deilar mediante script en el móvil y le indicamos lo siguiente. Out suficient panxec.sso So que es el módulo

**[0:12:08]** que hemos escogido, STD out para que sí que permita escribir en la salida cuando gitamos un sudo. Y aquí la ruta al script que acabamos de crear en user local Bin. Es importante utilizar la palabra suficient porque cuando tengamos el okay de la huella de dactilar te va a

**[0:12:23]** dar el acceso directamente. No es necesario que se autentique además con contraseña, evidentemente. Sin embargo, si el script falla porque cancelamos, porque no lo hacemos bien, no ponemos bien la huella, entonces hacemos un fall back a la siguiente forma de autenticación, que es proporcionar la contraseña de sudo de toda la vida. Y

**[0:12:39]** ahora vamos a hacer la prueba de fuego, ¿vale? Aquí arriba en nuestro móvil realmente y nuestro script se está ejecutando por detrás. Un detalle que no he dicho es que este script, claro, para no ejecutarlo a mano en nuestro móvil, aunque yo lo tengo totalmente encendido, siempre lo que he hecho es configurarle

**[0:12:53]** una tarea de que si se reinicia el teléfono por cualquier razón se lance este script, ¿vale? Eso se puede hacer con Thermos. Entonces, ya está todo listo. Voy a eliminar este terminal y voy a abrir otro nuevo. Voy a ejecutar sudo, por ejemplo, Huamai. Se requiere huella en tu dispositivo móvil. Ahí

**[0:13:10]** vemos que nuestro dispositivo ha despertado y nos ha enviado un aviso sonoro. Lo que hago es autenticarme. Pongo mi huella, lo recibe, respuesta segura enviada. Y vemos que efectivamente nuestro módulo pan nos ha dado el okay porque nos ha devuelto quién soy. Soy root, ejecutando como sudo nos devuelve usuario root, con lo

**[0:13:29]** cual lo hemos hecho bien. ¿Qué ocurre si por ejemplo ejecuto, voy a matar la terminal, abrir una nueva? Voy a volver a ejecutar un sudo LS, por ejemplo, y lo mismo hacemos el caso de fallo, no voy a hacerlo, voy a darle a cancelar, por ejemplo, recibimos el error y vemos que

**[0:13:46]** nos hace un fall introducir la contraseña como mecanismo alternativo. Esto está bien para, evidentemente, no quedarse bloqueado y ahí lo tendríamos. La verdad es que ver cóo la terminal se desbloquea al poner el pulgarán en el móvil que tienes apoyado en la mesa es muy gratificante. Por cierto, sé lo que

**[0:14:02]** estás pensando ahora mismo. Oye, Juan, esto está genial para sudo en la terminal, pero puedo usarlo para otras cosas, por ejemplo, para el login principal de la pantalla de bienvenida cuando enciendo el PC. La respuesta corta es sí, absolutamente. Recuerda que lo que hemos modificado hoy es el módulo

**[0:14:16]** Pam, que es el corazón que gestiona toda la autenticación de tu Linux. Si en lugar de modificar el archivo PAM de sudo te vas a los archivos de configuración de tu gestor de pantalla como GDM, SSDM o Light DM e inyectas el mismo script, podrías desbloquear tu sesión de usuario entera con la huella

**[0:14:32]** del móvil. Ahora bien, consejo de amigo, no te lo recomiendo para el login principal. ¿Por qué? Porque si tu máquina arranca y aún no se ha conectado la red wifi local o si tu móvil está apagado, te vas a quedar fuera de tu propio sistema en un bucle un poco

**[0:14:44]** molesto. Como siempre, os dejo todos los comandos detallados y los scripts listos para usar en la descripción del vídeo. A cambio, solo te pido un like, suscríbete si todo esto va contigo y déjame en los comentarios qué te ha parecido esta experiencia. disfrutar del Linux con el que parece que todo se puede. Un saludo.

