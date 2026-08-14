---
type: raw-transcript
title: "Termux: everything you need to know"
youtube_id: fyV8jjaoZMI
url: https://www.youtube.com/watch?v=fyV8jjaoZMI
slug: termux-everything-you-need-to-know
published: "2026-08-04"
duration: "18:43"
fetched_at: 2026-08-07
immutable: true
---

## Transcript

**[0:00:00]** Linux se instala casi en cualquier sitio. ¿Podemos instalarlo en un teléfono móvil? Por supuesto que podemos, por si acaso lo dudabas. Ahora bien, ¿cómo se hace? ¿Qué necesitas? ¿Cuánto te va a llevar a hacerlo? Llevo un tiempo cacharreando bastante con Linux en un móvil antiguo y he decidido

**[0:00:14]** dedicarle un tiempo al entorno Linux para smartphones con Android más popular y evolucionado que existe ahora mismo al alcance de cualquiera. Termux. No es solo una terminal. Thmus permite convertir tu teléfono en un entorno Linux real con compiladores nativos. integración con el hardware de Android, automatización y hasta un escritorio

**[0:00:31]** gráfico con Ubuntu. Spoiler, instalaremos XFC y también Ubuntu con el escritorio mate. Y importante, todo esto sin necesidad de routear el móvil y sin destruir el sistema operativo Android que trae de base. Si tienes algo de conocimiento en Linux y quieres trasladarlo a tu teléfono personal o quizás a ese móvil viejo que tienes

**[0:00:48]** guardado en un cajón, como es mi caso, este vídeo te interesa. Y como ya sabéis los que me conocéis, no me voy a callar solo contándotelo a cámara, te lo voy a demostrar directamente desde la terminal. esa herramienta que en este canal apenas nos gusta para que tú

**[0:01:00]** puedas replicarlo si te interesa. Soy Juan Sectu John y vamos a conocer Termux. Vamos allá. Te explico muy rápido lo que es Termux. Thermux es un emulador de terminal para Android y un entorno Linux. Repito, no es solo una app para escribir comandos, es una plataforma completa que se puede

**[0:01:16]** extender con muchos paquetes o adons. Ojo, para este vídeo me he basado estrictamente en su documentación oficial en su repositorio de GitHub, evitando la wiki antigua, que los propios creadores avisan que está en migración y tiene datos obsoletos en GitHub. Además, gestionan más de 60 repositorios de herramientas oficiales

**[0:01:33]** que analizaremos después. Tiene dos características técnicas importantes. Usa librería C de Android Bionic. Las distribuciones tradicionales como Buntu o Devian utiliza Angelic C y Alpine utiliza Masel. Termux en cambio, compila sus paquetes utilizando Bionic, la librería C estándar de Android. son la caja de herramientas que hacen lo mismo,

**[0:01:52]** traducir programas para el kernel, pero cada uno optimizado para el suyo propio. Termus cuenta con su propio gestor de paquetes basado en aptant sus propios binarios recompilados específicamente para funcionar en el entorno sin root de Android. Por otro lado, cuando decimos que además de un emulador de terminal es un entorno

**[0:02:10]** Linux, nos referimos a que está construido directamente sobre el kernel de Android. De esta manera no es una máquina virtual como Virtual Box que emula un procesador o un ordenador completo consumiendo recursos. Cuando ejecutas un comando en Termux, por ejemplo, LS para listar archivos o PIN para probar la red, la orden va

**[0:02:28]** directamente al kernel de Linux que ya está ejecutando tu móvil. Termus incluye herramientas y programas recompilados específicamente para entenderse con las reglas de Android Bionic. Por eso es tan rápido y ligero, no hay capas intermedias de simulación. Lo que lo hace realmente especial, quizás frente a otras opciones, es su accesibilidad.

**[0:02:46]** Primero, funciona directamente sin necesidad de routear tu teléfono y segundo, no requiere configuraciones complicadas para empezar a usarlo. Termux aprovecha el propio espacio de usuario para ejecutar un entorno Linux nativo dentro de su propio sandbox o contenedor. Se instala como cualquier app. ¿Qué requisitos necesita tu teléfono? Necesitas un mínimo de 300 MB

**[0:03:08]** de espacio libre en el disco para el sistema base. Versión de Android soporta desde la 5.0 hasta la 12. Si tienes Android 12 existen problemas conocidos que la comunidad está reportando activamente en GitHub. Arquitectura de CPU es compatible con casi todo, AR64, ARM, i686 y X8664. No es compatible con, por ejemplo, CPU

