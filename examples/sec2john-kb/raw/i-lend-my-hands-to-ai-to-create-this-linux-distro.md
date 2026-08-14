---
type: raw-transcript
title: "I lend my hands to AI to create this Linux Distro"
youtube_id: nDfc5L7Kybc
url: https://www.youtube.com/watch?v=nDfc5L7Kybc
slug: i-lend-my-hands-to-ai-to-create-this-linux-distro
published: "2026-05-27"
duration: "20:00"
fetched_at: 2026-08-07
immutable: true
---

## Transcript

**[0:00:00]** ¿Qué pasa cuando una inteligencia artificial deja de ser una herramienta y se convierte en el arquitecto de un sistema operativo? Hoy le he dado esa libertad a Yemini. He construido una distro Linux completa donde ella ha tomado todas las decisiones, desde la filosofía de diseño hasta el motor

**[0:00:15]** gráfico. Yo he sido sus manos, pero ella ha sido el cerebro. Te muestro el proceso de construcción que me ha ido indicando ella. Cargamos la distro en un entorno de virtualización y comprobamos la utilidad de lo que ella misma ha diseñado. Ella va a mandar hasta el final del vídeo y una vez lo probemos

**[0:00:30]** voy a cuestionar algunas de sus decisiones de diseño a ver cómo se defiende. Vamos a ello. Para que no se desmadre, tengo que darle un prompt que establezca algunos límites, pero no demasiado estrictos. Deben darle la libertad suficiente para que pueda tomar decisiones. Y este es el prompt. Hoy te

**[0:00:47]** traigo una sorpresa. Yo voy a ser tus manos para crear la distribución de Linux que tú desees. Tú serás el arquitecto del sistema y yo el ingeniero que sigue tus órdenes en la terminal con el objetivo final de crear una ISO funcional que podamos enseñar en este vídeo de YouTube.

**[0:01:01]** Acepto el reto. Me parece una idea fantástica para el canal. Como arquitecto del sistema asumo el mando del diseño. Como arquitecto tomarás todas las decisiones y debes pensar como mínimo en lo siguiente. Uno, ¿para qué tipo de personas va dirigida? por ejemplo, para profesionales de las tecnologías, sis

**[0:01:16]** admin, ciberseguridad, programación o para uso general o para recién llegados al mundo Linux. Dos, teniendo en cuenta el amplio espectro de distribuciones existentes, debes escoger qué proporcionará esta distro que no proporcionen las otras. No tiene que ser un gran cambio, pero sí una mejora sustancial. Tres, debes decidir qué

**[0:01:33]** filosofía tiene, como todas las distros de Linux. Cuatro, debes pensar un título adecuado y diseñar un logo para mostrar en Fastfetch. Cinco. Debes decidir un interfaz gráfico personalizado con un fondo de pantalla, una barra de herramientas tipo polibar y los gadgets que creas necesarios. Todo esto debe transmitir la filosofía que has

**[0:01:52]** escogido. Y seis, debes incorporar el software de base que crees necesario que traiga la distro por defecto, motivado por el perfil del usuario final al que va dirigido. Y algunos puntos importantes, debemos basarnos en una distro existente, no vamos a construir una distro independiente. Debes elegir la base a utilizar, Arch, Devian,

**[0:02:10]** etcétera. Tienes también libertad para tomar otras decisiones que estimes adecuadas respetando las anteriores. Luego también debes pensar por ti misma. No te bases en mi perfil de usuario que ya conoces. Y por último, recuerda que el objetivo es crear una ISO final funcional que podamos mostrar en KMU o

**[0:02:26]** en Virtual Box. ¿Tienes alguna pregunta? No responderé a nada que debas decidir tú. Recuerda, yo soy tus manos y tus ojos, no el cerebro. Aquí tienes el documento de diseño Blueprint de nuestra nueva distribución. Ponte los guantes, ingeniero, porque esto es lo que vamos a construir. Nombre de la distribución: Axiom Linux. Axioma,

**[0:02:43]** una premisa tan evidente que se acepta sin necesidad de demostración. público objetivo es para trabajadores de Deepwork. Trabajo profundo. Está pensada para programadores, analistas de datos, [música] escritores técnicos y creadores que necesitan máxima concentración. Filosofía, menos ruido, más señal. Una distro centrada en el teclado, minimalista y diseñada para evitar

