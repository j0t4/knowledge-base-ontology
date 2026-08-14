---
type: raw-transcript
title: "This happens when you start Linux (from the power button to the login)"
youtube_id: Xcmv2svAPyw
url: https://www.youtube.com/watch?v=Xcmv2svAPyw
slug: this-happens-when-you-start-linux-from-the-power-button-to-the-login
published: "2026-01-13"
duration: "11:07"
fetched_at: 2026-08-07
immutable: true
---

## Transcript

**[0:00:00]** Muy buenas. El inicio de un sistema Linux es uno de los momentos en los que ocurren mayores cosas a nivel interno. Y bueno, muchas personas no le importa, les da igual mientras finalmente acaba apareciendo la pantalla de login. Y eso está perfecto, pero en este vídeo te prometo algo muy concreto. Vas a salir

**[0:00:17]** sabiendo exactamente lo que ocurre en la secuencia de arranque de tu Linux y vas a poder entenderla y explicarla como un verdadero profe de informática. En el canal tengo un vídeo corto en clave de humor, en el que el usuario visita el directorio Barrabot y los habitantes de

**[0:00:32]** ese directorio le explican cómo inicia la secuencia de arranque Linux. Si quieres una visión rápida y divertida, vete a verlo y cuando vuelvas, aquí tienes la explicación seria. El arranque de un sistema está gobernado por diferentes actores en diferentes etapas. Cada uno completa su tarea, le cede el

**[0:00:50]** control al siguiente y desaparece y nunca vuelve a tener el control. Así, paso a paso, se completa todo el arranque. Y dirás, "¿Quién tiene el control al principio?" Pues lo tienes tú aquí en el dedo, justo en la punta. Cuando pulsas el botón de encendido, le cedes el control al primer actor de la

**[0:01:09]** secuencia de arranque, pero tú no desapareces, menos mal. El sistema te necesita de nuevo al final, cuando llega el momento de introducir ese login. Tras pulsar el botón, le cedes el control al primer actor. Pero, ¿quién es ese primer actor? Ese primer actor es el firmware. En una máquina recién encendida no

**[0:01:26]** existe un sistema operativo, no existe Linux, no existe Windows, no existe nada. Lo único que existe es el hardware, la chatarra y también el firmware. El firmware es el único software que puede ejecutarse en una máquina que ha sido recientemente encendida. ¿Dónde está almacenado el firmware? En un chip de memoria no

**[0:01:44]** volátil integrada en el hardware, que normalmente si es un PC será en la placa madre. Este firmware es de dos tipos. la BIOS, que te sonará, o UFI. Si tu máquina es antigua, tu firmware probablemente sea BIOS. Si es más moderna, utilizará UEFI. La franja de diferencia entre ambos es 20082, donde

**[0:02:03]** se empezó a introducir el nuevo sistema WiFi. Ambos son distintos por dentro, pero los dos cumplen el mismo objetivo. Primero, ejecuta una serie de comprobaciones básicas sobre el hardware. Aquí es donde se incluye el post, power on self test. Segundo, detecta dispositivos nuevos. Y tercero, una vez termina, busca algo arrancable

**[0:02:22]** al que cederle de nuevo el control. Una vez termina sin problemas, cede el control al siguiente actor en la lista, que es el gestor de arranque. Fíjate que en este punto ni siquiera hemos empezado con Linux todavía. El firmware solo está preparando el terreno. El firmware entrega el control al gestor de

**[0:02:39]** arranque. El gestor de arranque es un pequeño programa, un pequeño software, cuya responsabilidad es decidir qué sistema operativo se va a ejecutar a continuación y cómo. En sistemas Linux, el gestor de arranque más popular es Group, pero no es el único, existen otros. En este punto seguimos sin estar

**[0:02:56]** dentro de Linux porque el gestor de arranque no es parte del sistema operativo. El gestor de arranque hace cuatro cosas muy concretas. Uno, presenta un menú al usuario siempre y cuando haya más de un sistema. Dos, localiza el kernel que debe cargarse. Tres, carga en memoria ese kernel. Y

