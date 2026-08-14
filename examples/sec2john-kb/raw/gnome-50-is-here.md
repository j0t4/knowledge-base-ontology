---
type: raw-transcript
title: "GNOME 50 is here"
youtube_id: paUeccIAT-I
url: https://www.youtube.com/watch?v=paUeccIAT-I
slug: gnome-50-is-here
published: "2026-03-18"
duration: "13:27"
fetched_at: 2026-08-07
immutable: true
---

## Transcript

**[0:00:00]** ¿Os acordáis de Ginom 2, un escritorio clásico? Luego vino el gran salto de Ginom 3 y su cel y después Ginom 40 y la era de la ergonomía horizontal. Pues preparaos porque el viaje no ha terminado. El futuro de Ginom está ya aquí y no solo vamos a ver el color de

**[0:00:16]** las ventanas. Vamos a hacer un tour técnico y profundo. Vamos a hablar de la progresiva obsolescencia de X11 y de por qué tu PC será más seguro con este escritorio. Mi nombre es Juan y hoy os traigo un análisis de la nueva versión del popular escritorio Genome, Genome

**[0:00:31]** 50, que acaba de liberarse. Tanto si te gusta Ginome como si no, es interesante que veas los cambios porque son de calado. Vamos a demostrar algunas capacidades de este Ginon 50 en dos máquinas distintas. Pedora 44 en su versión beta que incorpora Ginom 50. y el propio Ginom OS, imagen del sistema

**[0:00:49]** operativo de referencia diseñado específicamente para probar y desarrollar Ginome. Vamos allá. En el mundo de Linux existen dos gestores de ventanas principales. X11 clásico, con casi 40 años de historia a sus espaldas. Actúa como un intermediario complejo. Las aplicaciones le piden permiso para dibujar. es pesado, puede ser algo

**[0:01:11]** inseguro y arrastra código de hace mucho tiempo. Y Wayland, que es la novedad. Aquí las aplicaciones hablan directamente con un compositor. Al eliminar así pasos innecesarios, Wayland es más rápido, más fluido y seguro, por ejemplo, no permite que una aplicación espíe lo que hace otra. Matter es el

**[0:01:29]** gestor de ventanas y compositor Wayland de Ginom. Técnicamente es una biblioteca que utiliza GTK y Clatter, un motor gráfico basado en escenas. Su trabajo es recibir las señales del teclado y el ratón. hablar con el kernel y decidir qué píxeles se pintan en la pantalla. En Ginom 50, la gran novedad es que Mat se

**[0:01:45]** ha limpiado, se ha eliminado todo el soporte para sesiones X11 que ya están de precated, que ya están obsoletas y lo han convertido en un compositor Wayland puro. Esto significa que Matter es un software mucho más fino, más rápido y fácil de mantener. Engineome OS Eco XDG Session Type nos devuelve Wayland, no

**[0:02:05]** X11. Y si intentamos buscar Sorgio X de el sistema de ventanas de X11, no lo encuentra, no existe ni rastro. Y si buscamos en el logand display se ha activado dado un punto donde Matter ha activado el protocolo de Wayland. Aquí vemos el segundo exacto en el que Matter encendió los motores para

**[0:02:29]** Wayland. Y en Fedora 44 vemos que lo mismo Wayland y un detalle cuando cerramos la sesión y en la pantalla de login de Fedora solamente existe la opción de Wayland. Históricamente los visualizadores de imágenes han sido un coladero de virus. Si un hacker escondía un código malicioso en una imagen, un buffer

**[0:02:51]** overflow, al abrirla el virus podía tomar control de tu sesión. Pero en Ginome 50 se utiliza un tipo de sandboxing para proteger al usuario. Casi todas las aplicaciones core están migrando a esta solución. Glying. ¿Qué es Glycing? Es una biblioteca de cargadores de imágenes que separa el proceso de decodificación del resto del

**[0:03:10]** sistema. Utiliza una tecnología de sandboxing llamada Babble Grap, que por cierto también se utiliza en el instalador de Flatpack. Y con esto aislamos los codex de la imagen. Un segundo, si has llegado hasta aquí es señal de que este análisis técnico te está aportando algo nuevo. Apoya este

**[0:03:26]** canal con un like y suscríbete. Es la mejor manera de ayudarme a seguir creando contenido técnico de este estilo. Y ahora seguimos. En Ginome OS. Si abrimos nuestro visor de imágenes por defecto, loop, por ejemplo, esta imagen. Y en paralelo con la imagen abierta hacemos un PS aux

**[0:03:47]** Grap Ging. Estamos viendo que hay procesos abiertos de este componente. Bigrap es la herramienta que crea esa burbuja de ese sandbox. Con esto le está diciendo, "No compartas nada, ni la red, ni otros archivos, ni la identidad del usuario." Vemos que hace un read only bind a user, user adep para que sean

