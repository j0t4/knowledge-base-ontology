---
type: raw-transcript
title: "Are you going to install Ubuntu 26.04? (I'll tell you what I'm going to do)"
youtube_id: UNdvHK_Wc2Y
url: https://www.youtube.com/watch?v=UNdvHK_Wc2Y
slug: are-you-going-to-install-ubuntu-2604-ill-tell-you-what-im-going-to-do
published: "2026-04-21"
duration: "12:58"
fetched_at: 2026-08-07
immutable: true
---

## Transcript

**[0:00:00]** La nueva release 2604 LTS longterm support del sistema operativo Ubuntu Resolute Raccoon se libera muy pronto. ¿Sabías que Canonical dice adiós definitivo a X11 igual que otras distribuciones para abrazar a Way y Genome 50? ¿Sabías también que Canonical ha apostado por la IA local? Aquellas CPUs que tengan chips NPU van a poder

**[0:00:21]** aprovecharla al máximo, pero cuidado, también ha aumentado los requisitos base del hardware para utilizar la distro y los famosos paquetes Snap siguen conviviendo con los paquetes punto dev cuando se esperaba que quizás dejara de ser un híbrido en este punto. Ubuntu es una de las más amadas y de las más

**[0:00:36]** odiadas entre todas las distribuciones, que no hay pocas. En este vídeo voy a intentar analizar todos los cambios demostrándolos en la propia distro siempre y cuando sea posible con el fin de ayudarte a decidir si es tu próxima instalación o por el contrario es la referencia de la que puedes huir. Como

**[0:00:52]** siempre os doy un análisis neutro, pero esta vez sí me mojo un poquito más al final del vídeo. Empezamos. Lo primero, Ginome 50. No solo es visualmente más atractivo, sino que el manejo se siente más natural. De todas formas, te dejo el enlace a otro vídeo en el que se analiza

**[0:01:09]** mejor el escritorio Ginome 50, que por cierto se liberó hace un mes. Bye bye X11. Hello Wayland. X11 es historia, ya no hay compatibilidad con aplicaciones X11 y Ubuntu apuesta Full Wayland. Si quieres instalar una aplicación que requiere X11 en Ubuntu 26, no te deja tirado de todos modos. Incorpora una

**[0:01:27]** capa de compatibilidad llamada Xwayland. Es automático. El sistema detecta que necesita X11 y levanta Xwayland en segundo plano. Y si quiero la sesión X11 completa, no viene instalada, pero los paquetes de la sesión antigua siguen en los repositorios Genome Session X11, pero ojo, ya no tiene soporte oficial.

**[0:01:45]** Mirad, por ejemplo, estos ojos, que es una app de hace décadas diseñada para X11 y aquí están funcionando en 2026 sin que yo haya tenido que configurar nada. Las aplicaciones han sufrido también mejoras. Eso por no decir que se han prescindido en muchos casos de las antiguas. Y ahora tenemos nuevos nombres

**[0:01:59]** para, por ejemplo, el reproductor de vídeo, Showtime, loop para el visor de fotografías e imágenes y resources, que permite una vista más limpia que el visor antiguo en cuanto al rendimiento del sistema. Hago un breve inciso. Si te pica la curiosidad por todo este mundo de los servidores de Linux o si

**[0:02:16]** directamente te ves trabajando de esto en un futuro, tienes que unirte a nuestra nueva comunidad de WhatsApp. Allí compartimos consejos, resolvemos dudas técnicas y sobre todo empezamos a ver Linux con ojos de profesional. Tienes el enlace en la descripción, pásate, saluda y sobre todo podemos empezar a trazar ese camino juntos. Y

**[0:02:33]** ahora seguimos con el vídeo. Canonical ha apostado por herramientas en el sistema operativo para la era de la inteligencia artificial. Han incluido inference snaps, es decir, paquetes snap donde han empaquetado modelos complejos como Deepsic o Gema. Instalarlos ahora es igual de fácil que instalarlos desde la tienda, sin configuraciones técnicas

