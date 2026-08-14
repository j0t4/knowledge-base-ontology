---
type: raw-transcript
title: "INIT in Linux: Everything about the first process in the system"
youtube_id: zg0W9X90pkg
url: https://www.youtube.com/watch?v=zg0W9X90pkg
slug: init-in-linux-everything-about-the-first-process-in-the-system
published: "2026-02-24"
duration: "17:00"
fetched_at: 2026-08-07
immutable: true
---

## Transcript

**[0:00:00]** Vamos con el siguiente paso. El kernel ha terminado, ha reconocido tu RAM, tus discos y tu CPU. Ha terminado de construir el espacio del kernel en un rincón de la memoria. El motor está encendido y al ralenti. Y tan solo le queda una cosa por hacer, iniciar la

**[0:00:14]** creación del espacio de usuario, el user space. Pero el kernel no lo crea él mismo, bastante tiene manejando todo el hardware del equipo. El kernel delega esta acción en otro actor esencial, alguien que será el jefe, el gobernante de este nuevo espacio, el padre de todos los procesos ejecutados en cascada. El

**[0:00:31]** kernel va al disco, busca ese bin init y lo ejecuta. En este preciso momento nace init y con él aparece el primer número en la lista de tareas del sistema, el PID1 o identificador de proceso número uno. Es el primer ciudadano del espacio de usuario. De hecho, es él quien va a

**[0:00:49]** construirlo haciendo nacer al resto de procesos y es un proceso único en su especie porque será el único que no ha sido creado por otro proceso. Te hago un pequeño avance. INIT es solo el nombre del puesto de trabajo o el rol si lo prefieres. Luego desvelamos esto con

**[0:01:04]** mayor detalle. INIT tiene dos funciones fundamentales. La principal es un orquestador. Siguiendo su manual de instrucciones va despertando el resto de procesos o trabajadores. levanta la red, activa el sistema de sonido, pone en hora el reloj, prepara la interfaz gráfica, todo lo que ves en tu sistema, interfaz gráfico, el sistema de

**[0:01:23]** ventanas, la música que se reproduce en tu aplicación de sonido, el emulador del terminal, todos ellos son descendientes de init y tendrán un PID o número de proceso mayor que uno. No solo al inicio, sino cuando el sistema se cierra, INIT se encarga de hacer este cierre de forma ordenada. Los procesos

**[0:01:39]** van terminando y solo cuando todo está en silencio le devuelve el control al kernel para que este apague la electricidad. Y tiene una función secundaria o pasiva. Él hace de orfanato. En el caos del uso diario, algunos procesos mueren en circunstancias inesperadas, dejando procesos huérfanos o procesos zombies

**[0:01:57]** que consumen recursos del sistema sin hacer nada. INIT tiene la obligación legal de adoptar estos procesos huérfanos y limpiar el desorden para que tu memoria no se convierta en un cementerio de software. Por cierto, te dejo un enlace aquí a este short de menos de 2 minutos en el que explico lo

**[0:02:12]** que es un proceso zombie. INIT, por lo tanto, constituye la autoridad máxima en el espacio de usuario. Por definición es inmortal. No importa qué usuario eres, si eres routilegios que tengas, no puedes matar al proceso INIT. Si por alguna razón Init falla con un error crítico, el kernel entrará en pánico y

**[0:02:30]** el sistema se congela. Ojo, no siempre que vemos esa congelación del escritorio es por culpa de Init o por un carnel Panic. A veces INIT o el PID1 sigue ejecutándose y trabajando de fondo. Probablemente sea también el entorno gráfico que ha decidido tomarse unas vacaciones o ha cometido algún error y

**[0:02:46]** podemos demostrar un kernel Panic muy rápidamente. Existe en nuestro Linux una especie de botón del pánico. Realmente es una combinación de teclas que nos va a pasar por encima de cualquier gestor gráfico o cualquier aplicación que se haya quedado congelada. Normalmente es la tecla de Alt más imprimir pantalla y