**[0:02:59]** distracciones. El factor diferenciador, la mayoría de distribuciones que usan gestores de ventanas en mosaico tiling requieren horas de configuración y modificación de dots, los famosos Rise. Axiom Linux entregará un entorno Wland de mosaico ultrapulido, bellísimo y configurado de fábrica, integrando además herramientas de productividad como un bloqueador de notificaciones por

**[0:03:15]** hardware y un sistema pomodoro integrado en la barra de estado. Sistema base, Arch Linux. [música] Construiremos la ISO utilizando Archiso. Elegimos arch porque nos permite construir exactamente lo que queremos sin tener que desinstalar el Bluatware Software innecesario que traen otras distribuciones base. Es el lienzo en blanco perfecto para un arquitecto.

**[0:03:28]** Gestor de ventanas Hiperland Wan. Es moderno, rápido y ofrece animaciones fluidas que hacen que la experiencia en la terminal no se sienta tosca, sino futurista y suave. Barra de estado WBAR estará configurada en la parte superior con un diseño minimalista. Solo mostrará los espacios de trabajo, o el uso de CPU

**[0:03:42]** RAM, un reloj y nuestro módulo pomodoro personalizado. Lanzador de aplicaciones Ry versión Wland configurado a pantalla completa con un fondo translúcido. Estética y fondo de pantalla, paleta de colores basada en grises muy oscuros, [música] casi negros con un solo color de acento, un cian eléctrico brillante o un morado neón. El fondo de pantalla

**[0:03:56]** será una imagen abstracta oscura, geométrica, como un monolito o un eclipse. Store de notificaciones, suc un modo no molestar accesible mediante una tecla rápida. Software integrado. Terminal Kitty acelerada por GPU rapidísima. Explorador de archivos yazi por terminal escrito en Rust y Zunar para quien necesite. Gui editor Neobin

**[0:04:11]** preconfigurado para desarrollo y escritura ágil. Navegador Firefox con una interfaz modificada vía CSS para ocultar las pestañas cuando solo hay una abierta maximizando el espacio de pantalla. Productividad comodor o clic cuyos datos enviaremos a Wivar. ¿Qué te parece? Tú mandas. Gemini, ¿estás lista para definir la arquitectura de Axi Linux?

**[0:04:28]** Comienza la ejecución. Fase uno, preparación del contenedor. Vamos a crear un directorio de trabajo donde vamos a crear nuestra ISO MKDR Action Factory. Y aquí vamos a obtener ese boot strap de Arch Linux. Perfecto, ahí lo tenemos. Vamos a hacer la descompresión. Vale, si hacemos un LS, pues vemos que

**[0:04:46]** nos ha descomprimido todo esto. Voy a eliminar punto ZST, que no lo necesitamos ya para nada. Si hacemos un LSD root, pues vamos a ver los típicos directorios de la raíz de un sistema, en este caso Arch. Y como nos indica nuestra amiga IA, vamos a mover este

**[0:05:01]** fichero ROT X8664 a un directorio que se llame action, que va a ser donde trabajemos. Bueno, aquí nos indica que por razones de seguridad Archerinus trae todos los servidores de descarga comentados por defecto, así que vamos a necesitar activar al menos los principales antes de entrar. pues estamos viendo que hay bastantes server

**[0:05:20]** comentados y lo que está haciendo con esta instrucción es quitándoles el comentario, es decir, descomentando y lo va a hacer para todos si no me equivoco. Y ahora vamos a utilizar este comando system D ns spawn, es decir, nos va a transportar a ese contenedor y a la vez

**[0:05:34]** está transportando la configuración DNS de mi entorno anfitrión, además como solo lectura, para garantizar que ese entorno, ese contenedor, pues va a tener conectividad y traducción DNS de lo que podamos hacer dentro. Vamos a ello. Y veis que ahí estamos. Estamos como root en axiom y tenemos una cell. Ya

**[0:05:56]** estamos listos para trabajar. Fase [música] dos, preparación de la base Arch. Vamos a preparar esa base de arch. Lo primero vamos a lanzar un Pacman menos Key init para generar ese anillo de claves GPG. Segundo paso, un Pacman Key Populate Arch Linux va a importar y aprobar localmente las claves públicas.

**[0:06:14]** Vale, ahí está. Y por último, que me va a instalar las utilidades Archo, git nano. Vale, aquí nos está dando un error de acceso restringido al sistema de ficheros por el landlock que no está soportado por el kernel. Bueno, esto realmente es la utilidad de System D en

