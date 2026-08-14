---
type: raw-transcript
title: "The engine that moves the world (Linux Kernel Explained)"
youtube_id: bsBux7dFQbs
url: https://www.youtube.com/watch?v=bsBux7dFQbs
slug: the-engine-that-moves-the-world-linux-kernel-explained
published: "2026-02-05"
duration: "16:07"
fetched_at: 2026-08-07
immutable: true
---

## Transcript

**[0:00:00]** Dentro de este orbe reside el espíritu de Linux. La fuente abierta es la verdadera magia del futuro digital. Cuando alguien dice, "Estoy usando Linux", lo que realmente quiere decir es usando un sistema operativo basado en Linux. Es decir, Linux no es un sistema operativo completo en sí mismo, sino una

**[0:00:19]** parte indispensable de él llamada kernel. El Linux kernel o kernel de Linux. Para ser justos, el sistema operativo que usamos es la unión del kernel de Linux y las herramientas de usuario Genú como la entorno de escritorio, el gestor de paquetes. Ambos son complementarios y esenciales para que el sistema sea realmente funcional,

**[0:00:39]** pero con el tiempo se ha normalizado el referirse a todo el sistema operativo como Linux. Entonces, si todo el sistema operativo es un vehículo, un automóvil con su chasis, asientos, volantes, luces, carrocería, Linux es, sin duda, el motor que vive bajo el capó. Pero entonces, ¿qué es un Adistro? Si

**[0:00:58]** conduces un Ubuntu, un Arch, un Fedora, el auto es todo lo que envuelve al kernel, el motor, con otras herramientas necesarias como la cel, el gestor de paquetes, el interfaz gráfico y ahora te va la definición técnica del kernel. Esencialmente, el kernel es un gestor de recursos. Se encarga de gestionar de

**[0:01:16]** manera eficiente y segura los recursos de hardware y de proveer servicios esenciales a los programas del usuario. Es un sistema de software de bajo nivel que funciona como intermediario entre las aplicaciones y el hardware. ¿Qué sí hace el kernel? Hablar con el disco duro, gestionar la RAM, impedir que una

**[0:01:34]** aplicación acceda a la información de otra, qué no hace el kernel, dibujar ventanas, editar texto o navegar por internet. conoce tu tarjeta WiFi, sabe manejarla, pero no entiende nada de HTML. Antes de seguir profundizando, hay un punto de diseño que tienes que comprender, la división del espacio de

**[0:01:52]** usuario, el user space, y el espacio del kernel, kernel Space. Imagina que vas conduciendo tu automóvil una distribución de Linux, estás sentado en un asiento cómodo, utilizas un volante, unos pedales, tienes una pantalla táctil, todo eso. La cabina es el user space. Ahora imagina que no tuvieras eso

**[0:02:09]** entre tú y el motor, que para frenar, por ejemplo, tuvieras que meter tu mano entre un montón de engranajes calientes y tirar de las pastillas de freno a mano o que para acelerar tuvieras que inyectar tu gasolina con una jeringuilla en los cilindros. Sería caótico, peligroso, inútil, un error y adiós al

**[0:02:26]** motor. Por eso el automóvil se divide en dos mundos. La cabina o la zona habitable es donde viven tus aplicaciones, el navegador, tus juegos, el Spotify. Es una zona diseñada para seguridad y comodidad. te ofrece aislamiento. Pase lo que pase, el vehículo va a seguir circulando. Si una

**[0:02:44]** aplicación en el espacio de usuario falla, se cierra, pero no va a parar el motor del vehículo. Existe una restricción o una barrera notable y es que desde un asiento no vas a poder tocar el motor a mano. Esto es lo que los expertos llaman ring 3 o anillo 3,

**[0:02:59]** que hablaremos del después, el modo de la CPU donde tiene instrucciones limitadas. No tienes permiso para hablarle directamente al hierro, el hardware. Y bajo el capó. Aquí es donde vive el kernel. Es la zona de alta temperatura y máxima potencia. El kernel tiene acceso directo a los pistones, las

**[0:03:15]** válvulas y la transmisión. Tiene control total. En el ring cero, anillo cero, el kernel space. Aquí no hay reglas. El kernel puede tocar cualquier parte de la memoria o del hardware y es el único que sabe hablar con los dispositivos. Eso sí conlleva un riesgo. Si algo sale mal

**[0:03:30]** aquí bajo el capó, un error en el código del kernel, el motor se gripa. Es cuando experimentas un kernel panic y no hay una capa superior que te salve porque el kernel es la autoridad máxima. Vale, pero hemos hablado del anillo 0 y tres. ¿Qué pasa con los anillos uno y dos? Que

