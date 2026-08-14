---
type: raw-transcript
title: "I've seen the Systemd code (It's been deleted)"
youtube_id: QP7VmekNEHo
url: https://www.youtube.com/watch?v=QP7VmekNEHo
slug: ive-seen-the-systemd-code-its-been-deleted
published: "2026-04-05"
duration: "15:17"
fetched_at: 2026-08-07
immutable: true
---

## Transcript

**[0:00:00]** ¿Te imaginas encender tu ordenador con Linux y que antes incluso de abrir el navegador tu propio sistema ya haya decidido [música] si tienes permiso para ver según qué contenido? Lo que hasta ayer era una teoría de la conspiración ha tocado tierra en el repositorio de GitHub de System Day por unos días. ¿Qué

**[0:00:17]** está pasando con System Day y la verificación de edad? ¿Por qué se está armando tanto revuelo ahora con este tema? Resumidamente, las leyes de los últimos años están empezando a forzar que exista una verificación de edad, ya no a nivel de aplicación o a nivel de sitio web, que es a las que estamos

**[0:00:31]** acostumbrados, sino a nivel de sistema operativo. Recientemente, System D, el gestor de servicios modernos que incluyen las distribuciones más comunes, ha decidido mover ficha e incluirlo en su código. La privacidad en Linux es algo que se ha dado históricamente por incuestionable, por lo que se ha levantado mucho debate, mucha polémica y

**[0:00:49]** mucha oposición. En este vídeo vamos a desgranar todo este lío. Primero, contexto legal, las leyes de Estados Unidos y Brasil que han forzado este movimiento en System D. Segundo, las acciones de los desarrolladores de System D que han movido ficha y han encendido todas las alarmas. Tercero, entramos en la terminal para ver

**[0:01:06]** exactamente qué líneas de código se han añadido a System D para establecer esta verificación de edad. Y por último, te traeré mi opinión sobre si esto es una traición a la filosofía de Linux o es un mal con el que tenemos que vivir. Empezamos. Octubre de 2023. El Reino

**[0:01:22]** Unido aprueba la Safety Act. Empieza la presión para que las plataformas aseguren la edad de los usuarios de forma altamente efectiva. Mayo del 24 entra en vigor en la Unión Europea el reglamento Eidas 2.0. Se sientan las bases para la European Digital Identity Wallet, un monedero digital que permite

**[0:01:40]** verificar atributos como la mayoría de edad de forma estandarizada. Hasta aquí, hechos objetivos en cuanto a legislación. son una declaración de intenciones materializable a futuro, si acaso. Genera debates, teoría de la conspiración y oposición, por supuesto, pero no dejan de ser algo esencialmente etéreo en ese momento. Pero en el verano

**[0:02:00]** de 2025, Brasil y dos estados americanos, el estado de California y Colorado, activan leyes que apuntan a que la verificación de edad debería ser un asunto del sistema operativo. así las leyes digital e en estado vigente y ejecutable. Se promulgó en septiembre del 25 y entró en pleno vigor el 17 de

**[0:02:19]** marzo de 2026. Es la primera ley que menciona que el control debe estar en la arquitectura del producto. Por eso, distribuciones como Fedora o Ubuntu han tenido que buscar una forma de que el sistema sepa la edad. Todo esto para no ser multadas con hasta 50 m000ones de

**[0:02:35]** reales brasileños que son un equivalente a 8,4 millones de euros. En California, la AB 1043 Digital Age Assurance Act, la ley está aprobada. Entrará en vigor el 1 de enero del 27, pero las empresas como Apple, Google y por extensión los desarrolladores de Linux como RedHT ya están integrando el código para llegar a

**[0:02:55]** tiempo. Esta ley obliga a que los sistemas operativos soliciten la edad o la fecha de nacimiento durante la configuración inicial del dispositivo, es decir, en el setup. Este dato debe generar una señal de edad, H signal, que el sistema operativo comparte con las aplicaciones a través de una API, como

**[0:03:11]** la que acaba de aparecer en System Day, que veremos más adelante. Y en Colorado, la SB2651, está en fase de debate final, abril del 2026. Propone un sistema de age brackets o digamos rangos de edad que van desde menores de 13 años, de 13 a 17 años y

