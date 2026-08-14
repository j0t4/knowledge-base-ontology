---
type: raw-transcript
title: "Network configuration in Linux from scratch (NetworkManager, Netplan, systemd, ifupdown, ip command)"
youtube_id: liR6BeQgF20
url: https://www.youtube.com/watch?v=liR6BeQgF20
slug: network-configuration-in-linux-from-scratch-networkmanager-netplan-systemd-ifupdown-ip-command
published: "2025-11-13"
duration: "25:44"
fetched_at: 2026-08-07
immutable: true
---

## Transcript

**[0:00:00]** Después de ver este vídeo, vas a conocer todos los gestores de red más utilizados en Linux para la configuración de la interfaz de red de tu equipo. Vas a aprender a identificar cuál de ellos está utilizando tu distribución Linux y cómo y dónde cambiar la configuración. Doy por sentado que conoces lo que son

**[0:00:15]** algunos conceptos básicos de redes como una IP local, una puerta de enlace, un servidor DNS. Los veremos en algunos ejemplos. Y simplemente remarcar que existen dos tipos de configuraciones, una configuración estática o manual y una configuración dinámica o automática. En la estática tú defines a mano la IP,

**[0:00:35]** la puerta de enlace, la máscara de red. En la dinámica o automática normalmente suele estar configurada contra un servidor de HCP, es decir, aquel que te sirve una IP cada vez que un dispositivo se conecta a esa red. Generalmente suele ser el router. En el ejemplo de cada

**[0:00:51]** gestor vamos a pasar de esta configuración automática a una configuración manual, de forma que vamos a entender dónde están los ficheros de configuración y cómo podemos cambiarlos para establecer esta forma estática. Y luego simplemente comentar que podemos dividir nuestra configuración en una configuración temporal o persistente. La temporal la establecemos mediante un

**[0:01:10]** comando muy conocido que es el comando IP, lo veremos al final del vídeo. Y la persistente, pues precisamente almacenaremos la configuración en algún sitio, generalmente un fichero. En Linux tenemos tres más un mecanismo de gestión de red o gestor de red, que son el mecanismo tradicional ifap down.

**[0:01:28]** En segundo lugar está Network Manager y por último System D que tiene su propio demonio de configuración de red y S+1 hace referencia a Netplan, que no es un gestor de red como tal, sino una capa de configuración intermedia que se utiliza en sistemas Ubuntu o basados en Ubuntu

**[0:01:45]** principalmente. Vamos a ver el primero. If Up Down. Ifap Down es el sistema de configuración clásico y todavía ampliamente utilizado en distribuciones como W to Server o Devian o incluso distribuciones minimalistas no tan antiguas y no destinadas solamente a servidores. Es el más simple de todos, como por ejemplo en esta máquina Devian

**[0:02:05]** Trixi 13 que tengo instalada y vamos a hacer una serie de pruebas aquí. If Up down es un conjunto de utilidades, principalmente los comandos if up y if down. Básicamente dos comandos principales para levantar interfaces de red y luego un sistema de configuración basado en archivos que controla las interfaces de red que

**[0:02:28]** precisamente las tenemos en el directorio ETC Network Interfaces. ¿Vale? Inicialmente vamos a ver cuál es nuestra interfaz. En este caso tenemos ENP0, que es la segunda. La primera es el Loop y vemos que tiene la IP 192 168 1 132. Vale, esta configuración en este sistema operativo se obtiene de etc., vamos a

**[0:02:50]** abrirlo con nano porque vamos a cambiarlo, etc. Network interfaces, ¿vale? Y aquí vemos el archivo en sí. tenemos definida loopback que es automática y después tenemos la primera interfaz ENP0S3 y está configurada de forma que obtiene su dirección IP por DHCP, es decir, que la dirección local 132 que hemos visto previamente se le ha

**[0:03:15]** otorgado mi modem o mi router aquí en la red local doméstica. Vale, si quisiéramos cambiar esta configuración, lo primero voy a comentar estas líneas que no nos interesan y aquí abajo voy a hacer la configuración de la nueva interfaz. tiene que ser auto e np0. Exactamente. Tiene que coincidir con el

**[0:03:34]** nombre que hemos visto previamente, que es el nombre de la interfaz. Y ahora definimos iface de interfaz np0 y net static porque estamos cambiando una configuración dinámica o por DHCP a estática. Y luego incluimos los siguientes parámetros. Adrés. Aquí le podemos indicar nosotros la IP que queremos para esta máquina dentro de