**[0:03:44]** no sabían contar. Existen los anillos uno y dos, pero la mayoría de sistemas operativos los obvian. Utilizan solamente el cer y el tres para simplificar la portabilidad entre arquitecturas. Vale, ya tenemos los dos mundos, pero ¿cómo se comunican entre ellos? Se hace a través de interfaces de control. En un automóvil se llaman el

**[0:04:02]** volante y los pedales. En informática se llaman system calls, llamadas al sistema. Si el kernel es el motor y tú estás en la cabina, las sis calls son los botones y los pedales que puedes tocar. No son 1000, son cientos y cada uno tiene una función sagrada. Por

**[0:04:17]** ejemplo, open es como introducir la llave en el contacto o abrir el maletero. Reid es como mirar el cuadro de mandos y ver cuánta gasolina te queda. Le estás pidiendo información al motor para verla en el user space, que es como pisar el acelerador y mandarle al motor una señal de que cambie el

**[0:04:33]** estado. Estas SIS call son la única puerta legal al kernel. Si intentas entrar por otro lado, el sistema te detecta y te expulsa. La CPU es como un sensor de seguridad. En cuanto detecta que un proceso quiere ejecutar una instrucción del anillo cero, bloquea el acceso inmediatamente. Es como si el

**[0:04:49]** vehículo detectara un sabotaje. El kernel recibe una alerta de violación de acceso, detiene esa aplicación específica y la expulsa del sistema para proteger la integridad del motor. La definición técnica de Ciscal es que es una instrucción especial que lanza una interrupción cambiando el privilegio de la CPU de ring 3 a ring 0, permitiendo

**[0:05:09]** que el kernel ejecute código protegido en nombre del proceso del usuario. Entonces, en el espacio de usuario te sientas, te relajas y disfrutas del viaje. En el espacio del kernel, el motor trabaja duro. Y las Cas call o llamadas al sistema son esos pedales que te permiten controlar la potencia sin

**[0:05:25]** quemarte las manos. Y ahora sí, vamos a abrir el capó y vamos a desmontar el motor. Vamos a ver los distintos subsistemas que abarcan el kernel. Gestión de procesos. Para el kernel, un proceso no es solamente el código de un programa, es también su estado actual, en qué línea del código está y qué

**[0:05:43]** archivos tiene abiertos. En nuestra máquina parece que hay muchos procesos abiertos continuamente y todos trabajando a la vez, ¿verdad? En realidad, la CPU solo puede hacer una cosa cada vez por cada núcleo que tenga, pero lo que ocurre es que el kernel es un prestidigitador muy rápido. Cambia de

**[0:05:58]** una tarea a otra en milésimas de segundo. Y aquí entra la pieza estrella, el scheduler o el planificador. Su trabajo es decidir quién usa el motor en cada milisegundo. Imagínate un semáforo que cambia a verde cada milésima de segundo. El planificador da paso a un editor de texto, a un navegador, al

**[0:06:15]** Spotify y luego vuelve a empezar. Es tan rápido que tú como usuario percibes una fluidez perfecta. Linux, a diferencia de otros sistemas, no utiliza turnos fijos. Utiliza un árbol rojo negro, Red Black Tree, para priorizar los procesos que menos tiempo de CPU han consumido, garantizando que el sistema siempre

**[0:06:33]** responda de forma equilibrada. Eso sí, cada vez que el planificador decide que el proceso A debe parar para que entre el proceso B, se produce un context switch o un cambio de contexto. Si tienes demasiados procesos abiertos, el kernel se pasa más tiempo haciendo ese cambio de contexto que conduciendo. Es

**[0:06:49]** lo que sientes cuando el ordenador se ralentiza o se laguea. Entonces, el scheduler o el planificador es el que decide quién vive y quién muere en la CPU. Su éxito no es realmente que tu ordenador sea rápido, sino que tú como usuario no te des cuenta de que las

**[0:07:03]** aplicaciones están en cola. Gestión de memoria. La memoria RAM es como un tablero de ajedrez gigante. Cada casilla contiene un dato y el problema es que es limitada. Si todas las aplicaciones intentaran escribir en ese tablero a la vez, se pisarían unas a otras, borrarían datos ajenos y el sistema colapsaría. Y

**[0:07:21]** aquí el kernel hace un papel contable, pero también de ilusionista. El kernel le miente a cada aplicación. Cuando abres Spotify, por ejemplo, le hace creer que tiene toda la memoria disponible para ella sola y que es un bloque de espacio continuo y perfecto. A esto lo llamamos espacio de

**[0:07:37]** direccionamiento virtual. ¿Y por qué lo hace? Pues por seguridad. Al estar en su propia burbuja virtual, Spotify no puede ver ni modificar la memoria de, por ejemplo, tu navegador. Si una app intenta acceder a una dirección de memoria que no le pertenece, el kernel lo detecta y la cierra. Es el famoso

