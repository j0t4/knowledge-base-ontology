---
type: raw-transcript
title: "A Guide to Getting Started with Gaming on Linux: Audits, Hardware, and Myths"
youtube_id: bikdy-e8YfQ
url: https://www.youtube.com/watch?v=bikdy-e8YfQ
slug: a-guide-to-getting-started-with-gaming-on-linux-audits-hardware-and-myths
published: "2026-05-19"
duration: "15:56"
fetched_at: 2026-08-07
immutable: true
---

## Transcript

**[0:00:00]** ¿Borro Windows hoy mismo y me paso a jugar todo en Linux? Esa es la pregunta que todos os hacéis ahora que Linux ronda el 5% de cuota en Steam. Mi tarjeta es antigua, pero claro, aparecen los miedos de siempre. ¿Qué pasa con mi tarjeta Nvidia? ¿Voy a perder

**[0:00:14]** rendimiento? ¿Van a funcionar todos mis juegos en Linux o me va a tocar vivir en una terminal de comandos configurando cada dos por tres? Linux ya no es un experimento. Vamos a entender la tecnología que lo cambia todo, desde Proton hasta el efecto Steam Deck. Y vamos a comprobar el estado actual del

**[0:00:29]** gaming en Linux, qué funciona, que ha dejado de ser un problema y qué juegos a día de hoy siguen siendo el muro imposible. Además, quiero darte una pequeña hoja de ruta para que audites tu situación actual. Enseñaré rápidamente cómo valorar tus juegos y tu hardware para que sepas con datos si hoy es el

**[0:00:46]** día para dar el salto o es mejor esperar. Para elegir la distro, hoy cuento con ayuda. A ver, ¿cuál es mi cámara? Esta. Vamos a por ello. Para llegar a este 5% de cuota que parece poco, pero son millones de personas, Linux ha tenido que subir tres veces de nivel en dos

**[0:01:03]** décadas. Antes, si querías jugar, el título tenía que estar específicamente programado para Linux, como los clásicos Quake y Doom. Si no había un port nativo, dependías de un Wine primitivo que fallaba más que una escopeta de feria. Wine no es un emulador. Wine is not an emulator. Es un traductor. Toma

**[0:01:21]** las peticiones del juego y las traduce al momento para que el kernel de Linux las entienda. En 2013, Balb Steam para Linux, abriendo así la puerta para estudios comerciales. Y en el 2018 nace Proton. Balbe toma Wine, lo vitamina y lo integra en Steam. Por primera vez, el

**[0:01:38]** usuario no tiene que configurar nada ni el desarrollador del juego tiene que mover un dedo. Se trata de un contenedor seguro. El juego cree que está en Windows, pero corre en el músculo de Linux. Pero, ¿qué hace cuando el juego dice Windows abre esta ventana? Wiine intercepta esa llamada a la API de

**[0:01:53]** Windows y la traduce a una llamada equivalente en el kernel de Linux en POSX. es traducción del lenguaje en tiempo real, no es una imitación del hardware. En 2022 nace la Steam Deck y no se trata solo de una consola, es un estándar. Antes los estudios de desarrollo de videojuegos decían, "¿Para

**[0:02:10]** qué voy a optimizar este juego si solamente es un 1% del mercado?" Pero con la Steam Deck el argumento cambió, fue, "Tengo que optimizarlo porque hay millones de personas con esta consola entre las manos." Nació el sello Deck Verified, un sello de calidad que decía que si funciona en la Steam Deck también

**[0:02:27]** funciona en tu sobremesa. Todo esto llevó a una madurez del ecosistema Linux para videojuegos. hizo que varias herramientas de la comunidad se volvieran profesionales. Apareció Lutris, un manager todo en uno. Lutris usa scripts de la comunidad para instalar juegos de cualquier tienda, Google Games, Epic Games, Ubisoft Connect, EA app, emuladores o juegos