**[0:03:29]** Nvidia Tegra 2. El requisito fantasma, Neon Sim D. Mucha atención aquí. Thmux no soporta dispositivos ARM que no tengan neon SIM D. SIM D significa single instruction multiple data, una instrucción múltiples datos. Es una técnica que permite al procesador realizar la misma operación en varios puntos de datos al mismo tiempo. Neon es

**[0:03:48]** el nombre específico que le da ARM a esta tecnología de aceleración. ¿Por qué lo necesita Termux? Muchos de los paquetes de software modernos y herramientas de compilación que instalas desde el repositorio de GitHub de Termux como Termux Packages están optimizados para utilizar esta aceleración. Sin ella el rendimiento sería bajísimo o las

**[0:04:06]** aplicaciones directamente se cerrarían porque no entenderían las instrucciones del procesador. Este Xiaomi Mi A2 tiene Android 10 y utiliza un procesador Snapdragon arquitectura ARCH 64 que sí incluye Neon Sim D. Prácticamente cualquier móvil de gama media o alta de los últimos 8 a 10 años cumple con esto,

**[0:04:24]** dejando fuera solo a los dispositivos muy antiguos o procesadores muy específicos y recortados. Si buscas Termus en la Play Store, lo vas a encontrar, pero la documentación oficial es categórica. No la instales desde Google Play. La versión de la tienda de Google está obsoleta y no recibe actualizaciones, lo que causará errores

**[0:04:40]** constantes al intentar instalar paquetes básicos. Existen dos opciones de instalación. Una es utilizar FDroid y la segunda es descargarse la APK desde el repositorio. FDroid es un repositorio de aplicaciones de software libre y código abierto para Android. Es como un Play Store aparte donde puedes descargar y actualizar la app de Termux y otros

**[0:04:59]** paquetes. No es necesario instalar la app de FDOid para instalar Termux. Se puede descargar la APK de Termus exclusivamente desde el sitio web de FDroid en el lugar correspondiente. En mi caso, si la instalé en un vídeo anterior, te dejo el enlace con el minuto exacto en la descripción de este

**[0:05:13]** vídeo. Fdroid va un poco por detrás de las releases más inmediatas de Termus en GitHub y además, como veremos más adelante, no solo es la app de Termus la que necesitamos, sino otros paquetes o adons del repositorio que expanden la funcionalidad base. Importante, no debes mezclar fuentes. Si instalas desde FD,

**[0:05:31]** hazlo todo desde FD. Si instalas desde GitHub, todo desde GitHub. Si mezclas fuentes, los paquetes tendrán diferentes firmas y presentarán incompatibilidades que te darán problemas, entre otras cosas. Vale, en este vídeo voy a optar por instalarlo en mi teléfono desde GitHub. Entramos en el GitHub de Thmux, buscamos Thmux App, que es esta de aquí,

**[0:05:50]** y bajamos hasta ver el apartado release. Y una vez dentro de la release, en mi caso, para arquitectura ARM64. Y una vez está descargada, le decimos que instalamos esta aplicación. es abrir una PK. Le decimos que sí, que confiamos en ella y que la instale de todas formas.

**[0:06:06]** Instalada. Bueno, pues al abrir Termus por primera vez vemos que tenemos una terminal funcional en una distribución de Linux totalmente minimalista. Viene con su propio gestor de paquetes PKG o también apt. Y te preguntarás, ¿por qué existen ambos? Según los desarrolladores, la regla de oro aquí es usar PKG install para instalar

**[0:06:27]** herramientas o paquetes concretos de utilidades y utilizar aptade, un aptate únicamente para el mantenimiento general del entorno. De hecho, lo vamos a hacer ahora mismo. Con esto vamos a tener un sistema base actualizado, ¿vale? Se trata de un Linux normal que podemos navegar con nuestra terminal. Por cierto, estoy utilizando

**[0:06:46]** el teclado del teléfono y también mi teclado propio a través de ADB, como hemos visto en otros vídeos. Pero este terminal ya está habilitado para usar teclados o ratones externos y si los conectas al teléfono. Otra opción es instalar el servidor SSH en el teléfono y una vez instalado podríamos establecer

**[0:07:02]** una sesión SSH con nuestro teléfono desde una terminal de nuestro ordenador personal. Y desde aquí lo tengo más cómodo, es mi consola personal, puedo hacer copypaste de comandos y demás. Termux tiene más de 60 herramientas en su repositorio. Yo voy a analizar aquí las que me parecen más relevantes. Vamos