**[0:07:53]** segmentation fault. Para que esta mentira funcione, el kernel divide la memoria en trozos muy pequeños llamados páginas de normalmente 4 KB. Además, la CPU tiene un componente físico que trabaja codo con codo con el kernel llamado MMU, Memory Management Unit, que ayuda a hacer la traducción entre direcciones virtuales y direcciones

**[0:08:14]** físicas. La app pide direcciones virtuales, una dirección virtual A, y el MMU consultando las tablas del kernel le devuelve la dirección física real B. El kernel es extremadamente eficiente en este sentido. No necesita que los datos de una app estén en la RAM real contiguos. Pueden estar con un trozo al

**[0:08:32]** principio y un trozo al final. Él ya se encarga de mentir a la aplicación para que parezcan que están contiguos. ¿Y qué pasa si nos quedamos sin memoria RAM? Pues tenemos dos mecanismos. El primero es swap. El kernel mueve las páginas de memoria de las aplicaciones que no se

**[0:08:46]** están utilizando, por ejemplo, la pestaña del navegador que lleva 3 horas abierta a un disco secundario, un disco duro para ahorrar espacio. Es una operación lenta, pero evita que el sistema se detenga. Y el segundo es el OM Killer, el out of memory killer. Este agente actúa cuando la situación de

**[0:09:03]** memoria es crítica. Si realmente ya no queda espacio, el kernel tiene que tomar una decisión ejecutiva. Va a buscar el proceso que más memoria consume y lo va a sacrificar y así salva la integridad del resto del sistema. La gestión de memoria es ese arte de hacer creer a

**[0:09:18]** muchas aplicaciones que son dueñas de un espacio que en realidad está compartido y bajo vigilancia absoluta. Sistemas de archivos. No importa si estás hablando con un documento de texto, con tu ratón, con tu teclado o con tu tarjeta de red. Para el kernel todos son archivos. Esto permite que las aplicaciones en el

**[0:09:36]** espacio de usuario utilicen las mismas herramientas para hablar con casi cualquier cosa. Y aquí entra en juego otro agente, el VFS, Virtual File System. Imagínate que tienes un disco duro en X4, un penrive en NTFS y un disco externo en FAT 32. Normalmente el software tendría que saber hablar tres

**[0:09:54]** idiomas distintos, pero el VFS actúa como una capa de abstracción. La aplicación le dice al VFS, "Copia este archivo" y el VFS se encarga de traducir al dialecto concreto del sistema de archivos destino. A todos los efectos, el Virtual File System proporciona una interfaz. Cualquier sistema de archivos

**[0:10:12]** nuevo solamente tiene que implementar esa interfaz con el Virtual File System para poder funcionar correctamente con el sistema operativo. Como Linux todo es un archivo, el Kernel utiliza carpetas especiales para hablar contigo como usuario. Si vas a la carpeta en el directorio raíz proc, verás procesos que tienen su representación a modo de

**[0:10:29]** archivo. Si vas a dev, verás que hay archivos que son literalmente tus piezas de hardware, por ejemplo, de SDA para tu disco duro. Estos archivos no ocupan espacio en el disco duro, de hecho tienen 0 KB, pero son representaciones en el espacio de usuario o interfaces directas con el kernel. Leer o

**[0:10:47]** interactuar con cualquiera de estos archivos es realmente enviar una operación al kernel. El sistema de ficheros virtual es esa gran abstracción que unifica el caos. Hacen que un disco duro y un periférico se vean exactamente igual ante los ojos de una aplicación en el espacio de usuario. Gestión de

**[0:11:04]** dispositivos. Si volvemos a la analogía del vehículo, existen miles de marcas de modelos, de pedales, tipos de neumático y salpicaderos. El kernel por defecto no sabe cómo poder hablar con cada tarjeta gráfica, cada sensor wifi o cada impresora que existe en el mercado. Y para eso existen los drivers o

**[0:11:23]** controladores. Un driver es simplemente un traductor. Es un pequeño programa que sabe hablar el idioma específico de una pieza de hardware y lo traduce a las órdenes estándar que el kernel entiende. Y aquí es donde Linux destaca frente a otros diseños. Es monolítico y esto significa que los drivers corren dentro

**[0:11:42]** del ring cero o kernel Space. ¿Por qué? Por pura velocidad. Al estar dentro del motor, la velocidad de comunicación es instantánea y también es modular. El kernel no pienses que es una pieza gigante inamovible. Linux usa módulos. No tienes absolutamente todas las herramientas desplegadas a la vez porque

**[0:12:01]** eso haría un kernel muy pesado y poco manejable. Cuando conectas un mando de juegos a tu PC, el kernel lo detecta y carga el módulo adecuado para el mismo. Cuando lo desconectas, lo descarga para liberar memoria. Y un detalle, aunque la mayoría de drivers son de código abierto

