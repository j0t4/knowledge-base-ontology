---
type: raw-transcript
title: "I’m Using a 2018 Phone with Local AI That Sends Me Notifications"
youtube_id: 9-kGKQeMba8
url: https://www.youtube.com/watch?v=9-kGKQeMba8
slug: im-using-a-2018-phone-with-local-ai-that-sends-me-notifications
published: "2026-07-15"
duration: "20:34"
fetched_at: 2026-08-07
immutable: true
---

## Transcript

**[0:00:00]** Hoy resucitó un viejo teléfono móvil que tenía por casa totalmente olvidado y le voy a dar un segundo propósito. Este trozo de plástico viejo acaba de ejecutar un proceso complejo y me acaba de enviar el resultado en tiempo real a mi teléfono personal. He utilizado el poder de Linux para transformar un

**[0:00:14]** teléfono obsoleto en un miniservidor casero y autónomo. Gracias a su batería, tiene un propio site integrado por si se va la luz en casa y es capaz de comunicarse conmigo a través de mensajes, esté donde esté, dentro o fuera de mi red Wifi. Lo cierto es que todos tenemos tecnología antigua

**[0:00:28]** acumulando polvo en un rincón de nuestra casa. En este vídeo te voy a enseñar paso a paso cómo revivir y automatizar tu propio teléfono antiguo para que haga algo de utilidad. Te mostraré mi caso de uso real basado en inteligencia artificial local, pero lo mejor es que podrás adaptarlo a lo que tú quieras con

**[0:00:43]** dificultad mínima, o eso espero. Emplearemos Termux para acceder al teléfono, instalaremos la IA local más adecuada y correremos un script orquestador muy sencillo en Python que permita hacer una sola cosa, pero que la haga bien. Vamos a ello. Os voy a confesar una verdad. Soy un completo desastre para mantenerme informado. Me

**[0:01:01]** encanta el mundo Linux, la ciberseguridad y el software libre, pero en mi día a día suelo estar sumergido en 1000 historias y al final me acabo enterando de las noticias tarde. Estar atento al panorama con antelación me ha permitido traeros vídeos como el de la verificación de la edad de la UE o

**[0:01:14]** anticiparme a lanzamientos clave como los de Ubuntu 2604 o Fedora 44. Sé que este tipo de contenido os interesa, pero soy sincero, no tengo el hábito de abrir un lector de RSS cada mañana ni de revisar boletines de correo. No es por pasotismo, es que simplemente priorizo otras tareas o directamente se me

**[0:01:30]** olvida. Por eso necesito un automatismo, un agregador personal que cada mañana analice las fuentes técnicas que yo le dicte, digiera la información, me extraiga los tags técnicos clave que a mí me interesan y me mande una especie de boletín limpio directamente al móvil personal. Claro, montar esto de forma

**[0:01:45]** tradicional implica dos opciones. O pagas una suscripción en la nube mes a mes o dejas el PC principal encendido en casa 247. Pero mi ordenador consume demasiado como para tenerlo encendido todo el tiempo solo para ejecutar un par de scripts. ¿Por qué no usar un teléfono antiguo? Pensadlo bien, consume una

**[0:02:01]** miseria, se conecta la wifi de casa, tiene potencia de sobra para automatizaciones ligeras y encima si hay un corte de luz su propia batería internaúa como un sh. A mí me encaja el 100%. Una aclaración importante, si tu caso de uso es completamente distinto al mío y no quieres un boletín de noticias,

**[0:02:17]** no te preocupes, dos tercios de este tutorial te valen exactamente igual para tu propósito. Toda la infraestructura de cómo arrancar el servidor, meterla ahí a local y orquestar el sistema es idéntica. Solo tendrás que cambiar el último paso para adaptarlo a tu necesidad, ya sea monitorizar tus servidores, automatizar domótica o lo

**[0:02:34]** que se te ocurra. Hecha esta aclaración, saltamos a la pantalla. Empezamos. No es totalmente necesario si no quieres, pero en mi caso al tratarse de un móvil obsoleto de un familiar voy a realizar un hard reset del teléfono, es decir, restablecerlo a su estado original de fábrica. Este teléfono es un Xiaomi Mi