**[0:02:47]** locales. No solo usa Wine, permite intercambiar motores, motores nativos como Proton RetroArch y lo hace de forma independiente para cada juego, empleando esos runners o scripts de la comunidad, que tiene una base de datos enorme, por cierto, creando un Windows en miniatura para cada instalación por separado. Aparece otro de los grandes, Heroic

**[0:03:06]** Games Launcher. Es un cliente nativo de código abierto, diseñado específicamente para gestionar las bibliotecas de Epic Games, Google Games y Amazon Games en Linux de forma ligera y eficiente. A diferencia de los clientes oficiales, que suelen ser pesados y lentos, Heroica actúa como una interfaz extremadamente ligera y lo hace para herramientas

**[0:03:25]** potentes de la línea de comandos. Permite seleccionar versiones específicas de Proton Wine para cada título de forma individual. Sincroniza tus partidas en la nube de forma automática y al igual que Lutris, gestiona prefijos que lo que hacen es crear un entorno de ejecución totalmente aislado. Así garantiza que cada título

**[0:03:41]** tiene sus propias librerías sin interferir con las instalaciones de otros. Aquí ya es donde Linux se quita los complejos y empieza a mirar a Windows de tú a tú. En Windows, la mayoría de juegos utilizan Direct X, un conjunto de APIs propietarias de Microsoft que actúa como un

**[0:03:55]** intermediario principal entre el software, los juegos y el hardware, la GPU, el sonido, etcétera. Pero Linux prefiere Vulcan. Vulcan es un estándar de código abierto y una API de gráficos de bajo nivel. Permite un acceso mucho más directo a tu hardware de vídeo y elimina intermediarios innecesarios. A

**[0:04:13]** diferencia de Tire X, destaca por su altísima eficiencia y su carácter multiplataforma, siendo el pilar fundamental que permite a Linux alcanzar o incluso superar el rendimiento en Windows. Todo gracias a esta traducción de instrucciones en tiempo real. En 2018 nace el corazón de Proton, DXVK, Direct X Vulcan. Raduce las instrucciones de

**[0:04:34]** Direct 3D, 10 y 11 a Vulcan en tiempo real. Al ser Vulcan más directo, permite que tu hardware, como tu tarjeta, rinda de forma más pura, eliminando capas innecesarias como las que tiene Windows. VKD 3D Proton es el hermano mayor. Se encarga de traducir Direct X12 a Vulcan.

**[0:04:51]** Balve tiene ingenieros trabajando a tiempo completo para hacer que esta traducción no tenga latencia. El share precatching. Steam descarga los mapas de sombras ya calculados y precompilados para tu modelo de gráfica y tus drivers. Mientras que en Windows tu PC puede dar algún que otro tirón cuando está

**[0:05:07]** cargando estos shaders en tiempo real. En Linux la experiencia es fluida porque ya está precargado desde el minuto uno. Y ojo, el salto a Wayland. ¿Habrás oído hablar de Way estos días? Sobre todo porque se está incluyendo como una actualización masiva en las distribuciones más importantes de Linux.

**[0:05:23]** Se está abandonando el estándar anterior, X11. Es un estándar de los años 80 que ya no puede seguir el ritmo del hardware moderno en cuanto a gaming. Para un gamer de 2026, pasarse a Wayland es activar funciones tan importantes como esta. Explicit sync. Esta es la salvación para los usuarios de Nvidia.

**[0:05:40]** Gracias a esta sincronización explícita, traducido al español, el sistema y el driver por fin hablan el mismo idioma. ¿Cuál es el resultado? Se acabó ese flickering, ese parpadeo molesto y los tirones visuales en el escritorio y en el juego. El HDR real se ven colores vibrantes y sombras profundas de forma

**[0:05:57]** nativa. La gestión de monitores ha mejorado. Si tienes dos monitores, uno de 144 Hz y otro de 60, cada uno rinde al máximo sin entorpecerse el uno al otro. Y hay menos input lag. Existe una comunicación mucho más directa con la gráfica para que tu ratón responda al