**[0:02:52]** muy tediosas con lenguajes como Python u otros. El sistema detecta automáticamente si tienes una GPU Nvidia, lenguaje CUDA, o AMD rock M y configura la aceleración por hardware sin que el usuario tenga que hacer nada. Si tu procesador tiene un chip NPU, vienen más beneficios. Es un pequeño

**[0:03:09]** chip dentro de los procesadores modernos como los Intel Core Ultra o los AMD Ryzen 8000 9000 y está diseñado exclusivamente para una tarea, la multiplicación de matrices, que es el lenguaje en el que hablan los modelos de inteligencia artificial. Esto a su vez está estrechamente ligado al kernel 7.0

**[0:03:26]** incluida como novedad en este U26 que incluye soporte para este chip. Ojo, muy importante y es que técnicamente esta IA es local y privada. no envía telemetría a la nube, se puede utilizar offline y evidentemente no necesita internet a diferencia de copilot de Microsoft. Kernel 7.0 es un salto de versión mayor sobre el

**[0:03:46]** papel, tengo que decir, porque los cambios al final no son tan mayores. Tiene ya soporte para procesadores que están saliendo ahora mismo y sobre todo mejora la energía para portátiles. Ubuntu 2604, además ahora detecta si tu CPU es moderna de los últimos 5 a 8 años y usa instrucciones específicas para que

**[0:04:03]** el software sea entre un 10 y un 20% más rápido en tareas pesadas. Ubuntu U26 tiene soporte a largo plazo, son 5 años de base más 5 años de Ubuntu Pro, tranquilo porque es gratis para particulares, más otros cinco de Legacy, es decir, un total de 15 años de soporte

**[0:04:21]** en parches de seguridad. Ubuntu está utilizando el lenguaje Rust para reescribir herramientas importantes del sistema como sudo y otras utilidades. Esto promete eliminar de raíz muchos problemas de seguridad relacionados con la memoria que llevan presentes durante décadas. Luego también el cifrado del chip de tu placa base es estable por

**[0:04:41]** fin. Significa que tu disco está cifrado, pero no tienes que escribir una contraseña al inicio. Tu hardware se encarga de todo. Y existe un nuevo centro de seguridad, una nueva app centraliza todo, permisos de aplicaciones, estado del cfrado y actualizaciones de seguridad. Y aquí un detalle duro. Si Windows 11 pide 4 GB de

**[0:05:00]** RAM, aunque todos sepamos que con 4 GB no va bien, Ubuntu 2604 ha subido a 6 GB de RAM como requisito mínimo. ¿Por qué ocurre esto? No es que sea solo una mala optimización, sino el peso de los snaps al arrancar, Ginome 50 y que hoy en día

**[0:05:17]** casi cualquier navegador estándar consume ya 2 GB de RAM nada más arrancar. También se comenta que el nuevo instalador basado en Flutter es bonito y moderno, pero en discos mecánicos tipo HDD o USB 2.0, la descompresión de imágenes del sistema se siente eterna, siempre y cuando lo comparemos con versiones de hace 5 años.

**[0:05:35]** Para la instalación de software, ya sabéis que Wuntu incluye sus paquetes Snap. Sin embargo, en esta versión 26 sigue conviviendo con paquetes Devian o punto dev clásicos. Se pensaba que quizás en esta nueva versión Uto iba a romper este modelo híbrido, iba a dedicarse exclusivamente a los snaps,

**[0:05:51]** pero en principio se aceptan las dos formas. ¿Ves esto? He usado el comando tradicional de Devian, pero Ubuntu ha decidido por mí que prefiere el formato snap. El app center debuntu permite instalar snaps y. Dev sin problema, pero ignora otras formas de instalación como Flatpack o App Image. Eso ya son tres

**[0:06:09]** sitios distintos para gestionar a software. La mítica herramienta software and updates está desaparecida en combate. Esta era la mítica herramienta para cambiar repositorios o servidores y ya no tiene su icono propio. Ahora es una pestaña un poco escondida dentro del app center, lo que hace que las tareas