**[0:02:49]** A2 lite de 2018, tiene 4 GB de RAM y CPU de 8 cores a 2 GHz. En este caso debo apagar el teléfono, luego pulsar la tecla de encendido y volumen más y entrará en un menú de recuperación. Si tu modelo es otro, busca exactamente en internet la forma de hacerlo. En mi

**[0:03:06]** caso, al hacerlo, me da un mensaje de no command con esta especie de símbolo del androide tumbado y tengo que volver a pulsar encendido más volumen más para poder entrar en este menú. Aquí hay varias opciones, disculpar el tamaño de la letra. Buscamos la opción de eliminar los datos y restablecemos de fábrica. Al

**[0:03:22]** iniciar el móvil iniciará el asistente de inicio. Podemos hacer una configuración mínima del patrón de seguridad, conectarlo a la WiFi, etcétera, y pasar de todas las pantallas, configuraciones de Google y de Android que nos suele pedir el sistema cuando lo iniciamos por primera vez. Una vez tenemos configurado lo que

**[0:03:38]** queremos o lo que necesitamos, ya tendríamos acceso al mismo. Lo primero, vamos a permitir acceder al teléfono desde mi máquina Linux que veis aquí para trabajar más cómodamente. Para ello vamos a instalar el ADB, el Android de Back Bridge, que me permite tener la pantalla del móvil en la pantalla de mi

**[0:03:54]** Linux. Lo instalamos así. En mi caso ya lo tenía actualizado a la versión más reciente. Como comentaba, nos va a permitir conectarnos a una instancia de Android desde nuestro sistema y SCRPI nos va a dibujar la ventana, nos la va a mostrar en pantalla y nos va a permitir controlar a través

**[0:04:11]** del ratón y el teclado el Android device, es decir, en este caso el teléfono. Ahora, en el teléfono tenemos que activar el modo desarrollador para que podamos manejarlo por USB desde nuestro PC principal. Vamos a ajustes acerca del teléfono y en mi caso en este modelo tenemos que pulsar varias veces

**[0:04:26]** en este número de compilación hasta que ya nos avise de que el modo desarrollador está activado. Una vez activadas las opciones de desarrollador, ya aparecerán en el menú principal. Vamos a buscar nuevas opciones de desarrollador y activamos depuración por USB. Ya que estamos aquí, vamos a cambiar algunos ajustes. Vamos a

**[0:04:43]** aumentar el tiempo de suspensión para que no se esté apagando la pantalla cada poco. Vamos a ajustes, buscamos suspender y en tiempo de espera ponemos el máximo 30 minutos. Con esto activado, conectamos el teléfono con su cable USB al PC. Nos sale un aviso para confiar en este equipo. Le damos que sí y marcamos

**[0:05:02]** el check de confiar siempre en este equipo. Así no dará problemas. Ahora si hacemos un ADB devices, pues vemos que hay un dispositivo añadido que es nuestro teléfono móvil. Si en lugar de device saliera un autoice, tenéis que activar la opción de depuración por USB y permitir que confíe en el dispositivo,

**[0:05:19]** en este caso nuestro ordenador principal. Ahora vamos a configurar TCP IP, esa conectividad por el puerto 5555 y vamos a hacer la conectividad. Vamos a hacer la conexión a la IP del dispositivo. En este caso es la 129. Lo podéis ver en las opciones de la red del

**[0:05:34]** dispositivo qué IP os asigna vuestra IP local, al puerto 5555. Y ahí me está diciendo que está conectado. Y ya para rematar la jugada vamos a utilizar el comando SCRCPI conectándolo a la IP y al puerto previos. Always on top le damos un título a la ventana. Ahí vemos que se ha conectado y voa,

**[0:05:54]** aquí tenemos el dispositivo móvil y podemos manejarlo con el ratón y el teclado. Ahora, mi próximo paso en el teléfono es instalar Termux. Termux es una terminal de Android, es una aplicación de entorno de Linux, digamos, es más que un emulador porque simula un entorno de Linux minimalista y permite

**[0:06:13]** ejecutar comandos de línea de comandos en Linux directamente en un dispositivo móvil. Como ya tengo el acceso a través de ADB, lo podemos hacer directamente desde el propio teléfono. Pero una consideración, no podemos instalar Termus directamente desde la Play Store porque esa versión está obsoleta por determinadas circunstancias. Lo que

