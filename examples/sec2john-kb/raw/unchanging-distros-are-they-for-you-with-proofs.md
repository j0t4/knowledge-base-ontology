---
type: raw-transcript
title: "Unchanging distros: Are they for you? (with proofs)"
youtube_id: gU6ezBnbkbY
url: https://www.youtube.com/watch?v=gU6ezBnbkbY
slug: unchanging-distros-are-they-for-you-with-proofs
published: "2026-03-26"
duration: "16:44"
fetched_at: 2026-08-07
immutable: true
---

## Transcript

**[0:00:00]** Hoy vas a aprender lo que es una distribución de Linux inmutable. Y antes de que lo digas, no, no es una jaula de cristal en la que no puedes modificar nada, ni tampoco es un sistema recortado para principiantes que no saben utilizar la terminal. La inmutabilidad es un

**[0:00:12]** paradigma de diseño con luces y sombras. Te recomiendo que te quedes hasta el final, donde pondremos todas las cartas sobre la mesa y te ayudaré a decidir si las cistros inmutables son para ti. Pero primero vamos a indagar sobre ese blindaje llamado inmutabilidad y lo vamos a poner a prueba en una distro

**[0:00:28]** conocida llamada Basite, una distribución gaming basada en Fedora con la que voy a explicar cada concepto que hace de una distribución inmutable lo que es. Vamos allá. Para entender una distro inmutable primero hay que quitarse una idea de la cabeza. Inmutable no significa no poder cambiar nada. El sistema operativo no es un

**[0:00:46]** bloque rígido de hielo inamovible. Si así fuera, pues no podrías guardar tus archivos, cambiar el fondo de pantalla, ni tampoco podrías actualizar el navegador, sería algo inútil. La inmutabilidad en Linux se refiere a la arquitectura del sistema de archivos. En una distro tradicional como Devian o Arch. El sistema de archivos es un

**[0:01:05]** conjunto de ficheros que tú como usuario root puedes modificar, mover o borrar a tu antojo. Una desventaja de esta libertad es que un comando mal tirado o una actualización inestable puedan llegar a romper tu sistema. En una distro inmutable como Basite, el sistema operativo base vive en un compartimento

**[0:01:21]** blindado. Técnicamente esto se logra montando el directorio raíz, específicamente el directorio/user, como solo lectura. Esto crea una separación real entre los archivos críticos del sistema y tus datos personales. En esta terminal de Bassite vamos a ejecutar algunos comandos para verificar esto. El directorio raíz lo vemos muy parecido a todos los que hemos

**[0:01:42]** visto con algún directorio más, pero hacemos un mount, tubería grab, pues vemos que sobre el directorio raíz aparece la flag read only, es decir, el sistema operativo nos está diciendo claramente puedes mirar pero no puedes tocar. Y esto lo podemos demostrar intentando eliminar con RM - RF un

**[0:01:57]** directorio importante del sistema, por ejemplo, User Bing, donde están los binarios de los programas que normalmente utilizamos. Y aquí vemos el resultado, sistema de ficheros de solo lectura no nos deja eliminar nada. Es decir, no hay forma de borrar accidentalmente una librería importante del sistema, más que nada porque el

**[0:02:14]** hardware tiene prohibido escribir en ciertos directorios, eso sí, mientras el sistema está corriendo. Ahora bien, ¿qué si es mutable? ¿Qué sí podemos modificar? Pues en nuestro directorio home, que es este de aquí, podemos crear cualquier cosa. Ahora voy a ejecutar un comando para revisar exactamente en qué directorio sí

**[0:02:34]** podemos escribir, es decir, aquellos que no están montados como solo lectura, ¿vale? Estamos viendo que los directorios read only es el directorio BIN, donde se almacenan los binarios, las aplicaciones y las librerías o ejecutables críticos. Liv y Lip 64 son librerías necesarias para la ejecución de binarios importantes. Si quieres ver