**[0:03:02]** una letra. Esta función es útil para pasar por encima de un sistema que no responde. Por ejemplo, esto se llama Magic Sis RQ y ahora vamos a activarla porque por motivos de seguridad no viene siempre activada. Vamos a ponerlo a uno mandando el número uno que me da poder

**[0:03:16]** total y esto se lo mandamos a sis RQ. Y con esto ya me está permitiendo mandarle cualquier tipo de comando al kernel. Y ahora vamos a lanzar el trigger o el gatillo, el que va a desencadenar ese kernel panic. Voy a mandar el comando C o la tecla C. Con esto le

**[0:03:35]** vamos a indicar al kernel que entre en una especie de crash o un pánico de forma inmediata y así comprobamos los efectos. Tip 6rq trigger y le he dado al intro y ahora mismo el sistema se ha quedado completamente congelado. No puedo hacer nada. Y este es el tipo de

**[0:03:52]** congelación al que hacía referencia antes. Vale, solo nos queda reiniciar. Como os comenté antes, Init solamente el nombre del puesto de trabajo. Quien ocupa este PID1 es quien de verdad define la filosofía, la velocidad y la personalidad de tu distribución de Linux. Detrás de él hay todo un sistema

**[0:04:12]** de gestión de procesos o sistema INIT. Los más importantes, los enumero y te sonarán, son los siguientes. Sis V init system D, el más moderno y también el más controvertido. Pero también existen otros, por ejemplo, Open RC, utilizado en Yentu y parecido a SISV Initas, R Unit o Runit, rapidísimo. empleado en

**[0:04:35]** void Linux, Nyxos Alpine Linux, Appstart te sonará de el intento de Ubuntu para modernizar el arranque hasta que apareció system D y Busboox Init diminuto diseñado para sistemas embebidos. Y en este vídeo vamos a tocar los dos sistemas de inicio más importantes, SIS V init y System D.

**[0:04:54]** Durante décadas el encargado de ocupar este trono de PID1 ha sido SIS V init. es el abuelo de los sistemas de gestión, el estándar que definió la personalidad de Linux desde los años 80 hasta la década actual. Si hoy entras en una distribución como Antix, por ejemplo, te

**[0:05:10]** encontrarás con este veterano cara a cara. Si tuviéramos que definir a SIS V init con una palabra, sería orden, pero un orden estricto y lineal. En este sistema Antix podemos ver cómo funciona SIS V init. Imagínate un sistema de fichas de dominó, ¿no? Cuando va cayendo una, sigue la siguiente. Se consulta un

**[0:05:29]** archivo llamado etc init tab cuando se inicia init, en este caso sis v init. A partir de ahí empieza a ejecutar tareas en riguroso orden. Por ejemplo, primero cargaría el sistema de ficheros, luego la red, luego el reloj, los servicios de usuario y demás. Si nos asomamos al

**[0:05:43]** directorio etcinit.Dd, vemos que todo se apoya en scripts de bas. Son archivos de texto con código bas que tú mismo puedes editar. Por ejemplo, si miramos SSH, pues vemos que efectivamente esto es código bas y aquí se realizan todas las tareas necesarias para arrancar este servicio. Para arrancar o parar un

**[0:06:02]** servicio, simplemente ejecutas un comando, no hay ni trampa ni cartón. Service SSH status. Comprobamos el estado. Me dice que SSHD está corriendo y podríamos hacer un stop y ahí estaría parado el servidor SSH. Esto es una respuesta del propio script, no es algo estandarizado, pero este orden tan

**[0:06:22]** estricto tiene un precio, la lentitud. Los procesos van por turnos. Por ejemplo, si el proceso que va ahora, el servicio de red se queda bloqueado o esperando una respuesta que nunca llega, toda la fila de procesos se detiene. El sistema no avanza. Da igual que tengas un sistema moderno con 16 núcleos. Sis V