**[0:03:55]** nuestra red 192 168.1. punto, por ejemplo, 2011. Máscara de red 255 255 2550 porque la red llega hasta 192 168.1. El gateway en mi caso es 19218.1.1. Es la dirección del modem dentro de esta red. Vamos a indicarle los DNS name servers, que puedes ponerle el name server de

**[0:04:28]** Google, por ejemplo, o alguno que tengas en tu redal. Se pueden poner más de uno separados por un espacio 1.1.1, que es el de Cloud Flare. Y con esto sería suficiente. Guardamos. Y ahora si hacemos un CAT de este fichero, bueno, pues tenemos la configuración que le acabamos de añadir.

**[0:04:46]** ¿De acuerdo? Ahora mismo tenemos la dirección 132. se hemos cambiado a 2011. Y para aplicar el cambio tenemos que reiniciar el servicio system CTL. Si hacemos un estatus del servicio networking, que es el que está funcionando aquí, networking service, vemos que está activo. Y ahora lo que vamos a utilizar es el mismo eh comando,

**[0:05:10]** solo que vamos a hacer un restart al servicio para que adopte la nueva configuración. Ahí lo ha hecho. Si hacemos un IP de A, pues vemos que nos ha asignado la IP 192 1681. Vale, este servicio a partir de ahora, cuando se reinicie la máquina va a tomar

**[0:05:28]** la configuración de ese archivo de configuración en ETC Network Interfaces. Una de las desventajas de If Updown es que si desconectas la interfaz directamente, pues no se actualiza la configuración, es decir, no se reconfigura sola. Tendríamos que utilizar varios comandos para devolverla a la vida. No tiene un demonio o un

**[0:05:48]** proceso corriendo en background o de fondo como pasará con el resto de eh gestores más modernos. Lo hace al reinicio o bien lo tenemos que ejecutar de forma manual. Está más limitado en cuanto a configuraciones más complejas, por ejemplo, políticas de DNS especiales y no tiene una integración directa con

**[0:06:04]** escritorios, como sí veremos en los próximos gestores de red. Sí que es cierto que existe Ifap Down 2, que es una versión un poco más moderna del antiguo Ifap Down y tiene más opciones para configuraciones de red más complejas, por ejemplo, Vans o redes virtuales, redes puente y demás. ¿Vale?

**[0:06:21]** El siguiente es Network Manager. Network Manager NM es un gestor dinámico originalmente elaborado por RedHut. Su función es detectar, configurar y gestionar todas las redes del sistema, tanto de forma automática como de forma manual, y tanto en entornos gráficos como entornos de servidor, es decir, abarcar el amplio abanico que tenemos en

**[0:06:42]** Linux. Permite configurar las interfaces de tipo Ethernet, WiFi, VPN, VLAN. Permite administrar DHCP, el DNS, el enrutado y proveer una API para Debus. de bus es ese bus del sistema en el que se envían señales, digamos, desde la red y un interfaz gráfico, por ejemplo, cualquier aplicación puede consumir esos

**[0:07:02]** mensajes y realizar acciones al respecto. Un ejemplo claro es el icono, nuestro escritorio de el interfaz de red conectado. Cuando ocurre algún evento, una conexión, una desconexión o una nueva red wifi disponible y demás, entonces se actualiza acordemente. En esta distribución de Fedora Moderna tenemos Network Manager instalado. ¿Cómo

**[0:07:24]** lo sabemos? Pues lo sabemos porque haciendo un system CTL de Network Manager, pues nos va a decir que está corriendo y está activo. Los ficheros de configuración se encuentran en etc network Manager. Evidentemente aquí tenemos un fichero principal, networkmanager. Que contiene en este caso Fedora incluye bastante información. suele ser más

**[0:07:47]** sencillo. Aquí vemos algunas claves y bueno, toda la explicación porque luego cada distribución hace un uso diferente de los ficheros de configuración o los trata de una manera en concreto, ¿vale? Sin embargo, la base es la misma. Dentro de System Connections tienen que estar los ficheros adecuados a cada interfaz

**[0:08:04]** de red. Si hacemos un LS a ese directorio, en este caso no vemos nada. Eso no quiere decir que no exista, ¿de acuerdo? Porque tiene una particularidad. Network Manager maneja todo en memoria. Si queremos persistir algo, sí lo tenemos que sacar a fichero, pero en principio está todo en memoria.