**[0:06:28]** tenemos que hacer es descargarlo desde la página principal de fdroid, fdroid.org. Buscamos el paquete Termux, simulador terminal y venimos a descargar FDroid. Aceptamos. Estamos descargando una punk en nuestro dispositivo móvil. Le indicamos que sí, que autorice la descarga de esta fuente. La instalamos. Esta aplicación es el gestor de

**[0:06:49]** repositorio, digamos. Tiene un repositorio propio. Y aquí podemos encontrar todas las aplicaciones. Estamos buscando la de Termux. Veis que aquí dice actualizando repositorios. Tardaba un poquillo. Y aquí eliminamos esto y ponemos termux. Y aquí un poco más abajo, nos va a salir nuestro emulador de terminal con paquetes. La

**[0:07:05]** vamos a descargar. Y ahora nos va a dejar instalada la aplicación Termux. Vale, una vez instalada, pues tenemos lo que parece ser una sell, ¿verdad? Por cierto, no lo he dicho, pero el móvil lo tengo totalmente desconectado de mi ordenador, es decir, al activarlo por IP la conectividad, pues tenemos la

**[0:07:24]** misma pantalla, no necesita estar con el cable conectado. Volvemos a la pantalla y ahora quizás sí es más cómodo utilizar el teclado para escribir en una cell. Lo primero que vamos a hacer es un upgrade de los paquetes. El gestor de paquetes de Termus es PKG, que es muy parecido a

**[0:07:39]** apt. Vamos a hacer un update y también un upgrade men y vale, y en principio ha terminado. Ahora mi intención es instalar SSH. ¿Por qué? Porque va a ser más cómodo manejar esta consola, es decir, establecer una sesión SSH entre el dispositivo móvil y el PC para trabajar mejor desde una consola nuestra

**[0:07:58]** propia. PKG, install, Open, SSH. y decimos que sí a todo. Otro paso previo que tenemos que hacer es cambiar la contraseña de este usuario, del usuario de Termus y le vamos a indicar una que nosotros sepamos con el comando pass WD. Vale, si hacemos un if config, pues vamos a ver que la IP que nos ha

**[0:08:16]** asignado nuestra propia red local es la 129, ya la conocíamos. Vamos a indicarle Huamai. Me dice que soy el usuario A154. Y ahora vamos a activar el servidor SSH. ¿De acuerdo? Y ahora sí, desde nuestro terminal, vamos a hacer una conexión SSH por el puerto 8022. Por defecto, en

**[0:08:36]** termus se abre el 8022 en lugar del 22 estándar y le vamos a indicar usuario@la, ¿de acuerdo? Le decimos que yes y nos pide el password. Eso quiere decir que ya está establecido en la conexión SSH y se lo ponemos. ¿De acuerdo? Estoy dentro del teléfono a través de una sesión SSH gracias a

**[0:08:57]** Termus. Hemos instalado correctamente Thmux en nuestro teléfono y además lo hemos desvinculado totalmente de mi PC. No necesita estar enchufado por el cable USB, solamente al principio para poder acceder a él a través de ADB. Además quería hacerlo, en vuestro caso puede no ser necesario, pero quería hacerlo para

**[0:09:13]** que se viera la pantalla en el vídeo. Instalando en Thmux, en el teléfono, el demonio SSHD, pues vamos a permitir que podamos hacer una conexión SSH desde mi máquina al teléfono, ¿de acuerdo? Y desde aquí podemos trabajar mucho mejor. Segundo paso, vamos a instalar una inteligencia artificial que para mi caso

**[0:09:30]** de uso va a ser interesante. Vamos a instalar oyama y los paquetes necesarios de Python para que funcione. Mientras se descarga, vamos a hacer otro paso en nuestro teléfono. Lo voy a hacer desde la consola de la derecha para evitar que el teléfono se congele cuando se apaga

**[0:09:45]** la pantalla, que en mi caso la tengo encendida, pero pueden pasar 30 minutos y colgarse. Utilizamos el comando Termux Wake Lock. permitir que la aplicación esté activa siempre en segundo plano. Vamos a permitírselo. Vamos a evitar que Android congele el hilo de ejecución de Termux. Así nos va a mantener la