**[0:03:14]** cuatro, carga también una pieza importante de la que hablaremos después llamada Init RAM FS. Y cuando termina le cede el control a este actor nuevo, el kernel. Además, un apunte muy rápido, el gestor de arranque puede pasarle ciertos parámetros al kernel. Podemos verlo en esta prueba. Son una serie de

**[0:03:33]** instrucciones que le dicen cómo debe arrancar y hasta cierto punto se puede modificar desde este gestor de arranque, pero no vamos a entrar en detalles con esto. Una cosa muy importante, ¿qué es lo que no hace el gestor de arranque? El gestor de arranque no monta sistemas de

**[0:03:48]** ficheros, no inicia servicios ni tampoco inicias sesiones de usuario. Eso viene más adelante y como los anteriores, en cuanto termina su trabajo desaparece. A partir de ahora, el control pasa totalmente a nuestro querido kernel de Linux. Ahora bien, el kernel sí es Linux, ¿verdad? Pero todavía no es un

**[0:04:08]** Linux, digamos, usable. Ahora sí, Linux empieza a ejecutarse. El kernel es el núcleo del sistema operativo Linux. Es el componente que a partir de ahora tiene el control total sobre la máquina. El kernel se encarga de gestionar los recursos de la máquina, la CPU, la RAM y se habla directamente con todo el

**[0:04:26]** hardware. Pero aquí hay algo importante y probablemente ya lo sepas. El kernel en sí no es el sistema operativo completo. Cuando el kernel empieza a ejecutarse hace varias cosas que se consideran esenciales. La primera, inicializa la CPU, configura la gestión de memoria, carga los primeros drivers y prepara el entorno mínimo para continuar

**[0:04:46]** el arranque. Pero hay cosas que no hace y quiero remarcar, no monta el sistema de archivo raíz, tampoco arranca servicios, no inicia tampoco las sesiones de usuario. Para todo esto necesita todavía ayuda y viene más adelante. Y aquí un detalle que considero muy importante. El kernel en este punto no sabe dónde está su sistema

**[0:05:05]** raíz, no sabe dónde están los binarios barra bin y lo peor de todo, no sabe cómo llegar hasta ellos. Y aquí es donde entra en juego el siguiente actor. Un entorno temporal especialmente diseñado para ayudarle a arrancar. Init RAMs. Entonces, el kernel tiene el control, pero no sabe dónde está su propio

**[0:05:23]** sistema. necesita ayuda para encontrarlo. Para resolver este problema le cede el control a un actor nuevo. Init RAM FS significa Initial RAM file System. Es un sistema de archivos mínimo que se carga en memoria junto al kernel. Uno, no está en disco, no es permanente y no es tu sistema Linux final. Es algo

**[0:05:45]** pasajero de usar y tirar para que el kernel se vaya apañando. Entonces, en esta etapa, Init RAM FS provee lo siguiente. Carga drivers a mayores que el kernel necesita en ese momento. También detecta discos y otras controladoras. Localiza el sistema de archivos raíz, monta el archivo raíz slash y cuando ya está todo listo le

**[0:06:06]** cede el control al sistema real. Y quédate con esto. Init RAM FS cuando termina deja de existir, desaparece. Este es uno de los puntos más complicados de entender sobre el arranque de Linux, porque este Init RAM FS, este entorno temporal, no es el entorno final al que nosotros vamos a

**[0:06:25]** acceder una vez termine de arrancarse todo. Linux ya se está ejecutando, sí, pero no es ese entorno final. Algo importante es que si algo falla en esta etapa, lo que sueles ver es un kernel panic. Imagínate el agobio del propio kernel al no poder encontrar su propio sistema, pues es normal que entre en

**[0:06:40]** pánico, ¿verdad? Los errores típicos de esta etapa suelen ser que el disco no aparece, los drivers o el driver no está disponible o que el sistema de archivos raíz no se puede montar. Y cuando esto ocurre, claro, el control no llega nunca al siguiente actor. Ahora, un detalle,

**[0:06:55]** ¿dónde se encuentra Init RAM fs en nuestro sistema? Pues está en la carpeta/boot en forma de archivo. ¿Qué contiene Initram FS? Pues lo vemos con este comando de aquí rápidamente. Lo voy a ordenar por directorios no duplicados para tener una ligera idea de lo que es la estructura,

