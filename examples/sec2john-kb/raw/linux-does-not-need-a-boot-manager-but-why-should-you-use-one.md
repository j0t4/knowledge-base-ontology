---
type: raw-transcript
title: "Linux does NOT need a boot manager (But why should you use one?)"
youtube_id: H9VZk1_fB00
url: https://www.youtube.com/watch?v=H9VZk1_fB00
slug: linux-does-not-need-a-boot-manager-but-why-should-you-use-one
published: "2026-01-22"
duration: "9:20"
fetched_at: 2026-08-07
immutable: true
---

## Transcript

**[0:00:00]** Inicias Linux y ves ese menú con opciones y una cuenta atrás de 5 segundos. Lo vemos siempre que encendemos, ¿no? Y la mayoría esperamos a que esa cuenta atrás pase para que se inicie el sistema, aunque un intro a tiempo también sirve. En el vídeo anterior vimos como el control pasaba

**[0:00:14]** del firmware al gestor de arranque en un abrir y cerrar de ojos. ¿Es ese menú una simple lista para elegir o es el centro de mando que puede salvar tu instalación cuando nada más funcione? ¿Son esos 5 segundos los más importantes para la supervivencia de tu sistema? Muy buenas

**[0:00:29]** a todos. En este vídeo vamos a entender muy bien qué es este pequeño software llamado gestor de arranque y vamos a ver qué alternativas tenemos porque sí hay vida más allá de lo que te viene preinstalado. Vamos a probar el Standard Group, la velocidad de System Dead Boot,

**[0:00:44]** la estética de Refined y la potencia del límine. ¿Es posible arrancar Linux sin un gestor de arranque? Por cierto, muchas gracias por la del vídeo anterior, la secuencia de arranque de Linux. Muchos de vosotros me habéis animado a seguir haciendo contenido y aquí estamos. Vamos a ello. El firmware

**[0:00:58]** es el actor inmediatamente anterior al gestor de arranque y puede ser de dos tipos, BIOS o WEFI. El camino clásico, la BIOS. Imagínate la BIOS como un sistema tradicional o un sistema de la vieja escuela. Cuando termina sus comprobaciones, no sabe lo que es un sistema de ficheros, no sabe lo que es

**[0:01:14]** una partición, no sabe nada. Lo único que sabe hacer es mirar el primer sector del disco duro y apuntar ahí lo que se conoce como el MBR Master Boot Record. La BIOS lee esos 512 primeros bytes, los carga en memoria y dice lo que sea que hay aquí que se ejecute. Ahí es donde

**[0:01:31]** vive la primera línea del gestor de arranque. Es un salto a ciegas. Y luego tenemos el camino más moderno, la UEFI. La UEFI es mucho más avanzada. Ella sí entiende de particiones y ficheros. No va a buscar al primer sector del disco para ver qué encuentra. Busca una

**[0:01:47]** pequeña zona del disco preparada para el arranque del sistema. es una partición llamada particón ei fi o ESP. Allí busca una carpeta o directorio con el nombre de tu sistema y ejecuta un fichero con extensión.efi. Funciona muy parecido a ejecutar una aplicación en tu móvil. El firmware sabe exactamente qué archivo

**[0:02:06]** debe lanzar. El gestor de arranque está entre el firmware, BIOS o UFI y el kernel de Linux. Pero, ¿por qué es necesario un gestor de arranque? ¿No podríamos saltarnos el gestor y cargar directamente el kernel de Linux? La respuesta es sí. Muchos creen que sin Group no hay Linux y esto no es verdad.

**[0:02:25]** El kernel de Linux moderno tiene una especie de superper que permite ejecutarse sin necesidad de un gestor de arranque. Se llama EFI Stab. Básicamente el kernel cuando se construye con esta opción adopta la forma y el comportamiento de una aplicación EFI. El kernel se puede compilar con esta

**[0:02:41]** opción, que casi todas las distros mayores ya lo tienen y así la placa base a través del firmware puede leer este kernel de Linux desde la partición ei fi como si fuera un gestor de arranque sin group, sin menús y sin esperas del firmware al kernel en un solo paso.

**[0:02:58]** Entonces, si podemos ir directos al kernel, ¿por qué nos complicamos la vida instalando otros gestores de arranque? Pues hay tres buenas razones para tener un gestor de arranque. La primera es la convivencia. Si quieres elegir entre más de un sistema operativo instalado o un dual boot entre Windows y Linux,

**[0:03:13]** necesitas un gestor de arranque. También si utilizas cifrado de disco como Lux, volúmenes lógicos, LVM o ride. Dos, emergencia. Si una actualización del kernel ha salido mal y tu sistema no arranca, puedes utilizar el gestor de arranque y con un solo clic volver a un kernel anterior funcional. Sin gestor no

**[0:03:32]** te queda más que utilizar un USB de rescate y la terminal para intentar recuperarlo. Y tres, intermediación. El gestor hace de parada intermedia antes de la carga del kernel. Puedes indicarle que cargue el kernel con determinados parámetros. Por ejemplo, no me cargues los drivers de la tarjeta gráfica porque

**[0:03:48]** están fallando. En resumen, el gestor de arranque no es un requisito técnico indispensable para que tu Linux arranque. Es un pequeño subsistema, la antesala a tu sistema operativo. Es como contener 5 segundos la respiración antes de pasar el control a tu kernel final. Entonces, por todo lo anterior, es muy

**[0:04:05]** probable que quieras tener un gestor de arranque instalado, pero ¿cuál de ellos es el que te viene mejor? Group dos. El veterano. Es el estándar, el que viene por defecto en Ubuntu, en Fedora, en Devian y se le considera la navaja suiza. Nació en 1995, Group Legacy y Group 2, la versión actual se