**[0:04:05]** directorios que no puedan ser sobreescritos o escritos. Y por último, esta librería Ging Image RS. Este RS indica que está escrito en Rust, que es muy famoso por ser muy seguro con el uso de memoria. Es decir, que aunque solamente tenga una fotografía abierta, este proceso ha creado varios procesos

**[0:04:22]** en memoria o procesos aislados que permiten que este visor trabaje en una habitación aislada. Y si abrimos papers, nuestro visor de documentos y abrimos un PDF, decir que como novedad en Genomen 50 también está haciendo este tipo de sandboxing para evitar que un PDF peligroso que los hay y existen

**[0:04:41]** aprovechándose de vulnerabilidades del visor de PDF pueda comprometer nuestro sistema o realizar alguna acción no deseada. Hasta hace poco tener un monitor de 144 Hz o una pantalla 4K era un dolor de cabeza para instalar y configurar en Linux. Bien, pues Ginom 50 intenta terminar con eso. Trae dos tecnologías

**[0:05:02]** importantes. VRR variable refresh rate. Es una tecnología que permite sincronizar la tasa de refresco en hercios en tiempo real del monitor con los FPS frames por segundo que envía la tarjeta gráfica. En Ginon 50 el soporte para este protocolo que se llama así en Wayland es total. Y ojo, el VRR no es

**[0:05:21]** solo para jugar, hace que el simple hecho de mover una ventana se sienta más orgánico y más fluido. Y el escalado fracional se permite ajustar el tamaño de la interfaz en valores no enteros como un 125% o un 150%. Esto permite que las aplicaciones no se vean borrosas y

**[0:05:38]** que no se consuman demasiados recursos. Ginon 50 optimiza el renderizado para que las aplicaciones de Xwayland también se vean nítidas. Vamos a la configuración de Fedora 44 y vamos a la opción pantallas. Si estás en una máquina virtual, como es mi caso, la opción no va a aparecer porque la GPU virtual no

**[0:05:59]** está enlazada, no está enlazada la máquina virtual con mi GPU real, mi GPU física, pero debería aparecer una opción por aquí que dijera tasa de refresco variable y el selector de escalado, que lo tenemos aquí. Y como veis nos permite seleccionar una fracción 125, 150, 200. Aplicamos y vemos que se ha aplicado al

**[0:06:21]** conjunto de las aplicaciones abiertas. y podemos mantener los cambios. Eh, vemos que se redimensiona prácticamente de forma adecuada. Vamos a abrir otra aplicación. Y lo que tiene es un escalado bastante interesante porque, fijaros aquí qué grande. Lo hace de manera que no se pixelan las letras, nos hace un reescalado, digamos, sucio, sino

**[0:06:41]** que realmente está haciendo un escalado de forma global a letras, números, o literales y eh iconos. ¿Y qué es System de Homed? Es un servicio de system D que gestiona los directorios personales en home como volúmenes autónomos. En lugar de que tus datos de home sean un directorio en el disco, System de Home

**[0:07:03]** los empaqueta en un volumen cifrado, generalmente Lux 2, que no solo incluye tus archivos, sino también tu configuración o tus metadatos. Ginome 50 ha mejorado esos hooks internos para que cuando el usuario inicia sesión sea capaz de descifrar ese volumen y permitirle acceso. Esto lo hace de forma

**[0:07:21]** invisible y segura. V en Ginome O si hacemos un home ctlist para ver los usuarios que existen en este sentido. No hay ningún usuario, no hay ningún home area, como lo llama él. Este es el comando para habilitar system de home, aunque ya estaba habilitado. Y vamos a crear un usuario para probarlo.

**[0:07:40]** Create user demo. Y le decimos que sea de tipo lux el almacenamiento. Create, perdón por el fallo. Me pide una nueva contraseña que será la contraseña de descifrado de mi volumen. Ahora, si hacemos un home ctlist, pues vemos que está user demo, está en estado inactivo y tiene su home. Aquí

**[0:08:02]** podríamos hacer un home inspect user demo y vamos a ver toda la información para este usuario. Bueno, toda la información del usuario. Ahora si yo cambio a ese usuario user demo, ¿de acuerdo? PWD. Estamos en nuestro directorio home ls. Lo vemos, por ejemplo, ese contenido. Ahí vemos el

**[0:08:29]** fichero que acabo de crear con un password muy secreto. Y vamos a volvernos a nuestro usuario anterior. Si yo hago un LS, estoy en mi home. Si hago un ls de home, vamos a ver que existe user demo como otro usuario más, pero también se ha creado userdemo. Home, que

**[0:08:44]** es ese fichero cifrado en Lux que contiene mis datos cifrados como user demo. Si yo hago un ls de user demo, voy a hacerlo con sudo. Sudo ls, ¿vale? No nos lista nada cuando supuestamente tendría que estar el fichero secreto que hemos creado antes. Si yo hago un file de homeuser demo,