**[0:06:39]** init solamente utiliza uno para ir empujando las fichas de una en una. Además, este sistema introdujo el concepto de run level, como vemos aquí, números del cer al seis, donde el cero es apagar, uno es un modo rescate, del dos al cinco es multiuser, solo que el tres es modo texto, modo consola, y el

**[0:06:57]** cinco es el modo gráfico, que es en el cual estamos ahora mismo. Pasar de uno a otro se puede hacer, pero implica arrancar unos scripts y parar otros. Si utilizamos el comando run level, pues nos va a indicar el run level en el que estamos. cinco, como comentábamos,

**[0:07:12]** interfaz gráfico. Si utilizamos - R, te indica el nivel de ejecución actual y la fecha y hora exacta desde la cual lleva ejecutado. Y podemos hacer una prueba de cómo pasar de un run level a otro. Si utilizo este comando para parar el gestor de ventanas, me lleva al modo

**[0:07:27]** consola. Aquí estaría logado y con el comando tell init yo le puedo indicar el ran level adecuado. Por ejemplo, puedo viajar hasta el número uno. Tengo que hacerlo con permisos de superuario. Veis que me está llevando a run level 1 y aquí estoy en una consola todavía más

**[0:07:44]** antigua. Y desde aquí podríamos volver como root a tel init 5, es decir, run level 5 al entorno gráfico. Y ahí estaría arrancando de nuevo. Y vemos el login de Antix y de nuevo estaríamos en nuestro entorno gráfico. Fue un sistema glorioso que nos ha traído hasta aquí. Sin embargo, en un

**[0:08:05]** mundo en el que exigimos que nuestro arranque dure unos pocos segundos y que se gestione hardware constantemente en cambio, la fila de dominó de SIS V init ha empezado a quedarse corta. El sistema necesitaba dejar de ser una única fila y empezar a convertirse en una fiesta multihilo. A finales de los años 2000,

**[0:08:23]** el hardware ya había evolucionado bastante. Los procesadores tenían ya varios núcleos y ya existían discos sólidos ultra rápidos. Sin embargo, el arranque con Sis Vit no aprovechaba todas estas ventajas, arrancando procesos en manera secuencial, es decir, de una en una en orden, sin aprovechar todo el potencial que tenía la máquina

**[0:08:40]** en la que se estaba ejecutando. Y entonces nació System D y realmente su llegada no solo cambió el init, sino que hizo una reconstrucción de prácticamente todo. System D es muchas cosas en una, pero por resumirlo es un gestor de procesos, un configurador de tareas y un orquestador. Y tiene cinco

**[0:08:56]** características muy importantes. La primera, que ya la hemos mencionado o insinuado, es que tiene un arranque de tareas en paralelo. Sistem D mantiene una relación de las dependencias entre procesos y lanza todos los que puede a la vez. Si tienes una CPU, por ejemplo, con ocho núcleos, los pone todos a

**[0:09:11]** funcionar desde el segundo cero. También expone otra organización diferente para el sistema. System D no utiliza scripts en bas que pueden resultar demasiado complejos. System D utiliza archivos de unidad o units, siendo archivos de configuración sencillos que terminan con una extensión punto service. Aquí simplemente se dice que necesita un

**[0:09:30]** programa para funcionar, no la programación intrínseca para que ese proceso arranque. Otra característica es que no utiliza run levels como si hace sis Wayit. Lo cambia por targets o objetivos. El ran level 5 ahora se llama graphical. Target. Esta nomenclatura es quizá más cercana al usuario humano. La

**[0:09:48]** cuarta característica es monitorización del sistema. System Day vigila los servicios que corren en el user space de tu sistema. Si un servicio seca de repente por cualquier razón, System D es capaz de detectarlo y volver a levantarlo. Y la quinta y última es un sistema de login unificado. Implementa