**[0:08:19]** De hecho, si quisiéramos ver la verdadera configuración que está sucediendo y que está en memoria, tenemos que viajar al directorio Run, que es el directorio del sistema en el que se almacenan eh elementos dinámicos, digamos, volátiles o que persisten en memoria exclusivamente, como ficheros de log, en este caso configuraciones de

**[0:08:36]** red. Si nos vamos a ese directorio run y buscamos por network manager, vamos a ver que existe. Y aquí estamos viendo algo más. Estamos viendo system connections. En system connections tenemos dos ficheros pun nm connection, conexión cableada uno, que es la red principal esta que vemos aquí y luego

**[0:08:53]** tenemos la lootback. Vamos a hacer un cut a ese conexión cableada y bueno, perdón, hay que hacerlo con sudo, ¿vale? Y aquí estamos viendo la configuración que se ha tenido en cuenta para esta conexión cableada, que lo ha hecho él solo. Esto es una máquina virtual, pero bueno, tiene una

**[0:09:09]** configuración propia por DHCP, con lo cual tiene que tener la conectividad establecida de forma automática. ¿Vale? Aquí lo vemos. Al ser automático, pues en principio está obteniendo la información por DHCP. Si hacemos un IPA, pues vamos a ver que en este caso tenemos 192, 168, 1.13. Y ahora vamos a la segunda parte, es

**[0:09:29]** cómo establecemos una configuración estática. por ejemplo, asignar nosotros una IP concreta. Para eso tenemos que ver que Network Manager viene con varias utilidades. Una de ellas es NM Cli, ¿de acuerdo? Que es eh la forma de interactuar con el servicio. No es recomendable hacer cambios directamente en los ficheros o intentar crearlos a

**[0:09:46]** mano porque el demonio funciona de otra manera distinta, puede sobrescribir la información y al final no estamos consiguiendo nada. tenemos que utilizar las utilidades propias de Network Manager. En este caso, NMC es la utilidad básica que también tiene su complejidad como comando, que nos va a permitir establecer toda esta

**[0:10:03]** configuración de la manera que queremos, en este caso estática. Si hacemos un NM click connection show, vamos a ver la configuración que tenemos. Conexión cableada 1 por Ethernet y loopback, que ya lo habíamos visto antes en el fichero dentro de run. Si hacemos un NMK connection show de conexión cableada 1,

**[0:10:23]** pues aquí estamos viendo toda la información que vimos anteriormente, ¿de acuerdo? De hecho, algo más. Ahora, si queremos establecer nuestra propia configuración estática, tenemos que utilizar NMC con las siguientes consideraciones. Lo hacemos como sudo. Añadimos una conexión connection adopthernet. Me abro otra pestaña porque necesito conocer cómo se llama. Mi interfaz, en

**[0:10:49]** este caso es np0, el nombre de la interfaz con name. Nombre de la conexión static. Lo voy a situar en varias líneas para que se entienda mejor. IP versión 4. Y le vamos a indicar 192 168.1. 202/24. El gateway 192 16811. El DNS le voy a indicar los mismos que

**[0:11:16]** teníamos antes. El método tiene que ser manual, lo estamos haciendo ahora mismo. Le indico que la versión pun6 la ignore, no la vamos a utilizar. Y finalmente, connection autoconnect a yes. De acuerdo, ahí la ha creado con éxito. Y ahora aplicamos la configuración utilizando sudo nm click static e np

**[0:11:39]** 0s3. Vale, y ahí se ha activado con éxito. Si ahora hacemos un IP address show, pues vemos que le ha asignado la dirección 202, que es exactamente la que le hemos indicado. ¿Y qué ocurre en los ficheros de configuración? Pues vemos que se ha creado un fichero de configuración. Si

**[0:11:59]** nosotros hubiéramos creado este fichero de forma manual, es decir, con un nano directamente copiando el contenido aquí, pues eh vale, aquí nos lo muestra. Si hubiéramos hecho esto a mano, probablemente no hubiera surtido el efecto que esperábamos porque tiene que ser todo mejor a través de NMC, que es la

**[0:12:18]** utilidad que trae la propia aplicación Network Manager. ¿Vale? Y ahora vemos que existirían dos conexiones, una la que hemos creado nosotros y otra conexión cableada. Si quisiéramos eliminarla, pues lo tenemos fácil. Podemos hacer un sudo en McLet delete cableada uno. Vale. Y ahí la ha eliminado. Probablemente se nos haya actualizado