**[0:06:24]** de mantenimiento quizás sean un poco más difíciles de encontrar para el veterano. Luego, por otro lado, también debido a los cambios estructurales de Ginome 50, la integración nativa que permitía ver tus archivos de Google Drive en el propio sistema de archivos como una carpeta ha dejado de funcionar o es muy

**[0:06:40]** inestable. Para mucha gente que trabajáis en la nube de esta manera puede ser un problema grande. Así que si dependes de la nube de Google para trabajar aquí puedes tener un problema grave. También parece criticable que en pleno 2026, cuando existe Windows 11 y otras distros como Pop OS que ofrecen

**[0:06:55]** una gestión de ventanas avanzada, Ubunt siga con un sistema de mosaico bastante simple y si quisieras algo un poco más profesional, te va a tocar realizar instalaciones de terceros que pueden romper tu sistema. Aunque el lanzamiento esté muy próximo, los usuarios de la anterior LTS, es decir, 2404, todavía no

**[0:07:12]** vais a ver el botón grande de actualizar. Tenéis que esperar hasta agosto a la versión 26041 o abrir la terminal y forzarlo, lo cual puede ser algo arriesgado. Esto es una jarro de agua fría para el hype. Otro tema interesante es que los flavors o sabores de Ubuntu como Mate Unity,

**[0:07:30]** debido a la falta de desarrolladores voluntarios, han perdido el estatus de soporte total. no van a tener los 5 años de soporte de parches de seguridad como tiene Ubuntu 26, lo que deja a sus usuarios en una posición vulnerable a medio plazo. ¿Buscas estabilidad a largo plazo? No es buena idea quedarse en

**[0:07:46]** estos sabores. También es una señal de que el ecosistema comunitario de Ubuntu se está encogiendo. Y también ha habido varios rumores de que Canonical iba a moverse hacia la inmutabilidad. Un sistema que no se puede romper es ideal para seguridad extrema. Sin embargo, parece ser que sigue siendo un proyecto

**[0:08:02]** experimental y no apto para el gran público. Entonces, ¿quién debe instalar Ubuntu 26? Si tienes una máquina moderna, un portátil o un sobremesa, no importa, con mínimo 16 GB de RAM. Tienes una tarjeta Nvidia también moderna con la tecnología mencionada o CPUs con NPU. Y si eres usuario tipo Windows, lo digo

**[0:08:21]** sin acitud, instalaciones fáciles, sin drama, siguiente siguiente aceptar y ningún problema con los drivers. ¿Y quién no? Pues aquellos que tengáis máquinas muy antiguas con 4 GB de RAM o 6 procesadores ya de más de 10 años, existen alternativas mejores a Ubuntu 26. Y puede que tampoco quieras

**[0:08:37]** instalarlo por temas de preferencias, estas ya las sabes tú bien. No te gusta que una empresa esté detrás de una distribución, sentir que el sistema operativo te lleva con Correa, sentir que estás en el Windows de Linux y otras razones que van contra la filosofía que tú puedas tener en el mundo Linux. Pongo

**[0:08:53]** Ubuntu 2604 en la balanza y encuentro un resultado curioso. Por un lado, es un sistema que mira muy de frente al futuro, al 2030 y largo y apuesta por una IA local y privada. Aprovecha el potencial del kernel.7 para el nuevo hardware CPUs con NPU y hardware para

**[0:09:09]** GPUs modernas. Además, Ginon 50 en la migración de herramientas a Rust nos dan un sistema visualmente impecable y además resistente, con más seguridad en relación a los problemas de memoria. Y luego en el otro lado de la balanza tenemos la realidad, 6 GB de RAM como requisito mínimo. Eso evidentemente lo

**[0:09:27]** aleja de los PCs más antiguos. Existe esa fragmentación de paquetes que puede confundir bastante a los usuarios, sobre todo usuarios avanzados que hacen un uso del sistema a su manera y otras promesas como hemos hablado de la inmutabilidad que siguen en modo experimental en laboratorio y pendientes de algún día