**[0:07:13]** ¿vale? Todo esto vive dentro de Enit RAM FS. Hay drivers y otros ficheros que tienen pinta de ser controladoras. Y como antes, una vez está todo montado y todo correcto, Init RAM FS empieza a ser prescindible y llega un punto en el que desaparece. Y el control es cedido al

**[0:07:31]** siguiente gran actor que ya empezará a sonarte un poco más. El sistema INIT o generalmente Sistem. El primer proceso del sistema P = 1, es un identificador muy especial. Todos los procesos que ejecutemos después van a ser mayores que uno. Históricamente se le ha llamado INIT. Hoy en la mayoría de sistemas, no

**[0:07:52]** en todos, pero la mayoría, se llama system D. A partir de este momento, el sistema ya está vivo, pero todavía no está listo para usarse. La responsabilidad de System D es organizar el arranque del sistema. Para ello, inicia servicios, gestiona dependencias, arranca varias cosas y lo hace en

**[0:08:10]** paralelo y lleva el sistema hasta un estado usable. Ya estamos en esa última recta final. Ahora bien, System D no controla el hardware directamente, eso lo hace el kernel, que ya está funcionando. System D no arranca todo a la vez sin orden. Trabaja, de hecho, con una serie de objetivos llamados targets.

**[0:08:30]** Un target representa un modo del sistema, modo texto, modo gráfico, modo multiusuario. Entonces, System D arranca servicios en un orden determinado hasta llegar al target designado. Si algo falla en esta etapa, el sistema realmente ya arrancó, pero no vamos a ser capaces de llegar todavía al login. Y aquí nos ayudan herramientas como los

**[0:08:51]** logs del sistema para intentar depurar qué demonios ha podido pasar. Algunos ejemplos cuando hacemos un PS-P desde la consola y con el PID 1 vamos a encontrar la información de system D. En este caso, en esta máquina, system CTL list units menos menos, type target nos va a

**[0:09:09]** dar un listado de las unidades que se ejecutan para alcanzar ese target, como hemos mencionado previamente. Y cuando System D alcanza ese objetivo, llega al final, todo se ha ejecutado correctamente, el sistema ya está listo para recibir a un usuario. Entonces, fijaros, el control que ha pasado por

**[0:09:26]** todas estas manos hasta el final de entre varios actores, al final vuelve a manos humanas. a ti que fuiste el que pulsaste el botón de encendido y en este momento f aparece el login en pantalla. Eso sí, el login no es solo una cosa, son varios componentes funcionando de

**[0:09:41]** forma conjunta dependiendo del sistema, el login puede aparecer en una consola de texto o en un pop-up tipo interfaz gráfica. El modo texto, si habéis ejecutado alguna vez un Linux en el que no hay interfaz gráfico todavía configurado o instalado, presenta varias TTI que pueden ser accesibles para hacer

**[0:09:57]** el login, digamos, en modo texto y cada una de ellas permite iniciar una sesión independiente. Esto es accesible a través de Alt F1 F2. En tu sistema gráfico normal de Linux puedes ver varias TTIs. Te invito a que lo intentes. Y en modo gráfico, el gestor de pantalla cumple exactamente la misma

**[0:10:13]** función, que es dar acceso a un usuario e iniciar su sesión. Cuando ingresas tus credenciales, el sistema valida tu identidad, crea una sesión de usuario y te entrega un entorno desde el que puedes trabajar. Y a partir de aquí el sistema ya no está arrancando, está funcionando. Si volvemos al inicio del vídeo,

**[0:10:32]** entendemos que nuestro dedo dio poder a todos estos actores. El control pasó del botón al firmware, después al gestor de arranque, después al kernel, del kernel a Init RAM FS y de Init RAM FS a system D. Y finalmente, el sistema te devuelve el control a ti. Oh, mi amo. Si has

**[0:10:50]** entendido esta cadena, estás a un nivel de Linux distinto al de la mayoría. Si el vídeo te ha servido, déjame un like y suscríbete si quieres. Y ahora estaré agradecido de leerte en comentarios diciéndome, por ejemplo, en qué parte del arranque te has perdido alguna vez. De ahí puede que salgan los próximos

**[0:11:04]** vídeos. Te veo. Chao.

