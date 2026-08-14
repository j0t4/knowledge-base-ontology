---
type: raw-transcript
title: "This is how the EU wants to use your operating system"
youtube_id: cBU-2axRao4
url: https://www.youtube.com/watch?v=cBU-2axRao4
slug: this-is-how-the-eu-wants-to-use-your-operating-system
published: "2026-05-03"
duration: "20:09"
fetched_at: 2026-08-07
immutable: true
---

## Transcript

**[0:00:00]** La Comisión Europea ha dado un paso que pretende cambiar como entendemos internet hoy en día. El plan de ejecución para la verificación de edad en cualquier dispositivo es ya una realidad. Su objetivo, el inicial al menos, es la protección de menores en internet. ¿Te imaginas entrar en cualquier página web y que un check

**[0:00:17]** verde aparezca sin que tú hayas tenido que aceptar un pop-up ni enviar fotos de tu DNA a un servidor desconocido sin teclear nada? En este vídeo te voy a enseñar qué se está poniendo en práctica por la Unión Europea, por qué están enfatizando la verificación de edad en

**[0:00:31]** el ciberespacio, el debate que existe alrededor de ello y siendo este un canal técnico, veremos cómo piensan hacerlo de forma que gente como tú y como yo, que nos dedicamos a las tecnologías de la información, particularmente Linux, no rompamos el sistema y no saltemos cualquier mecanismo de cumplimiento que

**[0:00:46]** nos pida personales como la fecha de nacimiento. Y si no te dedicas a los ordenadores, quédate igualmente, porque vas a entender cómo los gobernantes europeos están intentando atajar un problema que lleva décadas dando tumbos sin solución aparente. La verificación de edad en línea de un usuario. Vamos allá. El 15 de abril, la Comisión

**[0:01:05]** Europea liberó la app que va a habilitar este control de edad. Podrá demostrar que eres adulto ante una web sin que esa web ni el gobierno sepan realmente quién eres tú. Ojo, realmente no han liberado la app. La app ya la tienen, se llama Eudi Wallet y ya existía de antemano.

**[0:01:21]** Pero, ¿qué es exactamente esta wallet? No se trata de un monedero de criptomonedas ni un almacén de fotos de tu DNI. La Eudi Wallet es un contenedor de identidad soberana. Imagina que tu identidad se divide en pequeñas piezas. En el mundo real, en una interacción presencial, el portero de la discoteca o

**[0:01:38]** el empleado de la oficina de alquiler de coches te pide el carnet de identidad y ve no solo tu fecha de nacimiento, sino tu dirección, nombre completo, nacionalidad, todo lo que realmente no es necesario para esa comprobación. La EUD Wallet rompe con eso. En el mundo digital, gracias a lo que ellos llaman

**[0:01:53]** la divulgación selectiva, tú puedes demostrar que eres mayor de edad sin entregar ni un solo dato extra. Tu dispositivo genera una prueba matemática, una ZP, una CER knowledge proof, que lo que dice es este usuario cumple el requisito y lo transmite mediante NFC o Bluetooth. O si estamos

**[0:02:11]** en un PC activando una cadena de confianza a través de componentes del sistema que veremos con detalle un poco más adelante. Ni el portero, ni la web, ni el gobierno reciben en ese momento toda tu ficha completa. Pero entonces, ¿qué es realmente lo que se ha liberado este 15 de abril? han liberado lo que

**[0:02:27]** denominan la versión de verificación de edad lista para funciones o también apodada la Mini Wallet. No es una app final, es un esqueleto, un blueprint. Es decir, han liberado el código fuente y todas las especificaciones técnicas para que cualquier desarrollador, web o servicio de los Estados miembros pueda

**[0:02:46]** integrar esta identidad soberana en su software. Y cuando digo liberado es que todo el código se encuentra en GitHub. No es una app generalista para todo el territorio europeo. Es la versión simple para que cada estado miembro la copie, la integre y la adapte a su ecosistema. Según el calendario de la Comisión