**[0:03:29]** mayores de 18. El sistema operativo guarda el rango y lo entrega mediante una API a las apps. Colorado busca ser el estado que refine la ley de California para hacerla menos intrusiva, pero igual de obligatoria. En resumen, la ley obliga a que sea el sistema operativo el que actúe como un validador

**[0:03:46]** con el fin de que el usuario no tenga que proveer su DNI o su fecha de nacimiento a cada red social o aplicación de forma individual. Vale, vamos a ver qué ha ocurrido con System D. Este es el GitHub de System de público y dónde existe el código de este

**[0:04:01]** gestor tan popular. Para los que no lo sabéis, GitHub es la plataforma donde se encuentran los repositorios de código de muchas herramientas en el mundo del software libre. Como veis, es colaborativo y aquí están los principales contribuidores, entre ellos Poetering, Leonard Pottering, que es, digamos, el líder de la iniciativa

**[0:04:19]** System D desde que nació. Las personas que trabajan en este código en concreto para subir parte del código que han probado y que han añadido, hacen un pull request, que es básicamente decir, voy a subir esto, necesita aprobación. Y una serie de revisores lo validan para que se incluya en, digamos, la línea

**[0:04:35]** principal o en la rama principal del código. Vamos a fijarnos exclusivamente en esta de aquí, la 40954. Como veis, aquí el código ha sido fusionado con la rama principal de System D. ¿De acuerdo? Esto quiere decir que algún día acabará en una versión de System D en los sistemas Linux que lo

**[0:04:52]** implementen. Y como veis, el desarrollador que hace el comit indica, se almacena la fecha de nacimiento para la verificación de edad como requieren las recientes leyes de California, Colorado y Brasil. XDG Desktop Portal está añadiendo un sistema de verificación de edad que necesita una fuente para recuperar la edad del

**[0:05:08]** usuario. Userb, que es parte de System D, ya almacena metadatos personales como el email, el nombre real y la localización. Así que la fecha de nacimiento cabe perfectamente. Es decir, se introduce el campo birth date o la fecha de nacimiento y la interfaz IO System de User age Verification dentro

**[0:05:26]** de los registros de usuario de System D home, que hemos visto que es una utilidad reciente de System D. y user de BD. A esto la comunidad de Linux explota. Se abren multitud de hilos como este en Redit y en y en Hacker News y los hilos de gente opinando que esto es

**[0:05:44]** una invasión de la privacidad, que debería extirparse del ecosistema Linux, que System D no tiene necesidad de hacer esto. Como veis, controversia, hilos y hilos de gente opinando al respecto, opiniones sobre la vigilancia global, el hacerlo bajo la bandera de protección a los menores y cómo están intentando

**[0:06:04]** llegar a proyectos de código libre. Y no solo son opiniones, hay una serie de forks que le denominan forks de protesta. Un fork en el mundo del desarrollo es una dicotomía o una división del código. Es decir, el código de una herramienta o de una aplicación sigue una línea y de él se excisiona

**[0:06:23]** otra en otra rama distinta. Es decir, es como una bifurcación en la que un código sigue una línea y en el otro otra. Y básicamente significa a partir de un punto del estado de ese repositorio de código para, por ejemplo, como han hecho, eliminar toda la parte relacionada con la verificación de edad.

**[0:06:40]** Este es uno de ellos. System de No age verification es exactamente System D en ese punto, pero sin esta parte incluida por los desarrolladores de System D. Y luego está esta otra de este hombre Jeffrey Sardina que es la más relevante, la ha llamado Liberated System D y que

**[0:06:55]** como digo, esto representa un fork, un nuevo camino para esta herramienta, para System D. Vale, aquí las razones de haberlo hecho. El propósito de Liberated System D es exactamente hacer una sola cosa y hacerla bien, eliminar la vigilancia de el base o del código base de System D, pero la cosa no termina

**[0:07:14]** ahí. System D o el código base de System D. Los desarrolladores oficiales de la rama principal realizan un revert de ese comit inicial, el comit inicial que veíamos al principio, incluyendo todas las modificaciones necesarias para la verificación de edad. En este caso, un par de semanas después o semanas

**[0:07:33]** después, lo eliminan, supuestamente por las presiones y la reacción de la comunidad de Linux. Y aquí, además, expresan una serie de opiniones por las cuales se han tomado esta decisión. Tras una extensa discusión en la comunidad, una reversión legal y la consideración de las implicaciones de privacidad, hemos decidido no implementar la