**[0:12:44]** aquí también. Efectivamente. Y para terminar vamos a ver System D Network D, que es el demonio que utiliza System D para manejar la red del sistema. Como ya sabéis, System D es un sistema de gestión de procesos del arranque y de otra serie de demonios y de servicios del sistema que se ha

**[0:13:02]** popularizado mucho últimamente. Networ D es un demonio o un proceso de system D que permite gestionar todo esto. Lo mismo interfaces, direcciones IP, rutas, VANS, todos los elementos gestionables de una red. Hay diferencias con Network Manager, no depende de debú, ese bus que decíamos del sistema para comunicarse

**[0:13:23]** precisamente con aplicaciones de un sistema gráfico. Y está pensado especialmente para servidores o para contenedores, también para máquinas virtuales o para sistemas minimalistas embebidos. Podemos ver un ejemplo en este Ubuntu Server. Vemos que es un Ubuntu Server. Aquí tendríamos que tener cuidado, aunque en este sistema ya lo he tratado, porque

**[0:13:44]** Netplan, como veremos después, es una particularidad de Ubuntu que es necesario bien desactivar o bien utilizar o saber utilizar, ¿vale? es esa capa intermedia. Lo vamos a ver en el siguiente punto. Ahora aquí ya ha sido desactivado. Simplemente para saber que estamos utilizando System D network D, hacemos un estatus de system de network

**[0:14:02]** D y vemos que efectivamente es un demonio, un proceso que está corriendo. El fichero de configuración concreto está en ETC Systender Network y aquí suele haber un fichero. En este caso yo tengo este, que antes de hacerlo vamos a hacer un IPA para conocer el nombre de nuestra interfaz que es NP0S3. También

**[0:14:20]** tiene la dirección IP10. Vamos a hacer un nano de fichinchero de configuración concreto que es etc network. Yo tengo este están numerados y aquí estamos viendo que ya hay una configuración, no la voy a cambiar, pero realmente yo le he dado la dirección estática 104, el gateway y el DNS.

**[0:14:39]** Simplemente ya estaba puesta una dirección estática. Se la voy a cambiar. Le voy a poner la 204. Lo voy a guardar. Y si hacemos un reinicio del servicio, pues debería tocar eh la IP y cambiarla a la nueva. En este caso será efectivamente 192 168 204. Vale, la

**[0:14:59]** configuración es bastante sencilla y tira contra un fichero concreto. Y por último vamos a comentar Netplan, que es un sucesor moderno de las distribuciones creadas o que parten Ubuntu. Lo más importante es recordar que Netplan no es un gestor de red como los tres que hemos visto anteriormente,

**[0:15:17]** sino una capa intermedia que se sienta encima de esos backends o renderers que los trata de forma directa. Es decir, nosotros creamos un archivo de configuración que puede ser renderizado utilizado por Network Manager o por system de network D y a futuro, si existiera uno nuevo, pues se podría

**[0:15:35]** adaptar esta capa intermedia a también utilizar ese renderer o backend. Canonical, la empresa que está detrás de Ubuntu, creó Netplan como una forma de unificar las configuraciones en una sola, tanto para servidores como escritorios o como entornos cloud. En concreto, a partir de la versión 17 de Ubuntu, Ubuntu Server 17 o mayor, se

**[0:15:56]** utiliza como renderer system D network D. Y Ubuntu Desktop, a partir también de la versión 1710 utiliza como renderer network manager. Vale, estamos utilizando aquí una distribución de Ubuntu. Voy a abrir una consola. ¿Cómo sabemos que estamos utilizando Netplan? Bueno, pues porque existe información en el directorio etcnet. Si hacemos un ls

**[0:16:17]** etcetplan, vamos a ver que hay varios ficheros. En este caso vemos que está 01 network. Hacemos un cut de ese fichero, ¿vale? Y aquí ya nos está indicando el renderer. En este caso es network manager. Esto corresponde con lo que decía anteriormente, es una versión de Ubuntu desktop, es decir, el escritorio

**[0:16:38]** no es el servidor y está utilizando un network manager, ¿vale? Y luego tenemos la configuración en cero, perdón, la configuración en el fichero 50 cloudinit.jyamel. Están numerados porque pueden sobrecribirse unos a otros. En este caso estamos viendo que, perdón, es necesario verlo con permisos. Vale, y estamos viendo que este

**[0:17:01]** ficherito tiene esta configuración en formato Yamel, que es versión 2 Ethernets, el nombre de la interfaz y nos está indicando que está utilizando DHCP para obtener su dirección IP. Hacemos un IP A, pues estamos viendo que la dirección IP que tenemos es esta asignada dinámicamente por nuestro router. ¿Está Network Manager activo?