**[0:03:03]** Europea, todos los países de la Unión deben ofrecer al menos una European Digital Identity Wallet, EUDI, a sus ciudadanos a finales de 2026. Han pasado de promesas políticas al repositorio de código compartido con la comunidad. Pero, ¿cómo quieren que esto funcione? Antes de pasar a este repositorio en una

**[0:03:21]** demo, vamos a ver cómo quieren que esto funcione de verdad. Un pequeño inciso. Si te interesa aprender del sistema operativo Linux para tu futuro profesional, ya seas estudiante o trabajes en ciberseguridad, seas desarrollador o administrador de sistemas, te dejo los enlaces a las comunidades por aquí abajo. Es muy fácil

**[0:03:37]** entrar y en ellas te ayudamos, compartimos experiencia, soluciones, novedades tech y, por supuesto, debatimos sobre temas tan interesantes como este. Pásate por allí y ahora continuamos. Te descargas la APK. Ojo, esta es la APK precompilada que ofrecen en las releases. Repito, no es la app final, es solo un ejemplo, un esqueleto.

**[0:03:57]** La instalas y verás un nuevo icono llamado Age Verification en tu terminal. Al abrirla por primera vez, lo primero que hace la app es educarte. Te explican que la app no va a guardar tu información personal, solo las pruebas criptográficas. Después toca aceptar los términos legales. Ojo, aquí veréis que

**[0:04:14]** son textos de relleno, son placeholders, no tienen un significado real porque, como os decía antes, esta es una versión de demostración y el texto final dependerá de la ley de cada país. Seguridad básica, creamos un pin de acceso y, por supuesto, nos da la opción de activar la biometría de nuestro

**[0:04:29]** terminal, ya sea reconocimiento facial o la huella dactilar. Esto es vital porque asegura que aunque pierdas el móvil, nadie puede usar tu identidad digital sin tu cara o tu dedo. Con la app configurada toca obtener nuestra testación de edad. En esta demo elegimos el servicio de identidad nacional IDP,

**[0:04:45]** que repito está simulado. Aquí es donde veremos el carácter de testeo de la herramienta. El sistema nos pregunta si queremos incluir al emisor de la lista de confianza y para la prueba nosotros mismos seleccionamos si somos mayores de 18 o no. En la vida real, evidentemente, este paso lo confirmaría el estado

**[0:05:02]** contra su base de datos, no nosotros mismos. Pero aquí somos nosotros los que estamos configurando el perfil para testear el flujo. Ya no valdrá eso de introducir los datos a mano y poner la edad que yo quiera para pasar el filtro. Una vez confirmado, se genera la atestación. La app nos permite revisarla

**[0:05:17]** y al darla a confirmar se transfiere de forma segura al almacenamiento interno protegido del móvil. El proceso termina en la pantalla principal de la wallet donde ya aparece nuestra tarjeta de mayor de edad. validada. Ahora imagina que quieres ver una película con restricción de mayoría de edad por

**[0:05:33]** internet. Entras en la web de cine y en lugar de rellenar un formulario o subir una foto de tu carnet, simplemente pulsas en verificar Comic Wallet. Aquí es donde ocurre ese apretón de manos. La web lanza un desafío. Aparece un código QR en la pantalla y al escanearlo con el

**[0:05:49]** móvil, ambos dispositivos se comunican. El PC le dice al móvil, "Necesito saber si este usuario tiene más de 18 años." El móvil comprueba la credencial que descargamos en el paso anterior y envía una prueba de conocimiento cero. Y fijaos en el resultado, la web de cine recibe un OK. Se desbloquea el contenido

**[0:06:06]** y todo el proceso ha tardado apenas segundos. Lo más importante, la web de cine sabe que eres adulto, pero sigue sin saber ni cómo te llamas o dónde vives. Si te estás preguntando, "Vale, ¿dónde está ese fichero, esos credenciales o la firma?" Lo veremos un poco más adelante, donde entenderemos