**[0:07:19]** a ello. El primer paquete interesante es Termux Tools. Termux Tools es una colección de scripts y pequeños programas que están diseñados específicamente para el entorno de Termux. Su función principal es ofrecer comandos que facilitan la interacción y la administración con el sistema Android. Es lo que entendemos por un

**[0:07:35]** paquete esencial o básico. De hecho, es tan básico que ya viene instalado en Thermos. Con Thmux Setup Storage lo que hacemos es establecer la comunicación con el sistema de ficheros del teléfono desde nuestro Termux y ahí tendríamos acceso a los principales directorios del teléfono. Con Termux Info vamos a

**[0:07:54]** recabar una serie de información interesante relacionada con el teléfono y algunas variables relacionadas con Thermux, la versión y otros datos. detecta la versión de Android. En mi caso es la 10, el fabricante Xiaomi y el modelo del dispositivo. Podríamos utilizar Thmux Open con una serie de parámetros para abrir algo indicándoselo

**[0:08:13]** al teléfono. Es decir, lo hacemos desde Thmux, pero realmente esta señal viaja al teléfono y lo abriría con una aplicación del teléfono. Si por ejemplo abrimos una URL, pues veis que en el teléfono se ha abierto lo que es un navegador y ha entrado en una página web. De nuevo,

**[0:08:28]** volviendo a Thmux, vamos a buscar Thmux API. Este de aquí. Este paquete es vital porque permite que tus scripts de Linux interactúen con el hardware del Android, como los sensores, la batería, la cámara o los contactos. Vamos a instalarlo de la misma forma. Lo abrimos, nos va a

**[0:08:42]** pedir que instalemos. En este caso es simplemente un panel informativo, pero esto nos indica que Thmuxapi está activo. De hecho, si vamos directamente a nuestro escritorio, vemos que nos va instalando las aplicaciones. Aquí las estamos viendo como iconos en el escritorio del teléfono. Ahora, desde la consola también tenemos que efectuar un

**[0:08:59]** paso que es PKG Install Termux Appable esa comunicación entre la aplicación en el móvil y nuestro Termux, nuestra Termux app. Y ahora ya con esto instalado podemos lanzarle comandos para utilizar el hardware del móvil. Por ejemplo, Thmux Battery status. Y me va a devolver este Jason. Me está diciendo

**[0:09:19]** que de salud la batería está bien. De hecho, está al 86%. No está enchufada. Efectivamente, tengo el móvil aquí. Como veis, no está enchufado. Podríamos actuar contra el vibrador del teléfono si hiciéramos un Thermux vibrate. Ahí me ha vibrado un poco. Podríamos utilizar también la linterna del teléfono.

**[0:09:35]** Hacemos un thermus Torch on y como veis ahí se ha encendido. Si hacemos un offríamos mandar una notificación, una notificación que va a llegar al usuario a través de, bueno, la API. Y veis ahí que ha salido como estás hoy. También si le damos los permisos adecuados podemos

**[0:09:52]** acceder a la cámara del teléfono. Si hacemos un termus cámara foto ajjpg. Me he copiado la fotografía a mi entorno local y podemos hacer un open de a.jpeg. Bueno, y vemos la fotografía que he hecho al frente. Toda esta API es muy interesante si tenemos un script o un

**[0:10:07]** programa que podamos estar utilizando dentro de nuestro Termux para hacer algo, fotografías, vídeo, lo que fuera, incluso algún programa que analizara esas fotografías y nos mandara un mensaje. Hay muchas posibilidades. También tenemos Thermux Styling. Voy a buscarlo en el repositorio. Es un adonado específicamente para personalizar la apariencia de la

**[0:10:25]** terminal mediante esquemas de colores. Básicamente, tunear la terminal. Podemos instalar iconos y otra serie de cosas. Como veis, no es una aplicación que pueda abrir, pero si volvemos a nuestra terminal, pulso con el botón derecho, le doy amor, voy a style y podríamos escoger el color y la fuente. Ya nos

**[0:10:42]** permite establecer algún tipo de esquema de color con el que estemos más a gusto si es que estamos utilizando el propio Termus en el teléfono. Y la fuente vamos a instalar, vamos a poner Fira Code. De hecho, veis que funcionan las ligaduras. Tenemos otras como Thmus Float para