**[0:06:29]** spawn [música] que está bloqueando esta característica de seguridad. Como lo estamos construyendo dentro de un contenedor seguro controlado por nosotros, pues vamos a desactivar esta función temporalmente. Si no, no podríamos. Vale, vuelvo a ejecutar y ahí vemos que nos está descargando eh esas herramientas. Fase tres, [música] vamos

**[0:06:45]** a crear el molde de nuestra ISO. Archiso utiliza perfiles preconfigurados. Nosotros vamos a clonar el perfil oficial y lo vamos a mutar genéticamente para convertirlo en Axión Linux, que es bueno, es el template, ¿no? Digamos la configuración que utiliza de base eh Arch para todas sus ISOs y eso

**[0:06:59]** nos va a dar una plantilla, un esqueleto en el que poder trabajar. Action build va a ser nuestro nuevo directorio raíz. Bueno, vamos a bautizar nuestra distribución. Vamos a cambiar del fichero profiledeh. El nombre, lo vamos a llamar action. Y para cuando generemos la ISO al final lo

**[0:07:16]** mismo con pues vemos que tenemos una especie de plantilla inicial con todo lo necesario para esta ISO, ¿no? Vale, y aquí vemos algunos permisos que ya se da de base cuando queremos el sistema raíz de este, bueno, de este sistema operativo. Voy a añadir uno más. Como escuchábamos al principio, la nos ha

**[0:07:32]** indicado que va a incluir un script para hacer ese pomodoro. Vale, voy a incluirlo ya como un permiso a mayores. Repito, este archivo todavía no existe, pero existirá. ¿Vale? Y ahora vamos a incluir todo el inventario de aplicaciones que nos repetía la IA al principio, ¿no? Aquí estamos añadiendo Hiperlan, Waybar,

**[0:07:49]** Roffy Wayland, Kitty, la terminal, Zunar, Neopin para edición de texto, Firefox para navegación. Eh, oye, Gemini, ¿qué te parece si me pasas un pront para generar con inteligencia artificial el fondo de pantalla y el logo de la distro? Me parece una idea brillante. Siervo, ciervo, ahí te van.

**[0:08:06]** Vale, pues voy a generarlos. Fase cuatro, vamos a preparar el sistema de archivos de la ISO. Vamos a generar estos directorios. Vamos a ingresar ese asyart de nuestro logo de Fastfetch. Como Archiso usa Zsh, pues vamos a modificar el fichero punto zshrc. No le indicamos el logo, le indicamos la

**[0:08:24]** instrucción que se va a lanzar siempre y cuando abramos una consola, eh, o activar el buscador difuso, que es FZF y Zoxide, para que se inicien aquí directamente. ¿Vale? Y ahora vamos a configurar el autoarranque del entorno gráfico. Fijamos la zona horaria. Tiene que hacer eh un en este caso tengo que

**[0:08:42]** forzar un entorno seguro para Wayland Hiperlan como root en TTI1. También lo necesito porque voy a virtualizarla y también vamos a lanzar el entorno gráfico, ¿no? Lo vamos a hacer con esta instrucción, es decir, si hay un display, tenemos la TTI correcta, entonces ejecutamos Hiperland y además lo ejecutamos con I am really stupid.

**[0:09:01]** ¿Por qué necesito esta flag? porque estamos ejecutando Hiperland como root. Esto no es lo más aconsejable desde el punto de vista seguro, pero bueno, para esta prueba lo vamos a dejar así, ¿de acuerdo? Lo incluimos y ahora, como nos indica, aquí tenemos que copiarnos ese wallpaper a nuestra carpeta. Ahí lo

**[0:09:18]** tengo en descargas, descargado de la IA a esta ruta. Es una ruta referenciada desde no dentro del contenedor, sino desde fuera. Por permisos lo tengo que hacer con sudo. Perfecto. Ahí está copiado. Fase cinco, entorno gráfico. Tenemos que incluir esta utilidad su EBG dentro de nuestros paquetes. ¿Vale? Y

**[0:09:34]** ahora entramos en la parte interesante que es la configuración de Hiperland, nuestro gestor de ventanas. [música] ¿Vale? Bueno, para empezar esto lo estamos incluyendo dentro de un hiperland.com. En el autoarranque vamos a ejecutar esa wayb horizontal y además en la parte superior. Y aquí está su IBG cargando el background. Y después vienen