**[0:06:22]** todo este flujo, en este caso en un sistema operativo Linux. Linux por dos razones, es el objeto de mi canal y la segunda es que es visible. Podemos ver realmente cómo funcionan las tripas a diferencia de Microsoft o Mac. Si entramos en hverification.D vemos que la Unión Europea no se han dado con

**[0:06:37]** chiquitas. Fijaos que no lo llaman manual de usuario, lo llaman blueprint. Aquí nos explican que el sistema no es un bloque monolítico, sino que se divide en cuatro componentes clave que son modulares. El MOC issuer, ¿qué simula el estado, la app? que es nuestra wallet, nuestra cartera, el verifier, que es la

**[0:06:54]** web que nos está pidiendo la edad, y el trusted list, que es básicamente el registro oficial de quien tiene permiso para pedir datos y quién no. Este esquema nos muestra cómo el móvil y el PC se comunican para generar lo que llamamos divulgación selectiva. Fijaos en el flujo. El emisor firma tus datos

**[0:07:10]** una vez, pero cuando tú se los presentas a una web, la arquitectura asegura que solo se transfiere el atributo de mayor de edad. La web nunca llega a tocar tu identidad real, solo recibe una prueba matemática de que cumples el requisito. En la sección de setup han publicado los

**[0:07:24]** repositorios de GitHub para lanzar cada pieza del sistema. Tenemos desde las especificaciones técnicas hasta las aplicaciones nativas para Android e iOS que pueden ser usadas como test o expandidas para crear una aplicación real sobre ellas. Cualquier desarrollador o experto en seguridad puede auditar estas librerías, clonar este repositorio y entender exactamente

**[0:07:43]** cómo se procesan los datos. Aquí no hay cajas negras. La Unión Europea está publicando las herramientas y el código fuente para que cualquiera pueda realizar una auditoría sobre él. Antes vimos como un usuario accede a una web que pide una verificación de edad y el usuario con un móvil y un QR que

**[0:07:59]** presenta la web puede verificarlo. Pero, ¿alé interfaz? Para que esa transacción sea segura y legal según los estándares de la Unión Europea, necesitamos lo que llamamos un verifier backend. Y esto es precisamente lo que he desplegado en mi entorno local para hacer unas pruebas utilizando Docker y Cotlink. Como podéis

**[0:08:16]** ver en mi panel de configuración no solo estamos levantando un servidor, estamos definiendo políticas de identidad bajo el estándar Open ID 4V. Desde aquí configuramos qué atributos exactos vamos a solicitar. Al final, el sistema genera un desafío criptográfico, que es el que garantiza que los datos que viajan del

**[0:08:35]** móvil al cine o a la web de cine son veraces, están firmados por el estado y que son imposibles de falsificar. Y ahora voy a bajar un peldaño para analizar la seguridad de este diseño en Linux, un sistema operativo en el que nosotros como usuarios o administradores tenemos prácticamente el control

**[0:08:51]** absoluto y donde por ende tendríamos margen de maniobra para intentar engañar al sistema. ¿Cómo puede el sistema confiar en un verificado si el propio usuario tiene permiso para interceptar, modificar o inyectar código en cualquier proceso? Esto en otros sistemas está más restringido, como en Windows o en Mac,

**[0:09:08]** pero en Linux tenemos prácticamente el control absoluto de todo el sistema y todo el software. Pero lo primero, una cuestión, ¿podemos confiar en la buena fe del usuario? ¿Podemos confiar en un clic de sí, soy mayor de edad? ¿Podemos confiar en el sistema operativo? ¿En el software? Es evidente que no. Por eso,

**[0:09:24]** el diseño que han planteado desde la Unión Europea implica sacar al usuario de la ecuación para evitar cualquier tipo de menterijilla. Es así que un sistema de verificación automático de la edad necesita otro actor enteramente confiable que es el hardware de tu dispositivo. Y este hardware tiene que