**[0:10:02]** aplicación activa el tiempo necesario. Aquí lo he instalado correctamente. Recordar que aunque no lo parezca, estamos en el teléfono por SSH. Y ahora vamos a activar el servidor Oyama, que es un demonio que trabaja de fondo y es el que gestiona las inteligencias artificiales y los modelos en curso de

**[0:10:18]** fondo. ¿Cuál es el procedimiento habitual? Tenemos que descargar un modelo, eso lo hace Olama solo, pero tenemos que tener cuidado en cuál elegimos. Este dispositivo que estoy utilizando yo es un dispositivo muy limitado, es de 2018, tiene solamente 4 GB de RAM y 8 cores de CPU a 2 GHz, con

**[0:10:36]** lo cual tenemos que instalar el modelo adecuado. No podemos instalar uno que ocupe demasiado en disco ni tampoco que consuma demasiados recursos del dispositivo móvil. Los que podemos instalar para obtener los mejores resultados son los de Alibaba. Yo en mi caso, he instalado KWEN, el 2.5, el 0.5B

**[0:10:52]** es el más adecuado para mi dispositivos. Si necesitas encontrar tú uno, lo puedes buscar en internet. Hay varias páginas en las que en función de los parámetros de tu hardware, pues te va a indicar qué modelo es quizás el que mejor calidad te va a devolver. Si yo ejecuto esto, va a

**[0:11:06]** hacer una descarga del modelo, tardará un poco más. Sí que decir que va a ocupar 390 MB en disco, disco del teléfono, consumo de RAM menos de 1 GB en ejecución, que eso para mí es importante, y tiene 500 millones de parámetros, lo cual no es demasiado para

**[0:11:21]** los modelos que existen hoy en día, ni mucho menos, pero para la función que yo necesito de resumir textos me va a venir estupendamente. Luego lo vamos a ver funcionando. Tendríamos un paso más que es el Kwen 2.51.5B 5B que eh requiere 1,8 2 GB de RAM, que

**[0:11:38]** ahí ya se me va. Tengo 4 GB, probablemente Android ejecutando se lleve la mitad y me quedarían dos para el resto de aplicaciones. Este puede ir demasiado justo y sí que se va a notar que nuestro terminal se congela cuando estemos trabajando con él. Vale, ahí parece que está terminando. Cuando vemos

**[0:11:55]** este simólito es que ya está arrancando el modelo y ahora ya podríamos hablar con él. Recordar que esto lo estoy ejecutando en el teléfono. Vamos a pasarle un texto de prueba que tengo aquí. Resume en una sola frase en español este texto y vamos a descubrir cuánto tarda en resumirlo. Y

**[0:12:12]** veis que el rendimiento no es malo. ¿De acuerdo? Está haciendo un resumen de ese pequeño texto y bueno, en algún caso sí que he detectado que alucina alucina en términos de inteligencia artificial, pero para lo que yo quiero funciona bien. Podría instalar el otro modelo, el 2.51. Vale, ahí ha terminado y le voy a mandar

**[0:12:32]** exactamente la misma tarea. Yo creo que ahí vemos ya que está tardando un poco más a costa de que la información quizás sea un poco mejor, ¿no? Estamos sacrificando velocidad por calidad, pero como veis aquí ya se me va demasiado lento, ¿no? Probablemente estemos saturando el teléfono móvil, ¿vale? Y ahora el tercer

**[0:12:53]** paso, vamos a incluir dentro del teléfono móvil un script en Python que se ejecute cada cierto tiempo. Agente.pay. De acuerdo. Este script es muy sencillo. Me lo ha hecho la inteligencia artificial en dos patadas porque no tiene nada. Aquí voy a definir todas las URLs de las cuales yo quiero

**[0:13:09]** que mi script analice. Va a analizar el contenido y va a extraer las noticias, el título y otra serie de campos, ¿no? Para informarme a mí después. Entonces indicamos en un mapa, en un diccionario de Python todas las URLs en las que estamos interesados, muy Linux, Foronix, Ubun Log y algunas de ciberseguridad en

**[0:13:26]** mi caso, ¿de acuerdo? Todas las que tienen el feed por detrás te ofrecen una versión, digamos, máquina de la web o de la página principal de la que podía alimentarse un automatismo, como es el caso. Entonces, vienen estupendamente para hacer un parseo. Y de todas las URLs que vimos antes, lo que va a hacer