**[0:09:53]** pues una serie de h instrucciones que me ha dado la inteligencia artificial para hacer la estética que quiere él. Luego los atajos de teclado. Aquí estamos creando esos bindings de todo con la tecla de sú. Primero la tecla super es la tecla de Windows. Normalmente la navegación rápida entre espacios de

**[0:10:08]** trabajo o entornos de trabajo, el 1 2 3 y cu. Teclado español, por favor, si no es un suplicio. Ha incluido una herramienta de tipo posit. Luego la veremos. Simplemente se abre una pequeña ventana donde podemos hacer una anotación rápida. Y lo mismo para ese calendario, ese cale. Ahora vamos a

**[0:10:25]** configurar wbar, dónde queremos que se sitúe, la altura, pues el color, el formato, cómo va a salir la hora, el día y demás. Bueno, pues todo lo que se ve en esa barra superior que normalmente es muy típica en cualquier distribución, ¿de acuerdo? Y además aquí está incluyendo el custom Pomodoro, que luego

**[0:10:41]** lo veremos con más detalle, ¿vale? Y ahora no se nos olviden también los estilos, colores, estilos y demás que necesita para esa barra. ¿Vale? ¿De acuerdo? pues vamos a incluir la funcionalidad de Pomodoro. Dentro de User Bean vamos a incluir un script, un script que es muy sencillo. La técnica

**[0:10:57]** Pomodoro en productividad indica que se deben utilizar 25 minutos de trabajo intenso con un descanso de 5 minutos. Total, franjas de media hora, ¿no? Vale, entonces lo que estamos implementando aquí es simplemente un pequeño gadget en nuestra barra superior en el que se va a ver pues una especie de icono de tomate.

**[0:11:15]** Eso es un pomodoro, con un contador de 25 minutos para tenerlo visible mientras trabajamos, ¿no? Si le doy, lo reseteo y por supuesto le tenemos que dar permisos de ejecución. ¿Vale? Y hasta aquí tenemos nuestra ISO ya definida. Hemos modificado todo lo que necesitábamos, ¿no? Ahora vamos a hacer esa

**[0:11:29]** compilación. Fase final, está todo listo. Hemos borrado por si hubiera algo que no cogiera nada cacheado y utilizamos MK Arch ISO, es decir, en este working directory, en este action build work, va a desempaquetar eh pues todo, compilar y ch routear temporalmente para montar el sistema antes de comprimirlo, ¿de

**[0:11:49]** acuerdo? Entonces, nada, simplemente lo ejecuto y ahí vemos que ya está descargando todo lo necesario y esa ISO la podremos importar a nuestro entorno de virtualización, que en mi caso va a ser KEM. Bueno, ahora mientras está creando la ISO os comento, esto no ha sido una sola tirada de IA y

**[0:12:05]** directamente crear los comandos, crear la ISO y a funcionar. Cuando la he creado ha habido varios problemas en el arranque y demás que ya lo he ido incorporando, pero en aras de tener un vídeo un poco más curioso, pues me he ahorrado todos esos detalles. ¿Vale? Y ya ha terminado. Nos dice que ocupa 2 GB

**[0:12:22]** y está en este directorio cuando termine de copiar. Y ahora sí, vamos a crear una nueva máquina virtual y vamos a asociar esa ISO. [música] Elegimos Action. Vamos a darle 6 GB de RAM y cuatro cores. Acción Linux. Finalizamos. Bueno, pues ahí la tenemos. A ver, vamos a hacer la pantalla completa.

**[0:12:46]** Vamos a iniciarla. Vamos a ver si todo carga correctamente. Vale, voy a poner la cámara para este lado. Ahí. Vale, parece que Sistem D ya está arrancando todos los servicios, ¿vale? Y ahora en algún momento tendrá que llegar a esa consola inicial. Ahí está. Como hay un script inicial que carga desde ahí, pues

**[0:13:04]** está arrancando Hiperlan. Ahí lo vemos. A ver si carga el entorno. Vale, ahí lo tenemos. Pues la verdad es que el entorno es bastante chulo. Este logo así futurista Axium. Se ve que está generada por la marca de agua de Gemini con los escritorios 1, 2, 3 y cu ahora. Tenemos