**[0:17:24]** Está activo. ¿De acuerdo? Entonces, estamos viendo que hay una configuración de Netplan sobre Network Manager. Bueno, Netplan tiene sus propias utilidades. De la misma manera que utilizábamos NM Cli dentro de Network Manager, aquí tenemos otras utilidades. En este caso, Netplan funciona también como un comando propio. Si queremos alterar la

**[0:17:45]** configuración, vamos a hacerlo de la siguiente manera. Tenemos que cambiar la configuración de 50cloudinit.jyjamel. tenemos que cambiarla por este otro fichero que ya tengo guardado. Hubiéramos editado y hubiéramos añadido DHCP false, lo contrario que hay aquí, y le indicaríamos las direcciones. Queremos que sea la 1.34, las rutas por defecto vía 192 16811, es

**[0:18:09]** el gateway en este caso, y los name servers o DNSs. Yo directamente lo que voy a hacer es sustituir una por otra, ¿vale? De forma que lo tendríamos así. y tenemos nuestro fichero cloud init como queremos. Ahora, ¿cómo aplicamos la configuración? En vez de reiniciar un demonio, lo que vamos a utilizar es net

**[0:18:26]** plan. Vamos a hacer un sudo net plan try. Nos saca algunos warnings, pero en principio no debería haber ningún problema. Y me indica si quiero aceptar la configuración nueva o se revertirá en tantos segundos. Le digo que sí. Ahora vamos a indicarle sudo net plan generate. Y en este caso lo que está haciendo es

**[0:18:50]** crear a partir de ese yamel la configuración necesaria para el renderer que tenemos detrás. En este caso es network manager, nos está traduciendo eso a network manager. Si hubiera sido system D, network D, hubiera traducido a ficheros de ese otro render. Y ya por último hacemos un sudo netplan, menos

**[0:19:08]** debug para que sea un poco más informativo, apply para aplicarlo a la configuración del sistema. Bueno, aquí hay algo de información. Si saliera algún error, entiendo que tendríamos que corregirlo, pero en principio se ha aplicado. Si yo hago ahora un eh IPA, pues vamos a ver que la

**[0:19:25]** configuración es 192 168 34 de esta interfaz, que es exactamente la que hemos visto. No sé si os habéis fijado, pero el iconito de la red ha cambiado en función hacia yo establecía los comandos. Eso quiere decir que el bus del sistema está encontrando nueva información dentro de los mensajes que

**[0:19:42]** está arrojando Network Manager y aquí lo está representando, ¿no? Y por último, si estamos en un sistema que desconocemos, no sabemos ni qué distribución es o exactamente qué sistema o gestor utiliza por debajo para configurar la red, podemos proceder de la siguiente manera. He abierto una consola en mi sistema.

**[0:20:03]** En este caso es una versión de Pop OS, esta de aquí. Tengo claro que algunos no los va a utilizar porque son demasiado antiguos o incluso no son compatibles con el interfaz gráfico, pero podríamos hacer toda esa prueba para que nos quede claro. Por ejemplo, lo primero que vamos

**[0:20:16]** a hacer es mirar en el directorio etc interfaces. Si hacemos un LSD etc network interfaces, de hecho lo vamos a mostrar. vemos que no hay nada, realmente no hay información, con lo cual es muy poco probable que se esté utilizando. Luego, al ser Pop OS, que es una distribución

**[0:20:35]** basada en Ubuntu, podría estar utilizando un Netplan de fondo. Para eso, simplemente miramos la configuración de etc. ¿Vale? En este caso vemos que tampoco hay ficheros, con lo cual no se está utilizando o ha sido desactivada, ¿vale? Solo nos quedan dos opciones, una que es verificar si se utiliza network manager

**[0:20:54]** o system de network D. Para eso podemos utilizar System CTL Statute Network Manager. Me pide la contraseña. Y aquí vemos que está activo y corriendo, con lo cual es más que probable. Podríamos haber hecho lo mismo con el otro servicio, ¿vale? Y no se puede encontrar, con lo

**[0:21:11]** cual ya tenemos la certeza de que es network manager. Otra opción, en lugar de estatus puede ser active, ¿vale? nos dice que inactivo y en este caso está activo. Aquí lo tenemos muy claro, ¿vale? Entonces, como regla general, si estamos en una distribución que es clásica, antigua o