**[0:10:58]** trabajar en una ventana flotante sobre otras apps y tenemos Thermus Boot para que tus scripts se ejecuten solos al encender el teléfono. Eh, yo lo utilicé para cargar un script que abre una comunicación con mi PC para autenticarme mediante huella digital en este otro vídeo. Programación. Si te gusta el

**[0:11:14]** móvil para programar y eres capaz de programar en él, Termus puede comportarse como un entorno modesto de programación, ¿vale? Para lenguajes como Python, Rust, C o C++ o Java. Con PKG podemos instalar cualquiera de los lenguajes y además nos instalamos algunas utilidades a mayores, Git, algún editor como micro, Neob, el que tú

**[0:11:34]** quieras. Pongamos, por ejemplo, que somos desarrolladores de C, pues vamos a instalar el Celan, que es el compilador nativo, la utilidad make de compilación y el de booger. Y de forma programática con un gear document creamos hola.C. Si lo abrimos desde el móvil, pues ahí veis que me incluye algo de formateo y

**[0:11:52]** colorido, podremos hacer una compilación y ejecutarlo desde el móvil. Ahí estaría. Vale, y ahora vamos con la joya de la corona, la que habéis visto en la intro. Vamos a pasar del servidor de escritorio al servidor gráfico. Voy a instalar un entorno gráfico en mi propio Termux, luego lo haremos en un

**[0:12:10]** contenedor con Ubuntu. He decidido instalar XFC en un entorno minimalista que apenas consume recursos, cosa que mi pobre Xomi agradecerá. Debemos realizar una instalación dual, una aplicación Android APK y un paquete dentro de la terminal. Primero tenemos que instalar el servidor gráfico. Para eso vamos al git, vamos a buscar en los repositorios

**[0:12:30]** y vamos a encontrar por la palabra X11. Aquí lo vemos. Y vemos dos opciones, Termus Appdebook Universal.apk. Este no nos interesa porque incluye dos cosas, incluye Termux y además Termus X11. Viene todo integrado. Nosotros ya tenemos Termus instalado, con lo cual la que nos interesa es esta de aquí abajo.

**[0:12:50]** Thmux X11 Universal Debug APK. Abrimos, instalamos de la forma convencional y veis que al abrirlo me aparece esta especie de ventana donde me dice que no hay nada conectado. Vale, este es como el visor X11 al que nuestro termux le va a lanzar toda la señal cuando creemos un

**[0:13:06]** entorno gráfico. Lo voy a dejar ahí para que se vea. Desde nuestra terminal SSH tenemos que ejecutar algunos comandos. El primero es X11 Repo, que lo que hace es activar el repo de X11. Instalamos Termux X11. Vale, ahora para mi Termux base vamos a instalar XFC, que es un escritorio muy

**[0:13:27]** ligero y que para mi móvil va a estar estupendo. Hacemos un PKG y XFCE y esto va a descargar bastantes dependencias. Esperamos unos segundos. ¿De acuerdo? Y antes de lanzarlo tenemos que configurar la salida de vídeo. Eso se hace con otro comando. Y ahora sí iniciamos el servidor gráfico X11 en

**[0:13:48]** nuestro display cero en background. Vale, ahí lo crea. Y a mi derecha veis que se ha activado esa especie de servidor. Lo que pasa es que ahora mismo no hay nada. ¿Veis ese puntero ahí que lo puedo mover con mi ratón? Y nos queda hacer un paso más que es el debost

**[0:14:03]** launng y le indicamos que la sesión gráfica que queremos es XFCE4, ¿vale? Y vemos que va tomando forma. Ahí veis el ratón XFCE, el logo. Y como veis, pues tenemos un entorno XFCE en nuestro teléfono. Si no lo veis, también lo estoy viendo en la pantalla de mi

**[0:14:20]** teléfono móvil. Hay que decir que se ve bastante pequeño, pero bueno, estamos viendo que es perfectamente posible instalarlo en el móvil. Una consola dentro de una consola dentro de una consola. Vale, voy a pararlo y ahora vamos a ir un paso más allá. Vamos a instalar Ubuntu 24 con el entorno de

**[0:14:34]** escritorio mate. ¿Cómo hacemos esto? Pues para empezar tenemos que instalar un componente que se llama Perroot Distro. Hacemos así con nuestro comando PKG. Es una utilidad escrita en Python que nos permite gestionar contenedores y ejecutar distribuciones Linux completas dentro del Android. Con el comando Perot Distro podemos ver qué distribuciones