**[0:06:12]** instante. Esto en juegos competitivos marca la diferencia. Y ahora que sabemos lo anterior, contestamos a las preguntas más comunes. ¿Funcionarán todos mis juegos? Tengo 200 juegos en Steam. ¿Y cuántos voy a perder con el cambio? Pues amigo, no tienes que adivinar nada. Existe Proton DB. Si tus juegos

**[0:06:28]** principales están aquí listados y son Platinum o Gold, estás a un solo clic de distancia de Linux. Protond no es una web oficial de Balve, es mejor. Es una base de datos alimentada por miles de usuarios reales con hardware real que nos ahorra tiempo a todos. Ahora haz

**[0:06:43]** esto. Lógate en Proton DB. Puedes conectar tu cuenta de Steam de forma segura y la web analizará toda tu biblioteca automáticamente. Haz balance. No cuentes el número total de juegos, cuenta el número total de horas de uso. Si aproximadamente el 90% de lo que juegas es compatible con Linux, el 10%

**[0:06:59]** restante, ese juego indie que probaste una vez porque salió una demo, pues no debería ser un bloqueante. Un tip, lee también los comentarios que han puesto otros usuarios. A veces un juego es gold porque simplemente necesita que escribas algo como esto en la ejecución del mismo. ¿Y qué pasa con los juegos que no

**[0:07:14]** están en Steam? Lo veíamos antes, Proton es de código abierto, lo que ha hecho que la comunidad se haya volcado en crear herramientas increíbles que van a funcionar con otros juegos que no están en Steam. Pasamos de los clientes oficiales para Windows, que suelen ser lentos y pesados, y lo que hacemos es

**[0:07:28]** usar lanzadores nativos y ligeros. Heroic Games Launcher para Epic, Good All Games y Amazon. Te logas con tu cuenta de Epic o GOG y tienes toda tu biblioteca lista. Heroicarga de descargar el juego y aplicarle la versión de Proton que tú elijas con un solo clic. es bastante mejor que el

**[0:07:43]** lanzador de Epic de Windows. Y por otro lado veíamos a Lutris. Lutris para EA o Ubisoft usa los scripts creados por la comunidad para automatizar instalaciones complejas. ¿Quieres instalar battle.net para jugar a [ __ ] o la app de EA para Battlefield. Lutris descarga todo lo necesario, configura las librerías y te

**[0:08:00]** deja el icono listo para jugar. Ahora, para tu auditoría, haz esto. Identifica tus plataformas. Haz una lista de todos los juegos que tienes fuera de Steam. Consulta esta web Artiat Jet. Para juegos de Epic como Fortnite o Ubisoft como Rainbow Six, esta web es básicamente la Biblia. Si el juego es

**[0:08:17]** Denide, no funcionará en Linux aunque uses Luterris o uses Heroic. Vale, bien, pero tengo que utilizar la terminal para todo. Hoy en día la terminal es un superpercional, pero no es indispensable. Distros como Popos o Novara tienen centros de software como la App Store o el Google Play donde

**[0:08:34]** instalas Steam, Discord o OBS con un solo clic del ratón. Nos olvidamos también de la gestión de drivers. Ya no es necesario ir a la web del fabricante para descargarse la última actualización de los drivers de tu tarjeta gráfica. El sistema te avisa cuando hay un driver de

**[0:08:47]** Nvidia disponible, por ejemplo, y te permite actualizarlo con un solo clic del ratón. Se instala de forma automática. También existe otro mecanismo de instalación denominado Flappack. Se trata de software autoconenido, no rompe nada, se autogestiona y se hace todo desde la interfaz gráfica. Hoy día usamos la terminal como mecanismo alternativo a

**[0:09:05]** los que nos gusta usarla, pero para jugar no vas a tener que tocar ni un solo comando, salvo que tú quieras. Vale, pero existe esa capa de traducción de la que hemos hablado antes, no perderé FPS en el proceso. Si hay un traductor de por medio, el PC pues