**[0:09:45]** ver la luz cuando existe competencia que ya las ofrece. Entonces, mi opinión, lo que a mí me gusta, y esta es mi opinión, Ubuntu es de las distribuciones más amigables que existen con el usuario nuevo en Linux. Ubuntu siempre ha destacado por eso y se ha ganado a

**[0:09:59]** Pulsol la medalla de distro más amigable. Esto viene ya de hace varios años. Canonical ha apostado por esa inteligencia artificial de índole privada, respetando así a la comunidad de Linux, donde la privacidad es intocable. Yo he instalado modelos de inteligencia artificial con lenguajes como Python y entiendo que no sean del

**[0:10:17]** agrado de usuarios que suelen utilizar las distribuciones de Ubuntu. Facilitárselo, por tanto, parece un buen movimiento. El uso del último kernel que salió hace dos días, el kernel 7.0, me sorprende, aunque lo veo positivo. Fedora 44, que se liberó la semana pasada, viene con el 6.19 y supuestamente Fedora es mucho más

**[0:10:36]** puntera que Ubuntu. Aquí creo que Canonical le ha pegado un empujón hacia delante y Ginon 50 está bien. Los entornos gráficos de todos modos no son una prioridad para mí. Y ahora lo que no me ha gustado tanto. No se siente una distribución totalmente libre. Detrás de ella está una empresa y una empresa no

**[0:10:53]** se rige por los mismos intereses que una comunidad de Linuxeros. Los paquetes Snap para mí sobran y esto no tiene que ver con Ubuntu 26, sino con Ubuntu en general. Entiendo que existan usuarios que prefieran que el sistema gestione todo esto por ellos, pero en mi caso prefiero hacerlo yo. Por otro lado,

**[0:11:10]** prefiero distribuciones que no consuman tanta RAM en general. 6 GB me parecen también demasiado, incluso para equipos modernos que hoy en día probablemente ni lo sintieran. Ese Rust como lenguaje nuevo en Linux, en el kernel y las aplicaciones me parece una idea estupenda. Me gusta que le den la

**[0:11:25]** oportunidad a otro lenguaje para demostrar su valía. Esto lo veremos con el tiempo. Ahora, ¿la instalaría yo? Si me preguntáis a mí, yo que utilicé la versión Ubuntu 14 en sus inicios y tras haber pasado años utilizando servidores, la instalaría en mi PC personal, probablemente no. Reconozco que

**[0:11:41]** Canonical ha hecho un trabajo enorme facilitando la instalación de inteligencia artificial privada, algo que a mano es un infierno de dependencias en Python. Y me ha sorprendido gratamente ver el Kernel 7.0 en su versión más nueva, superando incluso la osadía o la valentía de Fedora 44. Pero aquí está el problema.

**[0:11:58]** Yo siento, personalmente siento que Ubuntu me lleva con una correa. Como usuario técnico que soy, la terminal es un espacio sagrado y no me siento muy cómodo cuando el sistema intenta tomar las decisiones por mí, especialmente haciendo referencia a los paquetes Snap. Para un usuario nuevo en Linux me parece

**[0:12:14]** la medalla de oro, pero para mí prefiero otras opciones. Creo que si debo moverme en distribuciones basadas en Ubuntu existen otras opciones mejores, como la libertad que te da Linux Mint o la filosofía de Popo S. Al final, lo bonito de Linux es que tenemos opciones para todos y todos tenemos un sitio, pero mi

**[0:12:31]** sitio hace tiempo que dejó de estar aquí. Pero, ¿y tú? Este vídeo es para ti. Espero haberte aclarado si Ubuntu 26 es tu puerta de entrada o si donde estás ahora, ya sea Arch, Devian o Yentu, es donde realmente te sientes bien. Como siempre, te leo en comentarios. Si te ha

**[0:12:47]** gustado el vídeo, dale un buen like y suscríbete. Vuestro apoyo es el motor de este canal y nos vemos en el próximo. Como siempre, habrá más. Un saludo.