**[0:02:54]** una serie muy rápida en clave de humor de los directorios de la raíz del sistema explicados en Linux, te la dejo por aquí enlazada. RPMS SB bin son binarios exclusivamente reservados para el superusuario el administrador del sistema SIS ROT y como menciono user. De todas formas probablemente BIN y ese BIN

**[0:03:12]** sean enlaces a el directorio user como estamos viendo aquí. Pausa de un segundo. Si te está gustando lo que ves y estás aprendiendo algo nuevo hoy, deja tu like y suscríbete. Me gusta hacer este tipo de vídeos, pero requieren preparación y necesito todo vuestro apoyo. Y ahora seguimos. Y ahora

**[0:03:29]** una pregunta que te hago. Si el sistema es de solo lectura, ¿cómo se actualiza el sistema? No, existen varios mecanismos, pero el principal es OST, una especie de gitos del sistema. Lo vamos a explicar en un segundo, pero hay otros igual de válidos y funcionales asociados a su distribución concreta y

**[0:03:45]** la filosofía de la misma. Por ejemplo, el estilo Openuse. Snapshots del sistema de ficheros Btrfs. Es ese sistema de ficheros novedoso con capacidad de snapshoting, es decir, una foto del estado de todos los ficheros. Utiliza las funciones nativas de Btrfs para realizar una captura antes y después de

**[0:04:05]** un cambio grande, permitiendo viajar en el tiempo si algo falla. el estilo Steam OS o Android, que son particiones A B. El disco tiene dos particiones idénticas con el sistema operativo. Mientras tú usas la partición A, el sistema operativo se actualiza en la partición B y solo intercambia ambas en el momento

**[0:04:23]** del arranque. Y tenemos el enfoque de Nyxos, enfoque totalmente declarativo, no usa una imagen estática, sino que construye todo el sistema a partir de un archivo de texto. Ostri es el estándar en el ecosistema de Fedora. La forma más fácil de pensar en OSTRI es como el Git

**[0:04:39]** para el sistema operativo. Ya sabéis que Git es un repositorio generalmente de código en el que podemos ir actualizando cambios en ficheros de un proyecto, de un desarrollo de software, etcétera. Aquí lo utilizamos para los ficheros del sistema operativo. En una distro mutable o normal, cuando instalamos algo, lo que

**[0:04:55]** hace el sistema operativo es modificar ficheros del sistema y lo hace directamente sobre el disco. En una distro inmutable, el sistema operativo se gestiona por comits o imágenes completas. Cuando hay una actualización, no se descargan parches sueltos, se descarga un estado nuevo completo del sistema. Podemos ejecutar el comando rpm

**[0:05:14]** ostry y le preguntamos por el estatus. Aquí vemos que hay un punto delante de una imagen del sistema y tenemos otra por detrás. Esta de aquí es nuestro sistema actual sobre el que estamos corriendo. Esta segunda es nuestro respaldo, nuestro salvavidas. En este momento son prácticamente idénticas. ¿Qué ha pasado aquí?

**[0:05:35]** Es curioso, no sabía que Basite hacía esto con el puntero. Si hago así, acaba viéndose más grande. Bueno, así lo vais a ver perfecto. Si agito mucho el mouse se me acaba poniendo gigantesco. A futuro, cuando hagamos un RPM OST upgrade, de hecho podemos hacerlo o no es necesario actualizar el sistema, sino

**[0:05:53]** que podamos instalar un nuevo paquete, la de arriba va a cambiar a la nueva versión y la de abajo se quedará como estaba, versión vieja, para que puedas volver atrás en cualquier momento. En esta estructura no vemos un listado de miles de paquetes, vemos una versión firmada que viene directamente de un

**[0:06:09]** servidor de contenedores. Si rompo algo en mi sistema, tengo una copia de respaldo que me va a servir para recuperarme. Pero ojo, ¿y qué pasa con las configuraciones personales que puedas tener, por ejemplo, en el directorio ETC, lugar donde se almacenan ficheros de configuración y otras personalizaciones que utilizan los