**[0:13:42]** es lo siguiente. Obtiene toda la información de la página web, la procesa, la limpia de TAX HTML y se la pasamos a la IA. Hace una consulta a la IA en la que le pasa el título y el cuerpo limpio, ¿de acuerdo? Esta función simplemente lo que hace es un prompt.

**[0:13:59]** ¿Veis aquí que es un prompt definido de forma sistemática? Le estamos diciendo a la IA que vimos antes de Oyama, el Kwen, que eres un extractor de metadatos técnicos especializado en informática. Ta ta ta. Tu única tarea es leer el texto proporcionado, identificar las palabras clave y devolverlas en una

**[0:14:15]** única línea separadas por comas. Si no fuera esto, yo estoy interesado en los tags porque de un vistazo voy a ver las noticias y voy a ver si alguna tiene algún tags que me interesa porque no lo conozco, porque me interesa en concreto ese tema o esa categoría, pero podríamos

**[0:14:29]** haberle dicho aquí que hiciera un resumen de la noticia. Y después creamos esta especie de análisis IA. Una vez lo tenemos, lo enviamos y aquí llega la tercera parte o la cuarta parte del script, que es cómo comunicamos esta información a mi teléfono personal, que lo tengo por aquí. Podríamos utilizar

**[0:14:46]** WhatsApp, podríamos utilizar Telegram, pero todos requieren instalar algún tipo de API o hacer algún tipo de alta, darse de alta en algún servicio y demás. Lo más interesante es utilizar Notify, que es un servicio de código abierto que permite directamente enviar peticiones post a un hub o un chat. ¿De acuerdo?

**[0:15:04]** Ahora lo vamos a ver en funcionamiento y es muy sencillo porque es gratuito. Simplemente yo desde mi teléfono móvil, luego lo veremos, tengo que enlazar la sala a la que mi automatismo va a escribir. Simplemente en cuanto se produzca esa escritura por post se va a actualizar, con lo cual lo tengo como un

**[0:15:19]** servicio más de notificación. Un directorio que se llame agente IA. Vamos a hacer un nano. Y le vamos a dar permisos de ejecución porque esto, recordar lo va a hacer el sistema, ¿de acuerdo? Todo de una. Y aquí directamente voy a copiarme el código. Guardo y ahí lo tendríamos. ¿De acuerdo? Antes

**[0:15:37]** de ejecutar este script, para hacer una prueba, voy a conectar mi teléfono personal y lo voy a poner en una pantalla aquí al lado para que lo veamos todos en el vídeo. Vamos a hacer la misma conectividad y ahí lo tenemos. Este es mi teléfono personal, lo voy a

**[0:15:49]** poner aquí a la derecha. Notify se descarga muy fácil desde el Play Store. Yo lo voy a abrir, ya lo tengo instalado. Y aquí tenemos que crear una nueva suscripción o añadir una sala, ¿no? ¿Cuál añado? la que hemos visto en nuestro código, que lo tenemos por aquí,

**[0:16:02]** ya lo habíamos definido previamente, se llama noticias 876/sj. Directamente le doy al más y la vamos a añadir y le doy a suscribir. Esto lo voy a minimizar y ahora vamos a la prueba de la verdad. Hacemos punto/agente.pi. He ido demasiado rápido. Tengo que instalar algunos módulos primero con pip

**[0:16:23]** y vamos a ejecutarlo. Vale, ahí está procesando. Estos son los mensajes propios. Ahora mismo estás trayendo los Ts técnicos para esta noticia y cuando acabe con una pues la envía. Ahí veis que acaba de llegar, ¿de acuerdo? y sigue con la siguiente. Yo he preferido que en lugar de que me lo haga

**[0:16:41]** todo en una, porque además Notify al ser un servicio gratuito y expuesto, pues tiene limitaciones al tamaño del post, pues e que lo haga de una en una, ¿no? Mandando esos fits de uno en uno. Y ahí veis que nos los está enviando desde el teléfono. está analizando con un script

**[0:16:58]** esas webs que yo he dicho que analice, extrayendo las noticias, pasándoselas a la IA local interna del teléfono, creando estas entradas y lanzándome notificaciones a la sala de noticias que yo tengo en mi teléfono personal, que si accedo, pues ahí veis cómo me las está dejando. Esta estructura es la que yo he