**[0:09:18]** tendrá que trabajar más, ¿verdad? Hoy en día la pérdida es apenas perceptible y la ganancia suele ser real. Es lógico pensarlo, pero la realidad es que el sobrecoste de Proton es mínimo comparado con la ligereza del sistema. Mientras Windows consume recursos en telemetría y procesos de fondo, el kernel de Linux se

**[0:09:34]** vuelca completamente en el juego. El resultado, quizás pierdas dos o tres FPS, pero vas a ganar en esta habilidad. Los tirones desaparecen porque la gestión de hilos es bastante más óptima en Vulcan, ¿vale? Pero he oído que Nvidia en Linux es un dolor de cabeza, es un desastre de parpadeos y errores.

**[0:09:52]** No, en 2026 Nvidia ha dejado de ser el villano en toda esta historia. Si tienes una AMD Radeon de las series 5000, 6000, 7,000 o superiores, tienes la alfombra roja. Los drivers de AMD son open source y se integran directamente con el kernel de Linux en un componente que se llama

**[0:10:08]** mesa. No tienes que descargar nada de una web. El sistema ya sabe cómo sacarles el máximo partido. Además, soportan Wayland de forma nativa y perfecta desde hace años. Si tienes una Nvidia moderna de menos de 10 años, la respuesta es okay, pero con un asterisco. Debes asegurarte de instalar

**[0:10:23]** los drivers privativos y además utilizar una versión reciente del driver, mínimo una 55 superior. Funciona perfecto, no vas a tener el problema, pero dependes de una empresa privada Nvidia en sacar los drivers o las nuevas actualizaciones de ese driver. NVIDIA Legacy. Si tienes una tarjeta Nvidia antigua de más de 10

**[0:10:41]** años, mucho cuidado. Estas tarjetas usan drivers antiguos que no se llevan ya bien con Wayland. Tendrás que utilizar el protocolo viejo, el antecesor X11 y te vas a perder muchas de las mejoras de las que hemos hablado antes, HDR y la fluidez de otros componentes. Y tarjetas Intel Arcast novedosas, no tendrás

**[0:10:59]** problema porque al igual que AMD sus drivers van integrados en el kernel. El único riesgo es que es un hardware bastante moderno y pueden necesitar parches para títulos de juegos en momentos puntuales. Vale, pero ¿y ahora qué distribución elijo? Porque hay muchísimas. Me pierdo entre Ubuntu, Arch, Fedora. ¿Cuál de todas utilizo

**[0:11:17]** para jugar? Olvide las guerras de distros. Es mucho papeleo. Si quiere jugar sin que se le caiga el sistema, tiene distribuciones muy claras. Pop OS para el ciudadano pragmático. Si usted no quiere jaleos, tiene una tarjeta en Nvidia y quiere un sistema que sirva para trabajar por la mañana y jugar por

**[0:11:32]** la noche sin tocar un solo comando, esta es su póliza. Instalar y punto. Novara basada en Fedora para gamers exigentes. Si usted busca que cada frame de su PC esté optimizado al milímetro, pero no quiere estar 3 horas configurando librerías, aquí tiene el trabajo hecho por expertos. Rendimiento puro sin

**[0:11:50]** complicaciones. Bacite o basite, esta es la que piden los modernos en 2026. Es inmutable y también para el usuario de consola de juegos. Si usted lo que quiere es encender el PC y que parezca una Steam Deck gigante, olvidándose de que existe un sistema operativo debajo, esta es su

**[0:12:06]** ventanilla a prueba de bombas y de dedos inquietos. Garuda para el discotequero con red de seguridad. Si le gusta que su escritorio brille más que una feria y además es de los que toca donde no debe, Garuda le permite arriesgarse porque siempre tendrá el botón del pánico disponible para volver atrás. Postureo y

**[0:12:23]** tranquilidad. Kos la niña bonita del rendimiento en Linux, es para pilotos de carreras. Si usted tiene un procesador de última generación y quiere exprimirlo hasta el último hercio para ganar cada milisegundo de ventaja, esta es la élite. Eso sí, es solo para aquellos que ya saben bucear en la terminal.