**[0:07:53]** atestación de edad o la señalización por rangos de la edad a nivel del sistema operativo, tal como se prototipó inicialmente. Y aquí viene lo interesante, explican por qué. Las preocupaciones sobre privacidad y libertad, introducir el almacenamiento de la fecha de nacimiento o consultas de edad, incluso si son solo locales, crea

**[0:08:12]** una nueva clase de datos sensibles del usuario en el sistema operativo que no existía antes. Existe el riesgo de normalizar comprobaciones tipo permiso dentro de la sesión de escritorio, lo que podría extenderse a controles mucho más invasivos en el futuro. Las distribuciones impulsadas por la comunidad, especialmente las no

**[0:08:28]** corporativas, no tienen ni la estructura ni el deseo de actuar como autoridades de identidad o de edad. Forzar la creación de cuentas o la introducción de la edad rompe la experiencia de simplemente funciona sin necesidad de cuenta, que muchos usuarios valoran en Linux. Una implementación mínima o local

**[0:08:44]** sigue exponiendo a los usuarios a bloqueos de sitios web o apps si estos deciden desconfiar de los sistemas operativos que no emiten señales, creando un requisito de facto de todos modos. extralimitación legal y jurisdiccional. Aquí muestran su posición ante la ley. Leyes como la de California y la de Colorado parecen

**[0:09:00]** estar mal redactadas para proyectos voluntarios y descentralizados. Las principales distribuciones como Ubuntu o Fedora bien han pausado, rechazado o nunca llegaron a comprometer cambios concretos. Y luego finalmente establecen lo siguiente. Podríamos reconsiderarlo si surge un estándar criptográfico de prueba de edad de conocimiento cerge que no requiera almacenar la fecha de

**[0:09:24]** nacimiento. Los tribunales anulan o aclaran las leyes para eximir a los proyectos pequeños o de código abierto. Se forma un consenso comunitario de participación opcional OPTIN que realmente preserve la privacidad. Y finalmente, por estas razones comentan, por ahora mantenemos el sistema libre. de metadatos y APIs relacionadas con la

**[0:09:45]** edad. Luego es interesante ver el mensaje de Leonard Peterin, que es, digamos, el TCH Lead o el líder digamos de la iniciativa de System D desde sus inicios. Comenta lo siguiente. Dice que la edad es un campo opcional dentro de la base de datos de usuarios, dentro de

**[0:10:00]** un Jason Object o un objeto Jason. No es un motor de políticas, no es un API para aplicaciones, solamente hemos definido el campo y que se ha estandarizado sí y solamente si la gente quiere almacenar ese dato. Aquí estáis equivocados en cuanto a qué es lo que hace System D

**[0:10:17]** aquí. Y lo siento, ya no estoy interesado en este tipo de discusiones. Este no es el lugar adecuado para ello y por favor no lo volváis a traer aquí. Gracias. Como veis, en resumen, systend, los desarrolladores incluyen este cambio, añaden el campo de edad dentro de la información del usuario. La

**[0:10:34]** reacción de la comunidad es bastante fuerte porque toca ciertos temas controvertidos, como hemos visto, y finalmente deciden devolverlo con un mensaje indicando cuál es la razón para no incluirlo en las siguientes versiones de System D. Y ahora vamos a comprobar directamente en la consola qué fue el código que se añadió a las utilidades de

**[0:10:53]** System D que incluyen esta verificación de dato, los campos relacionados con ella. Para ello estoy en una distribución de Fedora 44 en su versión beta, que por cierto sale su versión definitiva este mes a mediados. Traeré revisión de la misma al canal porque es muy interesante los cambios. Bueno,

**[0:11:10]** primero ver que podemos utilizar las utilidades de system D como esta de aquí que hace referencia a user DB, que es parte de la utilidad para controlar la información de los usuarios. Si yo hago esto, pues veo la información de mi usuario. Aquí no encontramos nada relacionado con la fecha de nacimiento.

**[0:11:26]** Lo que sí que he hecho es descargarme System D en la versión concreta en la que se incluyó ese cambio. Este es el código de System D al completo descargado de ese repositorio Git que veíamos en el capítulo anterior y lo he compilado directamente. Bueno, entonces ahora puedo utilizar este system de