**[0:09:41]** ser una pieza que sea difícilmente manipulable por el usuario. Es aquí donde entra en juego el módulo que te lo explico rapidísimo. El Trusted Platform Module es un microchip dedicado soldado directamente a la placa base de tu PC. Es como una caja fuerte con su propio procesador y memoria. Es

**[0:09:58]** totalmente independiente del resto del ordenador. Su único trabajo es gestionar y almacenar claves criptográficas y asegurarse de que el sistema no ha sido alterado. En Mac se llama Secure Enclave. Es una parte aislada de los procesadores Apple Silicon, M1, M2, etcétera, que gestiona el Touch ID y el

**[0:10:14]** Face ID. En móviles, en Android o en iPhone, se utiliza el T trusted execution environment ostrong box. Todos ellos siguen el mismo principio de caja negra. La clave privada se genera dentro del chip. Jamás, jamás sale de ahí. Cuando se pide una firma de una transacción, como en la

**[0:10:32]** web de cine que vimos antes, el sistema operativo lo manda al chip y este lo devuelve firmado desde el interior de su circuito. Además, si esto suena futurista, el chip tiene una protección física activada, tiene sensores de temperatura y de voltaje, entre otros, que le permite detectar si algo está

**[0:10:48]** intentando manipular o leer las señales electrónicas o eléctricas que manda. Si esto ocurre, el chip se autodestruye o en su defecto se bloquea de forma permanente. Pero todas estas tecnologías llevan décadas evolucionando. 2.0 es el estándar en PCs desde 2014 y como sabéis es obligatorio técnicamente desde Windows 11. En Apple desde el 5S tienen

**[0:11:10]** Secure Enclave y a día de hoy es prácticamente imposible encontrar un iPhone que no lo incorpore. Y los Mac con Apple Silicon M1, M2, M3, por supuesto, también lo llevan. Cualquier smartphone Android de los últimos 10 años tiene un TEE en torno de ejecución de confianza. Y en tecnología móvil

**[0:11:26]** existe también Extrong Box, el más moderno de todos. Solo los teléfonos de gama alta como los Google Pixel o los Samsung Galaxy más recientes llevan este chip extra dedicado que es el que pide la Unión Europea para el nivel de seguridad más alto. Ahora que conoces este elemento o este chip en función

**[0:11:44]** de su tecnología que es clave en este diseño, vamos a ver cómo funciona internamente todo este proceso. Existen dos flujos bien diferenciados. Uno es la configuración inicial o el onboarding y luego el flujo normal de verificación, la comprobación real de la mayoría de edad por el servicio. Este es el flujo

**[0:12:00]** de onboarding, el momento en el que creas tu identidad digital europea vinculándola a tu hardware de forma segura. Se divide en cuatro pasos críticos. Primero, la identificación. El ciudadano utiliza un método seguro como clave o su DNI electrónico en España para solicitar la emisión de su identidad ante el organismo oficial como

**[0:12:18]** la Fábrica Nacional de Moneda intimbre o FNMT. Segundo, la atestación remolta del hardware, así se llama. El emisor Isuer no confía ciegamente. Interroga el dispositivo para verificar que es seguro. El chip físico, el que hemos visto antes o el Secure Enclave, genera un certificado criptográfico que demuestra que es un hardware auténtico e

**[0:12:39]** inviolable, no un emulador controlado por un atacante, por ejemplo. Para ello utiliza una clave de fábrica quemada en el hardware del chip y un informe del estado actual del sistema que también verifica que no ha sido alterado. Este es el certificado de atestación. Tercero, las llaves. Una vez confirmada

**[0:12:56]** la seguridad del hardware, el chip genera un par de llaves o claves, una pública y una privada. Ojo a esto, la clave privada se genera y reside siempre dentro del chip, nunca sale de ahí. La clave pública se envía al emisor. Ambas claves tienen caducidad y están atadas

**[0:13:11]** al dispositivo. Si cambias de móvil o estas caducan, debes realizar el onboarding de nuevo. Si pierdes el móvil y lo notificas, se revocan en el emisor, el y ya no sirven. diferentes emisores con los que contactes, por ejemplo, la universidad para un título, eh tráfico, etcétera, harán que tu chip, o el