**[0:12:15]** y están dentro del main line del kernel, existen los blobs binarios como los de Nvidia, que son módulos cerrados que se cargan aparte. Y para terminar, el kernel divide los dispositivos en dos grandes familias, los dispositivos de bloques y los dispositivos de caracteres. Los dispositivos de bloques manejan grandes trozos de información en

**[0:12:33]** bloques y pueden saltar de un punto a otro, por ejemplo, tu disco duro, tu disco SSD. Aquí el kernel aplica diversos algoritmos para leer de forma más eficiente y los dispositivos de caracteres que envían un flujo continuo de información como si fuera el chorro del grifo abierto. Ejemplos son el

**[0:12:48]** teclado, el ratón, un puerto serie. Los datos se envían y no podemos volver hacia atrás para recuperarlos. En cuanto se envían deben procesarse. Gestión de red. Bueno, imagina que quieres mandar una foto por WhatsApp. La aplicación no sabe cómo se navega por un cable de red o por un cable de fibra. La única misión

**[0:13:03]** que tiene es entregarle los datos al kernel. El network stack o la capa de administración de red del kernel. Su trabajo es esa fotografía, despedazarla en miles de paquetes pequeños, ponerlos en un sobre con una dirección y mandarlo directamente al hardware de red. Se trabaja desde una capa de sockets en el que el programador

**[0:13:21]** no tiene que entender absolutamente nada de la conexión subyacente. Se pasa a una capa de protocolo, normalmente TCP o UDP. Después una capa de IP en la que se añade la dirección y puerto destino y finalmente la capa del driver que es llegar a la tarjeta de red en nuestro

**[0:13:34]** caso, donde es transformada a electricidad o pulsos de luz. ¿Y por qué Linux destaca en la velocidad de envío de paquetes en la red? En lugar de mover datos y copiarlos entre capas, lo que hace es mover punteros, que son direccionamientos a memoria. Esto permite que Linux gestione millones de

**[0:13:49]** paquetes por segundo con un consumo mínimo de CPU y una mención especial a Netfilter, que es ese agente especial de vigilancia dentro de la administración de red del kernel. Cada paquete que entra o sale es examinado por este elemento. Si el paquete parece malicioso o no cumple las reglas, el kernel

**[0:14:05]** directamente lo descarta antes de que llegue a la aplicación destino. En cuanto a funcionalidad, estos son los pilares del kernel de Linux, dejando al margen otros importantes también como la parte de seguridad o la intercomunicación entre procesos. Y veamos en esta última sección el kernel en nuestra vida real. El kernel es un

**[0:14:24]** organismo vivo y se está actualizando constantemente. ¿Por qué? Por seguridad. Cada día salen nuevas vulnerabilidades asociadas al kernel que intentan saltarse las reglas y la aparición de nuevo hardware en el mercado, GPUs, CPUs, memoria RAM. Si no actualizas el kernel, tu motor no sabe utilizar las nuevas piezas de hardware. Compilar el

**[0:14:43]** kernel es realmente necesario. ¿Por qué lo harías? Para crear quizás un traje a medida. Puedes quitar de él todo lo que realmente no necesitas o no usas. por ejemplo, drivers de hardware que no tienes. Así consigues que el kernel sea más ligero y más rápido. Esto es vital

**[0:14:59]** en determinados sistemas embebidos, pues, por ejemplo, en satélites donde cada megabyte cuenta. ¿Y cuándo hacerlo? Hm, generalmente casi nunca, salvo que seas un entusiasta, que trabajes como desarrollador para el kernel, que puedes, o que estés haciendo pruebas experimentales con él. ¿Y dónde está el código? Lo más interesante es que es

**[0:15:16]** código abierto. Está ahí y lo puedes leer. Reside en kernel.org, Org, pero también los repositorios de GitHub. Son más de 30 millones de líneas en código C. Es posiblemente la obra de ingeniería colaborativa más grande de toda la historia. En definitiva, el kernel es el motor que nunca ves pero que siempre

**[0:15:34]** sientes. Es el que permite que tú mientras giras el volante en el espacio de usuario, bajo el capó ocurra una coreografía casi perfecta de conexiones, engranajes y mecánica controlada. El kernel no es solo software, es el pacto de confianza entre tus aplicaciones y el hardware. Si este viaje al anillo cero

**[0:15:51]** te ha servido para ver tu PC con otros ojos, dale un like al vídeo y suscríbete para no perderte las próximas inversiones técnicas. Te leo en comentarios qué parte del kernel te ha volado más la cabeza. Gracias por llegar hasta el final. Nos vemos en la próxima. Coao.