**[0:11:41]** instalado en local para ver lo que queremos averiguar. Entonces, si yo utilizo el home CTL, no el de mi sistema, sino el que he compilado aquí dentro de la carpeta build tras la compilación, voy a utilizar help y vamos a grepear o vamos a filtrar por el campo

**[0:11:55]** birth y me dice que se le puede indicar a Homect un campo birthdate. Entonces, vamos a crear un nuevo usuario utilizando build home ctl, créate user demo. Se va a llamar user demo y que tenga pues de fecha de nacimiento, por ejemplo, esta fecha, el 15 de mayo de

**[0:12:11]** 2008. y me dice que indique un nuevo password, ¿de acuerdo? Y técnicamente me lo ha creado. Si podemos ejecutar el comando de nuestro build, repito, de esta versión, pues veis que me está dando más información. Y el primer campo que encontramos es el birth date. Como veis, yo lo he tenido que incluir a mano

**[0:12:27]** porque yo he querido, pero imaginaros que el día de mañana la legislación obliga a distribuciones como Fedora a que cuando tú crees una cuenta de usuario, obligatoriamente tengas que introducir el campo de fecha de nacimiento. Estos datos podrían compartirse a través de ese bus de información a múltiples aplicaciones que

**[0:12:45]** estuvieran corriendo en esta distribución. ¿Qué ocurre? que por ejemplo un navegador podría escuchar el boost del sistema como seguramente ya hace, hacer una query o una request para, por ejemplo, diferenciar si el usuario que está actualmente logado es adulto o no es adulto y después a partir de ahí en consecuencia no mostrarle el

**[0:13:03]** contenido o no abrir una aplicación sin indicar que esto ya no existe en la rama main por lo que acabamos de ver en el capítulo anterior, es decir, el equipo de System D lo ha eliminado por completo dada la polémica. Linux es muy distinto a otros sistemas operativos. Es el

**[0:13:18]** sistema operativo que da libertad con sus pros y sus contras y eso le diferencia de otras filosofías como la de Windows, MacOS, iOS o Android. Los desarrolladores de System D han decidido incluir un aspecto técnico nuevo, un campo de fecha de nacimiento en el sistema de cuentas de usuario que graba

**[0:13:34]** o almacena la edad de ese usuario dentro del sistema operativo. Dos cosas hay que decir y es que el campo es un campo adicional en ese Jason del usuario y segundo que es totalmente opcional, nadie te obliga a usarlo, pero el debate no gira en torno a si System D ha hecho

**[0:13:49]** bien incluyendo o no este cambio, o si System D es monolítico y ya se está pasando de incluir funcionalidades que no le corresponden dentro de todo su ecosistema. El debate gira más bien en torno a qué puerta ha abierto este cambio. Con ello están incluyendo la infraestructura del sistema operativo o

**[0:14:05]** lo que parece el principio de la misma para que el día de mañana una nueva ley de la nación de turno pueda activar un control de edad más o menos estricto por tu propia seguridad. Y no sé vosotros, pero yo cada vez que oigo esta frase se me activan todas las alarmas. O dicho de

**[0:14:21]** otro modo, que todo esté ya implementado, bien ahí esperando por si acaso el día de mañana los gobiernos consideran que es necesario para todas las distribuciones que quieran operar de forma legal en tu país. Una gran parte de los usuarios de Linux están precisamente en esta plataforma para

**[0:14:36]** escapar del control. Entonces, me parece normal que esto haya levantado tanta polémica en la comunidad. Ahora bien, también creo que el debate es más profundo de lo que aparenta ser. Necesitamos control de edad. Evidentemente, nadie quiere ver como un menor accede a donde no debe, pero en mi

**[0:14:51]** opinión no es el qué, sino el cómo. Hasta hoy mi sistema era ciego. No le importaba quién lo usara, si un niño de 14 años o un adulto. ¿Debo entregarte mi edad para hacer de internet un lugar más seguro? Dadle un buen like y suscribiros si os ha gustado el vídeo de hoy. Como

**[0:15:05]** siempre os digo, es la mejor manera de seguir creando este tipo de contenido. Dejadme todas vuestras reflexiones en comentarios, que ya sabéis que os leo y como siempre nos vemos en el próximo vídeo. Ciaau.