**[0:13:28]** equivalente generen otro par de claves distinto que se almacena en una parte no volátil del chip protegido por hardware. No se usa la misma clave privada para todo. Y el paso cuatro, finalmente, la entrega. El emisor toma tu atributo, lo firma criptográficamente y lo vincula matemáticamente a tu clave pública,

**[0:13:45]** entregando el resultado a tu dispositivo. El resultado ya tienes una identidad digital europea oficial que es físicamente tuya e imposible de clonar porque está ligada para siempre a tu hardware específico. Ahora que tenemos nuestra identidad creada, vamos a ver qué ocurre cuando intentamos entrar en un sitio que nos pide verificación de

**[0:14:03]** edad. No vamos a enviar una foto del DNI, sino que vamos a ir y venir entre el PC y el móvil empleando criptografía. Todo empieza cuando solicitas acceso a un contenido restringido desde el navegador web de tu PC. La web te lanza un desafío en forma de código QR basado

**[0:14:17]** en este estándar europeo Open ID 4V. Este QR le dice a tu móvil, "Necesito una prueba de que eres mayor de 18 años, pero no me digas ni cómo te llamas ni cuándo naciste." Escaneas el QR con tu EUD Wallet y autorizas la petición con tu huella o pin. En este momento, el

**[0:14:35]** chip de seguridad de tu móvil, el o secure Enclave equivalente, entra en acción. El chip firma el desafío con una clave privada que nunca sale del hardware, generando una prueba matemática ZKP. Esta prueba viaja al servidor que verifica que la firma es auténtica y emitida por el Estado. Una

**[0:14:51]** vez validada, el servidor le envía a tu PC un token de sesión. Típico toque de sesión cuando hacemos un login en una página web. Permite entrar en esta web. Y ahora vemos la parte de Linux del sistema operativo más a la derecha del todo. Aquí es donde Linux se pone serio.

**[0:15:06]** El navegador envía ese token de sesión a través del debus. de bus es el bus del sistema por el que circulan mensajes entre las aplicaciones que están corriendo actualmente en ese sistema operativo. Existe un portero llamado Pam, Lugabel Authentication Module. El trabajo de Pam es decidir si alguien

**[0:15:23]** puede entrar o no basándose en una serie de reglas que puedes cambiar sin tener que reformar todo el sistema operativo. El sistema verifica que el mensaje viene realmente de tu navegador y no de un proceso malicioso intentando suplantarte. Si el ADN del proceso coincide, Pam devuelve un success y la

**[0:15:40]** puerta se abre del todo y ya puedes disfrutar de esa película. Pero, ¿qué dice la comunidad con respecto a la seguridad de todo este diseño? ¿El código está en GitHub? ¿Es público y es auditable? ¿Se ha conseguido vulnerar? La respuesta es sí. Se han encontrado algunas vulnerabilidades reseñables que

**[0:15:55]** te voy a resumir rápidamente a continuación. La primera fue un bypass llamado Debush Reflector, que aprovechaba un módulo PAM vulnerable por confiar en mensajes de autorización sin verificar al emisor. Esto se resolvió con el parche 1.04. Salieron más amenazas basadas en el PID Spoofing. Los desarrolladores generaron un nuevo

**[0:16:13]** parche, un 1.1.2, añadiendo controles sobre la hora de inicio del proceso y el identificador universal de la sesión. Finalmente, para evitar la suplantación de dispositivos mediante emuladores durante ese onboarding que ya hemos visto como primer paso, las actualizaciones de enero de 2026 incluyeron la validación mediante APIs de atestación del hardware

**[0:16:34]** como Secure Enclave o Strongbox, que lo vimos en ese onboarding. Y ahora vamos al debate, a los puntos más calientes. Hoy en día la digitalización de las personas no pertenece a la Unión Europea, pertenece a Apple, a Google y a las grandes corporaciones. Este modelo que está impulsando la Comisión Europea