**[0:06:25]** programas de tu equipo? Si el sistema se reemplaza por uno totalmente nuevo, ¿perdemos los cambios? No, gracias a un concepto que se llama Freeway Merch. El sistema compara tres cosas: la configuración original de la versión que tienes, tus cambios personales y la configuración que trae la nueva versión.

**[0:06:42]** Luego las fusiona automáticamente. Es por eso que tu sistema se mantiene estable, pero tus preferencias siguen ahí. Sudo Ostr admin config div. Vale, estamos viendo archivos marcados con una M, archivos marcados con una A. Los archivos marcados con una M son aquellos que han sido modificados. y la A, los

**[0:07:00]** que han sido añadidos. Estos son los archivos que el Freeway Merch que hemos comentado va a proteger. Cuando Basite se actualice, OST mirará este listado y dirá, "Vale, voy a poner una nueva versión en el sistema, pero estos archivos específicos no los toco porque el usuario los ha modificado." ¿Vale?

**[0:07:17]** Vamos a buscar, por ejemplo, el fichero ETC pass WD y vamos a ver qué nos dice Ostri al respecto. Nos dice que está modificado, se ha añadido algún cambio del archivo original o el que venía de nuestro sistema y además este pass WD con un al final es un archivo de backup,

**[0:07:34]** por eso lo está añadiendo como un extra. Esta se genera de forma automática cuando se editan usuarios. Una cosa que no he comentado es que en sistemas inmutables, como por ejemplo Bassite, existe una copia de nuestro directorio etc, digamos. separa lo que hemos modificado de lo que no se ha modificado

**[0:07:50]** y está corriendo en el sistema. Tenemos nuestro directorio etc, que es este, ¿de acuerdo? Y tenemos nuestro directorio user etc. Uno es modificable, el otro no. Entonces, podemos hacer una diferencia de lo que se ha modificado de un fichero a otro. Veíamos que pass WD se había modificado. Si hacemos un DIF

**[0:08:08]** de etc passw, que es el actual, con nuestro user etc pass WD. De acuerdo. Nos está diciendo que se ha incluido un nuevo usuario. Esto es porque este usuario que estoy utilizando se ha añadido durante la instalación de Bassite. ¿Qué quiere decir esto? Que cuando Basite se actualice, por ejemplo,

**[0:08:28]** la versión 44, detectará que tenemos cambios locales, los fusionará, mantendrá los usuarios nuevos que pueda traer la nueva versión de Fedora y respetará el usuario que tenemos definido aquí. y así lo hará con todos los ficheros que hayan cambiado. En una distro tradicional, actualizar el sistema es como una operación a corazón

**[0:08:47]** abierto. Los archivos se reemplazan en caliente y si el proceso falla a la mitad o se va a la luz, puedes acabar con un sistema que no arranca. En distros inmutables como Bassite, las actualizaciones son atómicas. Esto significa que el sistema nunca está en un estado intermedio. O se aplica

**[0:09:03]** completa o no se aplica nada. Mientras tú sigues trabajando, el sistema descarga la nueva imagen en segundo plano y la prepara en una capa aparte. No es hasta que arrancas cuando el puntero del gestor de arranque apunta la nueva versión. Y aquí viene una ventaja. Si esa nueva actualización tiene un

**[0:09:19]** error, la versión anterior sigue en tu disco, lista para volverse a ejecutar. Y ahora vamos a instalar un paquete pequeño, por ejemplo, el comando HP, típico para ver los recursos que se están consumiendo de la máquina. y nuestro sistema va a crear ese nuevo despliegue. Vale, ahí parece que está

**[0:09:34]** instalándolo. Bueno, fijaros que el sistema está trabajando. Yo puedo seguir utilizando otras aplicaciones. Evidentemente no estoy bloqueado y al terminar el sistema dirá que es necesario un reinicio. Vale, bueno, ha terminado, ha tardado un poquito más de lo que esperaba, pero ha creado lo que tenía que crear y me está diciendo que