**[0:10:04]** el journal o diario del sistema en un punto centralizado. Esto evita tener que buscar en diferentes ficheros de log a lo largo del sistema, pero también tiene otros como la activación por sockets, uso de C groups, temporizadores o timers, toma de snapshots, pero no quiero terminar complicando el vídeo

**[0:10:20]** demasiado. Hoy en día, casi cualquier distribución de Linux que instales, Ubuntu, Fedora, Devian Arch vendrá con System. Es rápido, es potente y es increíblemente predecible para los administradores de sistemas. Pero como todo gran cambio en el mundo del software libre, su llegada no llegó sin polémica, pero eso lo veremos en la

**[0:10:37]** siguiente sección. Como demostración rápida, vamos a ver en este Devian Consisten de algunos comandos asociados al gestor de procesos. Consisten de Analy nos va a dar información sobre cuánto tiempo ha tardado el arranque y nos lo separa en dos elementos. el arranque del kernel o del espacio del

**[0:10:53]** kernel en 6,9 segundos y el arranque del user space con 5,5 y un total que es la suma de ambos. Y además nos indica cuál ha sido el target alcanzado, en este caso el entorno gráfico de Devian con solamente 5,5 segundos, igual que veíamos aquí. Existe también un system

**[0:11:09]** analyze blame en el que nos va a mostrar un listado de los procesos que más han tardado durante el arranque. Si vamos hacia arriba, vemos que, bueno, en este caso Vbox, esto se trata de una máquina virtual, por lo tanto, este proceso ha sido el que más tiempo ha durado en

**[0:11:24]** cargarse, 2 3 segundos. Y el que menos lo veremos al final, este de aquí. Si queremos ver aquellos procesos o trabajadores que están corriendo ahora mismo, utilizamos el comando System CTL. System CTL es el comando para trabajar con System D. Es el que nos ofrece al usuario el sistema de gestión. List

**[0:11:42]** units menos type service y se nos dibuja una tabla en el que se ve bastante claro todos los procesos que están activos en este sistema, su estado y bueno, una pequeña descripción del mismo. Por otro lado, utilizamos Journal CTL, la aplicación para trabajar con el journal o el sistema de log XE. X añade

**[0:12:02]** explicaciones más humanas a la salida del comando y E nos lleva al final del diario del journal. ¿De acuerdo? Y ahora, por ejemplo, vamos a ver muy rápidamente qué es esa unidad o ese archivo tan descriptivo y sencillo en comparación con aquellos de sis V init, que son scripts en bas system D y

**[0:12:22]** por ejemplo SSH. Vale, y aquí estamos viendo a partir de encabezado, pues una definición de unidad para el servicio SSH, acceso a SSH disponible. Si escribes mansistemd.special en el terminal, pues nos va directamente a la documentación. Esta directiva de aquí stop when unneed igual a yes. Lo que le está diciendo a

**[0:12:44]** system es que esto solamente o que este servicio esté solamente habilitado o disponible cuando haya alguien que lo necesite. Entonces le estamos dando el poder a Sisten D. Cuando este servicio sea necesario, pues lo mantendrá y cuando no, él decidirá cuándo cerrarlo. ¿Nos metemos más a fondo en las tripas

**[0:13:01]** de System D? He dejado un comentario por aquí abajo. Si recibe muchos likes, entonces traemos al canal un tutorial completo de System Day y de todas las funciones con ejemplos prácticos. Quizás te has dado cuenta de que la llegada de System Day ha sido muy polémica a la

**[0:13:15]** comunidad de Linux, pero el debate no radica en la eficiencia, la potencia o la rapidez, sino en el punto filosófico del sistema. Hay un dogma sagrado llamado filosofía Unix que dice, "Haz una sola cosa y hazla bien." Sis Ubenit cumplía esto a rajatabla. Su única misión era arrancar procesos. El resto,