**[0:14:54]** tenemos y no hay ningún contenedor instalado. Nos sugiere 2404, que es justo la que queremos, y vamos a instalarlo, simplemente ejecutar ese comando, ¿vale? y nos dice que para entrar dentro de ese contenedor con Ubuntu, pues eh utilicemos ese comando. Lo vamos a hacer. Ahí estamos dentro de

**[0:15:11]** una cell en root local host dentro de ese Ubuntu, de ese contenedor. Vale, en este punto tengo un Ubuntu 2404 solo como servidor o headless sin interfaz gráfico en un contenedor de Termux con Perrout. Y ahora vamos a instalar ese entorno gráfico. Como veis estoy instalando Mate Desktop Environment en

**[0:15:29]** lugar de XFCE. Está. Vamos a dejar que descargue todas las dependencias y lo instale. Bueno, y después de un buen rato instalando el entorno gráfico, tener en cuenta que este teléfono está bastante limitado. Vale, hemos terminado. Voy a hacer un exit. Voy a volver atrás. Recordad que estábamos en

**[0:15:43]** el contenedor de Ubuntu y voy a iniciar de nuevo el servidor gráfico que lo habíamos matado la sesión anterior. Ahí está. Volvemos a hacer login en Ubuntu. Hacemos un export display del display cero y también vamos a aplicar esta otra variable que es lipg always software, es decir, fuerza al renderizado por

**[0:16:03]** software en lugar de hardware. Vamos a poner en el teléfono nuestro visor. Ahí está. y lanzamos mate. Vale, ahí en teoría está cargando todo el entorno de escritorio y lo veremos en algún momento aparecer a la derecha en mi teléfono. Ahí sale un error y vemos que empiezan a

**[0:16:20]** aparecer ciertos elementos del escritorio mate, la barra inferior y la superior con el menú. Vamos a darle unos segundos más. Ahí vemos cómo aparece el fondo mate característico de este escritorio y podríamos intentar hacer algo. Control T para que nos habla una terminal. Podríamos abrir la calculadora. de mate. Ahí la vemos

**[0:16:42]** y ahí lo estamos viendo, muy pequeñito, pero como veis es fiel reflejo de lo que está pasando en el teléfono móvil a la par. Y bueno, pues aquí vemos Ubuntu con el escritorio mate en un teléfono de hace 8 años. Evidentemente, Termux no busca superar a un PC de sobremesa en

**[0:16:58]** potencia bruta. La verdadera ventaja es portabilidad total, autonomía de batería, bajo consumo y un entorno Linux completo que cabe en un bolsillo. Algunos usos reales. Entorno de desarrollo, tamaño bolsillo. Programar y depurar en C, C++, Python, BAS, Go, en cualquier parte. usar compiladores nativos como Celang, Make, GDB y

**[0:17:17]** editores gráficos ligeros sin depender de la nube. Puedes usarlo como laboratorio y servidores en local, montar servidores web, engs o apache, bases de datos o APIs para hacer pruebas sin costear a WS o azur en la red. Puedes usarlo como un sandbox o un entorno de pruebas aislado, pruebas

**[0:17:32]** scripts o configuraciones sin manchar tu PC principal, administración de sistemas en movimiento, estación remota con múltiples terminales, monitores de recursos y gestión de servidores vía SSH desde cualquier lugar. Puedes realizar automatización y procesamiento de datos pesado con herramientas de consola tipo sed, WK o GRP. Y modo PC de sobremesa

**[0:17:50]** improvisado, conectas un teclado ratón Bluetooth o un doc USBC a una pantalla y tienes una estación de trabajo ligera para redactar, revisar código o trabajar en Git, por ejemplo. Lo que no debes esperar. Expectativas reales. Una navegación pesada. Olvídate de abrir 20 pestañas de Chrome con vídeo en 4K.

**[0:18:07]** Docker nativo. Perrut no permite la virtualización ni el aislamiento del kernel que exige Docker. Y procesado 3D pesado, el renderizado gráfico va por software, no es para juegos 3D ni edición de vídeo. En resumen, Thmux no va a sustituir a tu ordenador de trabajo, pero convierte un móvil viejo

**[0:18:23]** que tenías en un cajón en una alternativa con Linux totalmente gratuita. Dime en los comentarios, ¿ya lo usas en tu día a día o tienes algún teléfono guardado al que le vayas a dar esta segunda vida? Si te ha gustado el vídeo, deja un buen like, suscríbete para no perderte los siguientes y nos

**[0:18:38]** vemos en el próximo porque habrá más. Cuidaros.