**[0:09:51]** tengo que reiniciar. Si ahora mismo ejecutamos RPMO street status, vemos que nos ha aparecido una nueva entrada. Nosotros seguimos en esta, pero esta, este nuevo deployment está pendiente del reinicio y nos indica que la los packages, los lered packages es Hop, porque hemos añadido ese programa, de hecho no podemos ejecutarlo todavía.

**[0:10:13]** Vamos a reiniciar y nos vamos a quedar un momento en la pantalla de group en nuestro gestor de arranque. Vale, estamos viendo una versión activa de Ostri y Ostri 1. Ostri 0 es la actualización que acabamos de hacer y Ostri 1 es la anterior por si quisiéramos volver atrás. Imaginaros que

**[0:10:28]** en lugar de instalar un programa tan sencillo como HTP, pues hubiéramos instalado algo que pudiera ser más disruptivo o más grande. Podríamos volver entre una y otra sin problemas. Vamos a ejecutar la primera y vamos a comprobar que todo funciona. Vamos a logarnos, ¿vale? Vamos a ejecutarlo y ahí períamos HTP en funcionamiento.

**[0:10:48]** De nuevo, si el sistema es de solo lectura, ¿cómo instalo aplicaciones? Y aquí viene una diferencia importante. En una distro inmutable, el software o las aplicaciones no se mezclan con el sistema operativo, sino que se apilan encima en compartimentos separados. El estándar aquí es flatpack, a diferencia de los paquetes tradicionales dev o pun

**[0:11:07]** rpm. Las aplicaciones en Flatpack vienen todas con sus librerías en una caja o sandbox. Esto significa que puedes instalar Spotify, Steam o Discord sin miedo a que la actualización de algunas de estas aplicaciones rompan el sistema. Para instalar aplicaciones podemos ir al gestor de aplicaciones propio del interfaz gráfico, bazar y aquí podremos

**[0:11:25]** seleccionar simplemente cualquier aplicación que esté disponible en Flathub. Entraríamos en la tienda, buscaríamos por categoría la aplicación que estamos dispuestos a instalar, pero bueno, lo vamos a hacer desde la consola. Por ejemplo, una pequeña calculadora, es una aplicación básica, ha terminado de instalar y ahora lo que hago es ejecutarla de esta manera con

**[0:11:44]** Flatpack Run or Genome Calculator. Y ahora debería abrirme la calculadora y aquí la tenemos. Bajo la aplicación y se ejecuta al instante dentro de su espacio. No hemos tocado ningún fichero ni ninguna librería en user. Si la borro, mi sistema operativo sigue completamente impoluto. Y ahora otra pregunta interesante. ¿Qué ocurre si

**[0:12:04]** eres un usuario avanzado y utilizas Linux para programación o para desarrollo de software? ¿Utilizas compiladores o programas que solamente están disponibles desde los repositorios de Arch de Devian? Para eso, la solución que te da una distro inmutable es la conenerización. Aquí la herramienta es distrobox y es un pequeño truco. Permite

**[0:12:23]** correr una distro mutable o sucia dentro de tu distro inmutable. Ahora vamos a crear un subsistema mutable para demostrar precisamente esto. Distro box men n lo voy a llamar laboratorio. Y por ejemplo, vamos a utilizar una imagen de devian. Devian latest. La última. obtenemos la imagen, ¿de acuerdo? Ya nos dice qué comando tenemos

**[0:12:47]** que ejecutar para entrar. Bueno, pues ha terminado. Y como veis estamos dentro de una especie de caja, ¿no? En la que tenemos una distribución devian instalada. Aquí estamos viendo que estamos utilizando el comando aptate dentro de un devian. Dentro de nuestro site, por ejemplo, podemos instalar Fast Fetch dentro de este contenedor, dentro