**[0:04:23]** estandarizó entre el 2002 y 2005. De todos es el más antiguo y también el más probado. ¿Dónde reside? en la BIOS, en el sector cero del disco duro. En UEFI es un binario. FI en la ruta que ves aquí. Configuración es quizás su punto más débil, no se edita directamente el

**[0:04:41]** fichero de configuración, sino que tocas etcult. Tras ello, ejecutas un comando especial llamado Update Group. Esto es una capa sobre capa. Ventajas. Lo sabe hacer todo. Arranca ISO, lee casi cualquier sistema de archivos y tiene soporte total para máquinas muy viejas. Group es tan potente que además incluye su propia

**[0:05:01]** cel de comandos. Si alguna vez el arranque falla y te quedas en la consola de group, puedes ejecutar ls, identificar tus discos y cargar el kernel a mano. Es casi un miniistema operativo de emergencia antes que tu sistema operativo. Desventajas, es el más pesado y el más lento y su código es

**[0:05:17]** bastante grande. System de boot, el velocista. Si buscas minimalismo y velocidad, este es tu candidato. Olvídate de menús complejos. Originalmente se llamaba Gumy Boot en 2012 y en 2015 se acabó integrando al gestor de procesos System D que ya debes de conocer. ¿Dónde reside? Es puramente UEFI. Vive como un binario muy simple en

**[0:05:37]** tu partición Efi. Configuración extremadamente simple. Cada entrada de arranque es un fichero de texto plano en boot loader entries. Un fichero, una opción sin scripts raros por el medio. Ventajas. Es muy rápido, no intenta ser un sistema operativo previo, lo que hace es lanzar el kernel y quitarse de en

**[0:05:55]** medio. Al formar parte de System D, con las utilidades de System D, podemos ver cuántos milisegundos ha tardado en cederle el control al kernel y suele ser muy poco tiempo. Desventajas, solo funciona en sistemas UEFI y no puede leer particiones complejas, por ejemplo, si tienes la configuración en algo que

**[0:06:11]** no sea tipo FAT 32 o similares. Refined, el artista. Si te gusta el diseño y tienes varios discos duros con varios sistemas operativos, Refine es mágico. Surge en 2012 como una actualización de Refit. ¿Dónde reside? Es exclusivo de UEFI. También se instala como un pequeño gestor gráfico en la partición EFI.

**[0:06:30]** Configuración. Se puede configurar mediante un fichero de configuración llamado refin.com, pero su mayor virtud es que no necesita configuración. Escanea tus discos cada vez que arranca y te pone un icono para cada sistema operativo que ha encontrado. Ventajas. es el más visual, soporta ratón, temas y es el mejor detectando sistemas

**[0:06:49]** operativos al vuelo. Además, puede cargar drivers de sistemas de ficheros de forma independiente. Por ejemplo, puede cargar un driver para leer una partición X4, aunque tu Wfi tenga ni idea de qué es eso. Es como darle poderes de lectura a tu placa base. Desventajas. Puede ser un poco más lento

**[0:07:04]** porque tiene que escanear el hardware cada vez que se inicia. Limine, la joven promesa. Limine es el nuevo favorito de la comunidad moderno, aunque no olvida de dónde venimos. Es muy reciente comparado con los anteriores. Ha tenido una fuerte tracción en el 2021-2022. ¿Dónde reside? ¿En el Master Boot

**[0:07:21]** Record? ¿En una BIOS o en particón FIUFI? Es decir, soporta ambos. Configuración va en un fichero llamado lime.cfg. Es un punto medio entre group y system de boot, potente pero legible. Ventajas. Soporta protocolos modernos y es famoso por su integración perfecta con snapshots. Si usas Btrfs es tu mejor

**[0:07:42]** aliado para volver atrás en el tiempo. Limine es el único de esta lista que ha creado su propio protocolo moderno de arranque. Así sustituye al viejo protocolo Linux que todos los demás utilizan. Desventajas. Todavía no es el estándar de las grandes distribuciones, por lo que tendrás que instalarlo tú

**[0:07:58]** mismo a mano. Pero no os preocupéis que algo de esto haremos. Entonces, a modo de resumen, Group es el más tradicional, es para el usuario que no quiere ningún lío. Es quizás el abuelo que todo lo sabe, pero también se cansa rápido. System de Boot es el minimalista, el

**[0:08:15]** gamer, el que va a toda velocidad. Si eres un fanático del rendimiento y te interesa que la carga del sistema operativo sea lo más rápida posible, este es tu gestor de arranque. Refine, el más bonito, el más visual y vistoso. Además, tiene una potencia enorme a la hora de reconocer sistemas operativos en

**[0:08:30]** los discos de tu máquina. Si hay algo ahí arrancable, lo va a detectar y le va a poner un bonito icono en la pantalla. L Mine es la vanguardia, es el explorador, el entusiasta, es básicamente la tecnología del futuro que ya puedes instalar a día de hoy. Finalmente, solo decir que el gestor de

**[0:08:47]** arranque es el primer paso para tomar el control total de tu sistema, pero ahora toca ensuciarse las manos. Estoy preparando una serie de tutoriales prácticos de instalación de estos cuatro gestores de arranque y además en un escenario de Dual Boot. Aprenderás a configurarlos, a personalizarlos y a utilizarlos como una herramienta de

**[0:09:04]** rescate en caso de desastre. Suscríbete para no perderte estas instalaciones paso a paso. Y si este vídeo te ha resultado útil para entender mejor el arranque de tu sistema Linux, un like ayuda mucho a que este canal crezca. Y así me despido. Nos vemos muy pronto.