**[0:13:26]** el pomodoro que ahora lo veremos cómo funciona y tenemos los recursos, el porcentaje de CPU y de RAM. Super intro. Ahí tenemos un terminal. Podemos abrir más de una. Super intro. Ahí nos ha abierto tres consolas. Si queremos cerrar alguna de ellas, pues SuperQ nos la elimina. Superden

**[0:13:47]** el tenemos el menú para seleccionar las aplicaciones. Voy a seleccionar Firefox y me lo vuelve a encajar en algún punto. Aquí lo que me fastidia es que sea en color blanco, debería ser color oscuro, porque esto está haciendo que necesite las gafas de sol. Vamos a probar el

**[0:14:02]** postit, [música] que para eso se utiliza super in. Bueno, y vemos que nos abre un posito, debería ser una nota más pequeña, pero bueno, aquí podríamos apuntar pues cualquier cosa. Vuelvo a darle a Super N y me esconde la nota. Vamos a abrir el calendario. Super C. Voy a ejecutar Bitop por detrás, que así

**[0:14:23]** pues estamos viendo el flujo de acciones y el uso de recursos de la aplicación. Le doy a la A. Añadimos start time, pues vamos a ponerle, ponemos más, vamos a poner 60 minutos. Ahí me lo he incluido como una nota y tiene aquí sus instrucciones de uso. Se guarda y para

**[0:14:39]** salir si quisiéramos entrar en modo focus, como nos indicaba la IA, tendríamos que, pues eso, crearnos un slot de 25 minutos con pomodoro. Y antes de eso, utilizamos Shift Super N y nos abre el panel de notificaciones y lo pondríamos en no molestar. Y ahora ya sí podríamos activar el pomodoro. Vemos que

**[0:14:59]** le da un clic y simplemente empieza una cuenta atrás de 25 minutos. Cuando termina, pues avisará diciendo que ya ha terminado y que te mereces un descanso de cinco. Si le vuelvo a dar, pues se vuelve a resetear, ¿de acuerdo? Es una funcionalidad muy sencilla. Ahí tenemos el tomatín. Si pulsamos super E, nos

**[0:15:16]** abre el navegador Zunar. Super Q para cerrarlo. Super 1, 2, 3 y cu. Estamos viendo allí arriba el cambio de los diferentes entornos de escritorio en el que podríamos pues por ejemplo [música] hacer esto para abrir el navegador lunar y me volvería al uno. Lo tendríamos cada uno en un escritorio distinto. Podríamos

**[0:15:38]** abrir NBIM todas las aplicaciones típicas de edición. Podemos utilizar FZF para buscar ficheros rápidamente de uso real del propio sistema operativo. Pero, por ejemplo, si queremos venirnos a este de aquí, yo le diré al intro, podemos utilizar. que al final es una especie de navegador de ficheros a través de la

**[0:15:56]** consola, como vemos aquí, pues podríamos navegar a través del sistema de ficheros desde la consola y viendo los ficheros que tiene cada directorio. Bien, no está mal, chulo. Ha sido una experiencia interesante, sin embargo, ahora voy a cuestionar algunas de tus decisiones de diseño y necesito que me des respuestas

**[0:16:13]** lo más argumentadas y razonadas posibles. ¿Vale? Acepto el reto, ingeniero. Como arquitecto de sistemas, defenderé mis decisiones bajo la luz de los objetivos que nos marcamos. Productividad máxima, minimalismo extremo y flujo de trabajo para trabajo profundo. Primera cuestión, ¿por qué escoges de base Arch y no Devian o Fedora?

**[0:16:28]** No es solo una cuestión de preferencia, es una cuestión de estrategia de mantenimiento y control del ciclo de vida del software. Escogí Arch porque Axiom Linux no es una distribución para un usuario que busca que funcione por defecto. Para eso ya está Ubuntu o Mint. Es una herramienta de precisión para un

**[0:16:40]** profesional. Arch es el único que nos permite construir una distribución que sea nada más y nada menos que lo necesario, manteniendo un ciclo de actualizaciones perpetuo. Axiom es Arch, ¿no? Por lo tanto, Rolling Relexs, ¿no crees que será propensa a errores con futuras actualizaciones? Todo lo contrario, la estabilidad

**[0:16:54]** absoluta es un mito. En entornos profesionales, el riesgo real es trabajar con software obsoleto o parches de seguridad retrasados. En Acción, mitigamos los fallos con BTRFS y Snapshots. Si una actualización causa problemas, el usuario vuelve al estado anterior en 5 segundos. Además, para los usuarios de acción, un error es una