**[0:13:06]** de este devian y ahí lo tendríamos y vemos que claramente es Devian. Entonces, fijaros, es un poco como lo mejor de los dos mundos. Estamos utilizando aptedor para instalar lo que queramos aquí. Y nuestro anfitrión Basite, nuestra distro inmutable, no se va a enterar de cualquier cosa que yo haga aquí dentro,

**[0:13:25]** incluso aunque rompa completamente este sistema. Cuando Valve diseñó el Steam Deck, se enfrentó a un reto único. ¿Cómo logramos que millones de personas utilicen Linux sin que rompan el sistema base? La solución que introdujeron fue la inmutabilidad de estimo S. Al bloquear el sistema base, Valve se asegura de que todas las consolas del

**[0:13:44]** mundo tengan la misma versión del sistema operativo. Esto garantiza el soporte técnico y permite que todos los juegos funcionen de forma ecoáime para todos. Pero como sabes, no es solo Valve, es también tu smartphone, tu Android o tu iPhone. Ya utilizan este modelo de particiones protegidas desde hace años. Lo que estamos viendo es que

**[0:14:03]** el escritorio de Linux va adoptando poco a poco la arquitectura que ha hecho de los móviles los dispositivos probablemente más estables del mercado. Ojo, Basite no es estimo S, sino una alternativa comunitaria que lleva esa filosofía a cualquier hardware. Y ahora vamos al cierre. La inmutabilidad no es

**[0:14:21]** ni mejor ni peor que el modelo tradicional de Archo de Devian. Es simplemente una arquitectura distinta con objetivos diferentes. Los pros o hechos son los siguientes: estabilidad, es prácticamente imposible de romper el sistema operativo base. Fiabilidad, actualizaciones atómicas sin fallos, recuperación, los rollbacks nativos inmediatos y la limpieza. El host se

**[0:14:43]** mantiene siempre impoluto. Y las contras, las realidades puede generar cierta fricción operativa, los reinicios para cambios en el host. También necesitamos más espacio en disco para almacenar las actualizaciones. Existe una curva de aprendizaje que no es para todo el mundo, que consiste en aprender nuevos flujos como Flatpack o Distro Box

**[0:15:01]** y luego que es más rígida, es menos flexible para hacks profundos del kernel. Ahora, ¿para quién es un sistema Linux inmutable? Idealmente, esto no se aplica a todos los perfiles. Un usuario con estas características lo encontrará agradecido. Primero, alguien que busca una estación de trabajo o una consola

**[0:15:17]** que simplemente funcione. Quiere instalar aplicaciones sin miedo a que el sistema se rompa. Valora la seguridad de poder volver atrás en el tiempo. Es un desarrollador, alguien técnico que necesita entornos aislados para, por ejemplo, pruebas de software o viene de ecosistemas como Macos, Android o Steamos. Ahora, ¿para quién no es un

**[0:15:37]** sistema inmutable o quién podrá encontrar fricción real en este sistema? Para alguien que disfruta o prefiere modificar archivos del sistema con cierta asiduidad y no requiere reinicios, alguien que realiza tareas profundas como compilar drivers o crear kernels a medida. También alguien que tiene una versión total a contenedores o

**[0:15:56]** flatpacks. Tampoco es para alguien que trabaja con hardware extremadamente nuevo o experimental. A veces estos sistemas requieren un parche inmediato en el host que son más rápidos de aplicar en un distro mutable como por ejemplo Arch. Y tampoco es recomendable para alguien que tiene un almacenamiento limitado. Mantener varios despliegues

**[0:16:13]** del sistema y aplicaciones con sus propias librerías versionadas ocupan mayor espacio definitivamente que el modelo tradicional. La inmutabilidad es quizás el camino hacia un Linux más predecible y más robusto, pero exige un cambio de mentalidad. Pero, ¿es para ti? Eso depende de si valoras más la personalización extrema o, por el

**[0:16:32]** contrario, la paz mental de saber que mañana, cuando reinicies tu PC todo va a seguir estando exactamente donde lo dejaste. Muchas gracias por ver este vídeo y nos vemos en el próximo.