**[0:17:18]** decidido tener, ¿de acuerdo? eh podría e establecerse de cualquier otra manera, pero podríamos eh revisarlas rápidamente. Las que no me interesen las voy eliminando. Si veo alguna que me interesa, por ejemplo, a través de los tags, ya veis que aquí ha cometido algún error, eso es la local, pero bueno, eh

**[0:17:34]** lo que le estoy pidiendo es que saque los tags. Lo interesante también es que me pone el link para la fuente original, ¿vale? Haríamos así y me lleva a donde ha sacado el la información. Ahora que ya vemos que funciona, envía notificaciones, evidentemente tiene que hacerlo de forma autónoma. Para eso

**[0:17:50]** vamos a instalar una especie de Thmux scheduler, una especie de Chrome job nativo de Termux, ¿vale? Si venimos de nuevo a nuestra aplicación original Fdroid que vimos antes y buscamos por Thermux Appic, nos sale esta de aquí. La necesitamos. Como veis, es un plugin para eh la la app de Termus. Podemos

**[0:18:08]** utilizar Thmus Job Scheduler para indicarle, bueno, el PID, la ruta en completa hasta nuestro script autoejecutable agente.pi que hemos visto previamente. Esto es un número de segundos que son los segundos en 24 horas, es decir, que cada 24 horas lo ejecute. ¿De acuerdo? Si yo hago esto con persiste true hace que la tarea

**[0:18:27]** sobreviva, ¿de acuerdo? Que no lo he explicado. Y aquí ya me ha creado la tarea en sí. ¿De acuerdo? De todas formas, el comando para controlar las tareas eh programadas es Thermus Job Scheduler. Tengo la suerte de disponer de esta pantalla secundaria Samsung, que en la base tiene una docking con varias

**[0:18:43]** entradas USB a la que podemos enchufar el teléfono. Se trata de una carga lenta, con lo cual el teléfono solo se cargará cuando la pantalla esté encendida y eso me gusta porque puedo encenderla y apagarla con mi uso normal del ordenador y no conectarlo directamente a la red eléctrica, cosa

**[0:18:58]** que puede sobrecalentar el teléfono, tenerlo cargado demasiado tiempo o incluso provocar algún tipo de problema que no es deseable. Hoy lo hemos configurado como un agregador de noticias porque es mi caso de uso, pero las posibilidades de automatización aquí son infinitas. Pensadlo. Tenéis un entorno Linux completo que consume

**[0:19:15]** apenas 1 Wo de energía y que cuenta con un sistema de alimentación interrumpida por hardware gracias a su propia batería. Podrías programar este mismo script en Python para que monitorice la disponibilidad de tus servidores web o tus contenedores de Docker en casa y te mande un notify cuando algo crítico se

**[0:19:30]** caiga. Si te preocupa la seguridad de tu red, puedes usarlo como un Honipod o un script de escucha que te avise si detecta tráfico extraño en tu red local. conectarlo a la API de tu domótica en casa para que te notifique alertas de sensores de temperatura, cámaras, movimientos si es que las tienes. Y

**[0:19:45]** sobre todo esto, si lo ves adecuado, añadir la capa de inteligencia artificial por encima para, como en mi caso, me haga un resumen, me extraiga palabras clave, te categorizo un servicio, etcétera. Te he mencionado que Notify permite el camino inverso, es decir, podría escribir yo algo desde mi

**[0:19:59]** móvil personal en el chat compartido, actualizar mi script en Python para que lo detecte y reconozca este comando como una acción y que actúe en consecuencia. Pero ojo, esto requiere ciertación de por medio. Las posibilidades son muy grandes. Déjame en los comentarios cuál sería tu caso de uso ideal o si ya lo

**[0:20:15]** estás utilizando o mejor aún, vente a las comunidades del canal y nos lo cuentas en detalle. Os dejo todos los comandos y el scrip en la descripción del vídeo. Como siempre, si te ha gustado el vídeo, dale un buen like, suscríbete, todo ese apoyo hace que el motor siga en marcha para seguir

**[0:20:28]** trayendo contenido técnico al canal. Cuidaros mucho. Nos vemos en el próximo.