**[0:13:33]** como la red, el reloj, los logs, eran herramientas independientes que podías poner o quitar a tu gusto, piezas pequeñas y modulares. System D rompió este dogma. Los que lo critican lo llaman monolítico. Argumentan que System D ha sufrido de una ambición desmedida, absorbiendo funciones que antes ejercían otros programas. Ahora también gestiona

**[0:13:51]** los nombres de equipo, la red, el tiempo, el login, los logs. Para los puristas esto constituye un peligro. Si System D termina teniendo un error crítico, no solo no arranca el PC, sino que se cae la red, el registro y media docena de servicios vitales a la vez. Es

**[0:14:05]** poner todos los huevos en la misma cesta. Otras críticas populares son estas. Los logs en SIS V init son texto plano. System D utiliza Journal D que almacena los ficheros de texto en formato binario. Sin la herramienta Journal CTL no puedes leerlos. Para muchos esto es romper la transparencia

**[0:14:21]** clásica de Linux. Otra es que System D tiene un código masivo, millones de líneas en C que corren con privilegios de root. Supone ser algo excesivamente complejo para lo que debería ser el proceso uno del sistema. Y otra es que los entornos gráficos como Genome empezaron a requerir componentes de

**[0:14:38]** System D para funcionar. Las distribuciones se vieron obligadas a adoptar System D si querían ofrecer los escritorios más populares. Entonces, muchos sintieron que System D se impuso por la fuerza de las dependencias, no por un consenso. Esta división de ideas ha generado forks en las distribuciones más importantes, forks o divisiones.

**[0:14:57]** Devian, por ejemplo, decidió adoptar system D y una parte de la comunidad se enfadó tanto que creó Deban, una versión de Devian sin rastro de System D. Sistemas como ANTIC se han mantenido en la resistencia, prefieren la transparencia y el control total de los scripts de Sisway Init. Entonces, desde

**[0:15:14]** el punto de vista de los detractores, System D no es una mejora, es una invasión. Critican que todo se haya constituido en una sola cosa, todo en un mismo paquete que no puedes dividir. Pero, ¿y tú qué opinas? ¿Sisten de sí o no? Te leo en comentarios. Después de que Init concluya, después de

**[0:15:33]** toda esa orquesta de procesos arrancados concluya, el INIT llega al borde de su frontera final. El sistema está listo, los servicios corriendo, pero falta la pieza clave para la que todo esto se ha creado. Tú, el usuario humano. Aquí es donde Inita, su último paso antes de quedar en un segundo plano. Si INIT está

**[0:15:51]** ocupado por sí sube init, el proceso es casi artesanal. INIT lee su manual y lanza un programa llamado GTI. Si tienes interfaz gráfica, Init lanza el Display Manager como un servicio más al final de esa fila de domino. Si INIT es ocupado por System D, aquí la cosa se vuele un

**[0:16:07]** poco más sofisticada. System D no solo lanza la pantalla de login, tiene todo un sistema que le acompaña llamado System D login D. En este caso es más pesado que el método antiguo, pero nos ofrece esa experiencia moderna de usuario a la que estamos más acostumbrados. Al final, lo mejor del

**[0:16:23]** Linux no es que exista un sistema gestor de procesos perfecto, sino que tienes la libertad de elegir al gobernante que tú quieras. Puedes usar la potencia industrial del System D en tu PC o la ligereza clásica de SIS Vit para un laptop o portátil un poco desfasado. Este es el último vídeo de la serie de

**[0:16:39]** vídeos dedicados al arranque de Linux, desde el botón de encendido hasta el login de usuario. Si con este vídeo y los anteriores has entendido mejor tu sistema y cómo funciona, dame un like y suscríbete. Es la mejor forma de apoyarme para seguir trayendo contenido técnico de este estilo al canal. Por

**[0:16:54]** supuesto, os leo en comentarios y nos vemos en el próximo. Happy Linux. Coao.