**[0:21:30]** minimalista, no tiene por qué ser vieja, lo más normal es que utilice ifap down. Para comprobarlo, vamos al directorio etc network y buscamos el fichero interfaces. Si tiene contenido, entonces es muy probable que se esté utilizando. Y si no, tenemos una doble bifurcación. Si estamos utilizando una distribución

**[0:21:46]** que es Ubuntu a partir de la versión 17 o basada en Ubuntu también a partir de esa versión podemos estar utilizando Netplan. Para comprobarlo vamos directamente al directorio etc/netplan. Si hay información es muy probable que se esté utilizando. Analizamos los bicheros de configuración para ver qué renderer hay detrás, si está network

**[0:22:05]** manager o está system de networe. Si no estamos utilizando Netplan, entonces más sencillo. Si esa distribución utiliza interfaz gráfico, lo más normal es que utilice network manager. Y si no es así, es un servidor, por ejemplo, entonces lo más normal es que utilice system de networkte. Y ya por último, una mención

**[0:22:23]** al comando IP, que sirve para manipular rutas. eh dispositivos de red, interfaces y túneles, ¿de acuerdo? De forma generalista. Pertenece a la suite IP Root 2 y es el sucesor de If Config, que aún así sigue funcionando para darnos información de redes, como veis aquí, o está ya en desuso, se mantiene

**[0:22:44]** por retrocompatibilidad quizás con distribuciones más antiguas. Lo importante de IP, aparte de que tiene muchas opciones, es recordar que habla directamente con el kernel de Linux, es decir, no está utilizando ningún gestor. Por lo tanto, si utilizamos IP, estamos saltándonos todos los gestores que pueda haber configurados en una máquina para

**[0:23:05]** directamente trabajar sobre el kernel e indicarle al kernel lo que tiene que hacer. ¿Vale? Por ejemplo, si yo en mi máquina utilizo IPA para ver la dirección que tengo, en este caso tengo adjudicada la 199 y yo quisiera cambiarla de forma temporal, porque eso es lo que hacemos de forma temporal con

**[0:23:22]** el comando IP, haría un sudo IP address. Hacemos un flash. Vale, ahí nos ha eliminado todas las direcciones de red que tuviera mi interfaz NP12. Ahora puedo hacer un sudo IP, añadir la dirección 192 168.1 punto pues si la 199 pues la 198/24. ¿De acuerdo? Ahí me lo ha añadido. ¿Y

**[0:23:50]** ahora qué ocurre? Bueno, si hacemos un IP A, pues estamos viendo que me lo ha cambiado. Me lo ha cambiado directamente. Y ahora, ¿qué ocurre? Dos cosas importantes, si reiniciamos la máquina, esta configuración se pierde precisamente porque hemos hablado directamente con el kernel y al reiniciar la máquina se va a volver a

**[0:24:06]** cargar con la configuración que en este caso Network Manager tiene preparada para él. Y segundo, si el demonio de Network Manager se reinicia o ocurre algún evento que haga que este se active, es posible que esta configuración temporal se vea sustituida. Si desconectamos si conectamos la interfaz, si reiniciamos

**[0:24:24]** el servicio, si se vuelve a aplicar una configuración almacenada, lo forzamos con un comando, etcétera. Podemos hacer la prueba de la siguiente manera. Utilizamos, ya sabéis, con Network Manager, utilizamos NMC con permisos cero. Vemos que nos lo ha desconectado. Ahí está. Y volvemos a hacer un connect. me dice que se ha activado

**[0:24:52]** correctamente. Hacemos un IPA y vemos que tenemos la dirección 199 cuando nosotros la hayamos modificado con la 198. ¿De acuerdo? Conclusión, hemos perdido la configuración que hemos hecho con IP. Importante recordarlo. Y hasta aquí el vídeo. Espero que te haya servido y que conozcas ahora las opciones que tienes de configuración de

**[0:25:09]** la red en cualquier sistema Linux y cómo llegar hasta encontrar qué estamos utilizando y qué ficheros de configuración debo tocar para crear, por ejemplo, una configuración estática o una configuración más compleja. De todas formas, la información la tienes en el manual de cada utilidad. Puedes hacer MAN de NMC, puedes hacer man de

**[0:25:28]** interfaces y te va a dar la información textual de esa utilidad en concreto donde puedes aprender a hacer configuraciones un poco más complejas. Si te ha gustado y te ha sido útil esta información, agradecería un like, suscríbete si quieres y nos vemos en el siguiente. Un saludete.