**[0:12:41]** Hala, me largo a casa que ya me he pasado por 2 minutos y aquí las horas extras no las paga nadie ni falta que hace a mandar. Y volviendo a la realidad, Linux ha avanzado más en los tres últimos años que en los 20 anteriores, pero no es un sistema

**[0:12:55]** operativo para todo el mundo. En este canal os soy totalmente honesto, si el gaming para ti es algo esencial, algo primario o quizás es lo más importante para ti en tu PC, aquí van las razones reales por las que hoy no vas a poder prescindir de Windows totalmente. Si tu

**[0:13:09]** vida gira alrededor de Valorant, League of Legends, Call of Duty o Rainbow Six, debes quedarte en Windows. Razón técnica, estos juegos usan sistemas anticheat que se instalan kernel, es decir, al nivel del corazón del sistema. Linux, por una cuestión de seguridad y arquitectura, no permite que un software

**[0:13:25]** de terceros tenga ese nivel de control. No es que Linux no pueda ejecutarlos, es que los desarrolladores del juego obligan a que el sistema operativo ceda ese control. En la web Artiat Jet puedes consultar el estado de los juegos que tienen el anticheat y si son o serán

**[0:13:40]** jugables en Linux. Otro tema, si eres esclavo de los periféricos o ecosistemas de hardware, ten esto claro. Hay cero apps oficiales. Las que hay suelen desarrollarse para Windows exclusivamente, pero como siempre existen alternativas de la comunidad. Puedes utilizar Open RGB para las luces, Piper para ratones o Solar para

**[0:13:59]** Logitech. Son potentes y son ligeras, pero requieren una curva de aprendizaje. Pueden darse algunas funciones perdidas si tu sistemas, tus macros son muy complejas. Y mi consejo, si tu identidad gamer depende de que tu ratón y tu teclado brillen al unisono con el software oficial, entonces quédate en

**[0:14:16]** Windows. Y la última, necesitas algo de paciencia, no mucha, pero algo. El 95% de las veces va a ser click y jugar, pero cuando algo falla, un codec de vídeo un poco rebelde o un ajuste de Wayland, tendrás que buscar la solución en internet, en un foro, y a veces

**[0:14:31]** tendrás que utilizar la terminal. Si no tienes ese mínimo de curiosidad técnica o de ganas de solucionar los problemas por ti mismo, en Linux vas a sufrir un poquito. El gaming ha sido durante décadas el muro que frenaba a muchos el salto a Linux y con razón, pero hoy en

**[0:14:45]** día ese muro ya no es tan alto. Si no tienes necesidades específicas de software, como hemos visto antes, el cambio no solo es posible, es una experiencia muy recomendable. Disfrutar de tus juegos hoy es viable, es fluido y en muchos casos te permite exprimir tu hardware más allá de lo que Microsoft te

**[0:15:02]** permite, dándote a ti el control total para optimizarlo. Mi consejo es sencillo, no saltes al vacío sin mirar primero. Si el gaming es vital para ti, haz tu propia auditoría. Usa protond, mira tus juegos, compruébalos, lista y comprueba tus periféricos y decide, honestamente qué es prescindible y qué

**[0:15:18]** no. Mi recomendación tampoco es hacer un Dual Boot con Windows en el mismo disco. Es un tema que puede complicarse y puedes llegar a perder datos. Instala Linux en un disco aparte en tu mismo sistema. Prueba en él y decide con datos empíricos sin fanatismos. Si esa auditoría personal sale positiva,

**[0:15:35]** bienvenido. Y si no, Windows seguirá ahí con sus cargas, sus cosas buenas y sus cosas malas. Soy Juan, Secton para los amigos como tú que te has quedado hasta el final de este vídeo y agradezco de corazón todo tu apoyo. Si te ha servido, dame un like, suscríbete y seguiré

**[0:15:50]** trayendo contenido de este estilo. Cuídate y nos vemos en el siguiente. Ciaau.