**[0:09:04]** home, no tenemos ni siquiera permisos de lectura. Y si me pongo como root, veríamos los ficheros de mi usuario que no está cifrado. Pero si quisiéramos ver como root los ficheros que tiene user demo en su home, no vemos nada. y nos está indicando que userdemo. Es un

**[0:09:20]** fichero de este estilo. Es una especie de partición, un volumen, habría que proveer la clave que solo sabe el usuario y demás, con lo cual esto ofrece una capa de protección extra al usuario raso o usuario básico de un sistema. Ventajas de esto cifrado en reposo. La información del usuario cuando no se

**[0:09:36]** está utilizando, cuando el usuario no está logado, está cifrada. El sistema utiliza el password del usuario como la llave decifrado. Sin esa contraseña, el kernel no es capaz de descifrar el volumen. Y luego también es invisible a root. Como el disco o el volumen no está montado, Root solo ve un directorio

**[0:09:52]** vacío o un archivo cifrado. Ni siquiera Root puede leer lo que hay dentro porque para acceder a ese volumen o fichero bloqueado se necesita la contraseña del usuario. Y en este último bloque vamos a incorporar algunas funciones muy demandadas y también incorporadas dentro de Ginon versión 50. Finalmente, Ginom

**[0:10:09]** ha integrado de forma estable funcionalidad tan solicitada. Venimos aquí en Fedora 44 al menú de configuración y seleccionamos apariencia y aquí vemos color de resaltado, color de resaltado o color de acento nativo, ¿de acuerdo? Depende de cómo lo traduzcamos. Y vemos que está elegido el rojo. Es decir, aquí podemos permitir

**[0:10:28]** cambiar el color de enfoque. Si vemos, estamos cambiando el color de ese foco en todo el sistema de forma nativa, ¿de acuerdo? O sea, el modo claro. Y ahora hemos seleccionado el modo oscuro. Y si veis el reborde, que me indica qué es lo que está seleccionado, pues cambia en

**[0:10:43]** función de mi selección de color. Vale, esto es simplemente un visor demo y vamos a hacer cambios de color para que se vea eh bueno, pues cómo vamos variando ese color de foco. ¿Veis aquí? Si por ejemplo estamos viendo la selección, los sliders también cambian de color. Cuando cambio el foco, bueno,

**[0:11:00]** se cambia todo acorde al color que yo le doy. Técnicamente, esto es una implementación de variables de color en el motor gráfico extendido, es decir, permite cambiar el color de ese enfoque o de ese foco de todo el sistema sin utilizar temas externos que puedan romper algunas aplicaciones. El soporte

**[0:11:18]** para HDR o alto rango dinámico es únito para creadores de contenido y gamers. Es una integración del protocolo de gestión del color de Wayland, es decir, permite que Ginom 50 muestre blancos más brillantes y negros más profundos, siempre y cuando tu monitor sea compatible. Ginom ahora puede enviar

**[0:11:37]** metadatos HDR directamente a la GPU. No es solo para películas o para juegos, sino para que el monitor o el escritorio, mejor dicho, tenga una profundidad de color de 10 bits. Es decir, para esto sí necesitamos un monitor potente de al menos 400 nits de brillo y, por supuesto, utilizar

**[0:11:55]** Wayland. X11 no podría llegar hasta este nivel de forma nativa. Cuando abrimos Showtime, que es nuestra aplicación para reproducir vídeos, este reproductor de vídeo está diseñado también para soportar HDR, de forma que cuando lo lancemos en un monitor compatible, Ginome 50 va a ajustar automáticamente el brillo para que la experiencia sea

**[0:12:15]** mucho más de cine. Como hablábamos antes, Showtime también incluye mejoras. Ginon 50 ahora jubila su antiguo tótem y la sustituye por este Showtime que es mucho más moderno. Como vemos, los controles se superponen sobre la pantalla y desaparecen si yo no deslizo el ratón por encima. Está escrito en

**[0:12:32]** GTK4 y tiene aceleración por hardware y una interfaz, como he dicho, minimalista. Además, tengo entendido que gasta muy poca batería. Y luego, un último detalle más. Aquí en el buscador tenemos una búsqueda indexala con mayor potencia. El buscador es más listo. Si buscamos, por ejemplo, trabajo, no solo te va a

**[0:12:50]** enseñar un archivo de texto que contenga ese string de nombre, sino quizás la última videollamada que tuviste o un contacto que tengas con tu jefe. Por ejemplo, Ginon 50 no es solo una adaptación estética, sino que parece un cambio de paradigma. ha prescindido totalmente de tecnologías de hace 30

**[0:13:07]** años como X11, cómo se preocupa más de la privacidad utilizando Glycing System de Home y por fin abraza en cierta medida el hardware nuevo mediante VRR y HDR. Pero, ¿tú qué opinas? ¿Eres pro Ginome o Ginom ni regalado? Te leo en comentarios y te veo en el siguiente

**[0:13:24]** vídeo.