**[0:17:09]** oportunidad de aprendizaje. No buscamos instalar y olvidar, buscamos entender cómo funciona nuestro sistema a fondo. ¿Qué harán los usuarios que encuentren problemas en una actualización? Tienen tres niveles de defensa. Primero, revierten el sistema al instante con un snapshot. Segundo, hacen downgrade del paquete específico y tercero, tienen acceso a la terminal para

**[0:17:25]** diagnosticarlo. Axiom no es para quien quiere que el sistema haga magia por él, sino para quien quiere ser el dueño absoluto de su entorno. Si algo falla, el usuario de Axiom sabe cómo repararlo. Y para instalar nuevas herramientas, si una herramienta existe, está en el AUR. No necesitas buscar instaladores.

**[0:17:38]** No necesitas añadir repositorios externos de dudosa confianza y lidiar con dependencias rotas. Y si necesito herramientas que no están en Archown, ¿qué hay de flatpack? Si una herramienta es tan nueva o específica que no está ni en los repositorios oficiales ni en el aur, axiom te da el

**[0:17:51]** control total del arquitecto. Tú compilas. Típica respuesta de una máquina. Flatpack es una solución excelente para el usuario de escritorio que quiere aislar aplicaciones masivas y no preocuparse por el sistema. Pero en Acción prefiero la integración nativa. Al instalar software de forma nativa, la aplicación comparte las librerías del

**[0:18:04]** sistema, corre más rápido y consume menos recursos. Háblame sobre el valor diferencial. En mi opinión, solamente veo un conjunto de herramientas que ya existían para productividad [música] y un detalle extremadamente sencillo de un componente contador Pomodoro. ¿Dónde está el valor diferencial comparado con un arch devian puro orientados a productividad?

**[0:18:22]** Axiom está sesgada hacia la eliminación de la distracción. Un devian o arch puro son un lienzo vacío. Axiom es un entorno de trabajo ya conectado. La diferencia no está en las herramientas, está en la orquestación. Axiom Linux no es un sistema operativo genérico. Es un entorno de trabajo preconfigurado para

**[0:18:34]** que la tecnología sea invisible y tú seas imparable. Lo que has visto no es una colección de apps, es un flujo de trabajo validado que me ahorra horas de distracción cada semana. Cada atajo, cada regla de ventana y cada script de la Wib tiene un objetivo, que tus manos

**[0:18:44]** no abandonen el teclado y tu mente no abandone el foco. Axiom es un sistema que te empuja a trabajar. Si instalas Arch Puro, tienes la libertad de instalar nome o miles de cosas que terminan distrayéndote. Axiom es un sistema opinado. Está diseñado para que el camino de menor resistencia sea el

**[0:18:56]** trabajo enfocado. Y la última pregunta, ¿qué te hace pensar que las personas que busquen esa filosofía full focus van a preferir axium a otras distros? La gente se distrae enseguida. ¿Qué hace Action para evitar eso? Y por otro lado, ¿cómo validas que los flujos de trabajo que has planteado van a funcionar en

**[0:19:12]** realidad? La gente se distrae porque sus sistemas están diseñados para captar atención, no para ejecutar trabajo. Axiom está asesgada contra el ocio. No te ofrece una tienda de aplicaciones llena de juegos o redes sociales. Te ofrece una terminal limpia y herramientas de deepwork. El sistema te invita a

**[0:19:25]** trabajar porque no hay ruido visual ni notificaciones intrusivas que te saquen del flujo. Acción Linux no compite con otras distros porque no busca usuarios, busca operadores. Si quieres un sistema que trabaje para ti, usa Ubuntu. Si quieres un sistema que te permita trabajar con el máxima velocidad, entonces Axiom es tu herramienta.

**[0:19:39]** Pues ya lo habéis visto. Axiom Linux. Amigos, ¿tú qué opinas? ¿Usarías un distro que te empuja a la productividad y al trabajo profundo exclusivamente? ¿Es necesario un sistema así para evitar distracciones y mejorar la autodisciplina? Si te ha gustado este reto, dale un buen like y suscríbete. Te

**[0:19:54]** leo en comentarios. Cuídate, un saludo. Chao. Usad acción. Saludos. Yeah.