**[0:16:52]** es una apuesta por recuperar la soberanía digital, crear un ecosistema público donde el Estado y no una bigge valide quién eres y cómo accedes a tus derechos. Una bigtech busca beneficios económicos principalmente. La Unión Europea busca garantizar derechos y servicios. Las Victs te pueden banear por no cumplir sus términos de servicio.

**[0:17:12]** La Unión Europea en teoría, solo te puede revocar por orden judicial. Las bigch utilizan tus datos como perfiles comerciales. Las compañías privadas también son muchas veces poseedoras o propietarias del hardware y con el modelo de la Unión Europea vamos a seguir utilizando sus chips. Preferimos que el dueño de nuestra identidad sea

**[0:17:30]** alguien que busca nuestro dinero o alguien que busca nuestro cumplimiento. Luego, la brecha del hardware. Si para ser un ciudadano del sistema necesito tener un chip TPM2 o un iPhone con un Secure Enclave modernos, ¿qué pasa con aquellos que no pueden renovar sus dispositivos? Por un lado, sin hardware

**[0:17:46]** potente y más caro, tu identidad es replicable. Por otro, quien no pueda permitírselo pasa a ser una especie de ciudadano de segunda más vulnerable, obligado a colas físicas y procesos más lentos. Y un punto más, ¿qué pasa si la verificación de edad es solo el principio? Si esto funciona, que promete

**[0:18:04]** funcionar, ¿qué será lo siguiente? ¿Qué me dices del euro digital? Ya hemos visto cómo se podría llegar a confiar en esas firmas ciegas. Esto traerá pagos instantáneos sin comisiones a Visa, Mastercard y asegurando una total privacidad, ¿no? Pero el sistema sabrá qué compras, dónde y cuándo. Incluso podría programar el dinero para que solo

**[0:18:23]** lo gastes en determinadas circunstancias o en determinados productos o en determinados momentos. Wow. Y con respecto al control, si este sistema se adopta y empieza a ser un requisito obligatorio para ciertos trámites sociales y en el fondo vitales, no le estamos dando la palanca de revocación al estado. Si mañana quieren cortarte el

**[0:18:43]** grifo, solo tienen que pulsar un botón y estás fuera del sistema. No compras comida, no entras en el hospital, no sales del país y esto probablemente en todos los estados miembros de la Unión Europea. Está claro que la UE ha dado el primer paso en esta guerra por la

**[0:18:57]** digitalización ciudadana. ha diseñado un sistema Zero Trust en usuarios de carne y hueso, confiando solamente en el hardware criptográfico moderno de los dispositivos. Y no solo eso, ha liberado el código fuente y lo ha sometido al escrutinio público. ¿Qué pasa si ahora no, pero en un futuro, en unos años, se

**[0:19:13]** descubre una vulnerabilidad crítica en ese hardware de encriptación? ¿Quedarán todos los ciudadanos europeos expuestos? Por otro lado, si un servicio no cumple la ley de verificación de edad en la Unión Europea, ya no tiene la excusa de que no puede desarrollarlo o que resulta demasiado complicado. La Comisión

**[0:19:30]** Europea puede decirle lo siguiente: "Te he dado el código y los medios para hacerlo realidad. Impléntalo o la próxima vez la multa será de tanto." La Unión Europea ha empezado con la verificación de edad para proteger a los menores en internet, en el ciberespacio. Pero esto será la puerta que abra otras

**[0:19:46]** posibilidades. ¿Cuáles serán las que vengan después? ¿Y tú qué opinas? Porque este debate tiene muchas aristas. Me interesa saber la opinión que tenéis en comentarios. ¿Ves la solución o más bien ves la trampa? Si te ha gustado este viaje por la identidad digital en Europa, déjame un buen like y suscríbete

**[0:20:02]** para estar atento a los futuros análisis. Aquí termino. Espero que te haya gustado. Nos vemos en el siguiente vídeo.

