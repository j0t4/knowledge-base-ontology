---
type: raw-transcript
title: "Linux Boot Sequence - Linux Explained"
youtube_id: AyLZ5tpKQfs
url: https://www.youtube.com/watch?v=AyLZ5tpKQfs
slug: linux-boot-sequence-linux-explained
published: "2025-03-13"
duration: "4:50"
fetched_at: 2026-08-08
immutable: true
---

## Transcript

**[0:00:00]** secuencia de inicio de Linux explicada Qué pasa chaval Qué te cuentas qué pasa Necesito conocer la secuencia de arranque del sistema desde que se pulsa el botón de encendido hasta que se ve la pantalla del login y he pensado quién mejor que me lo pueda explicar que Group qué rebose de energía Qué ganas de

**[0:00:17]** aprender Y absorber conocimiento me recuerdas a mí cuando tenía tu edad allá por 1995 todo era nuevo todo me llamaba la atención quería ser bueno en mi trabajo eficiente ahora te dirá que aprovechas la juventud que todo se acaba Acha la juventud hijo por desgracia todo eso se te irá pasando config pintan oros

**[0:00:35]** has tirado copas Ah venga grub Explícamelo bueno venga va poco me apetece pero lo haré por ti que eres un buen chico botón de encendido píos uefi carga del gestor de arranque carga del kernel carga del sistema operativo login fin hombre hasta ahí llegaba yo elabora un poco la respuesta si no te importa

**[0:00:56]** hay más gente que quiere conocer los detalles están mirando ahora no me apetece chico ven en otro momento que estoy ocupado este crucero Imperial es impresionante por dentro Bueno pues vamos por las malas botonazo que te crió no reinicies así chico se ha vuelto loco me voy a llevar otro Chispazo

**[0:01:18]** gratuito en el culo y puedo estar todo el día dándole al botoncito si nadie me explica la secuencia de arranque como se merece vale vale sea la madre que me A ver primero botón de encendido entendemos el PC el control lo tiene el firmware preinstalado de la placa base

**[0:01:33]** la bios bios o wefi depende de la placa madre bios es el mecanismo más antiguo de la edad de Group más o menos no entraré en sus diferencias solo diré que ambos tienen la misma función de chequeo de Hardware que es justo lo que está pasando ahora estamos en el post Power

**[0:01:49]** on self test si faltara algo importante como la cpu o la ram se pondría a pitar como un loco pero tú qué es tonto qué te pasa siguiente paso el firware Busca el gestor de arranque o sea yo resido en el disco duro este sistema tiene bios Así

**[0:02:09]** que se revisa el mbr master Boot record correcto que apunta al sector de la partición activa donde está mi código y lo ejecuta de hecho está a punto de tocarte ay madre Llevo años haciendo esto y a pesar de todo cuando llega el momento siempre me pongo nervioso ahí

**[0:02:23]** viene ahí viene ahora Grove está cargado memoria permite seleccionar al usuario el kernel deseado el kernel se descomprime y se carga en memoria y justo después me cargan a mí init Rd y al ramis soy un sistema de ficheros Temporal y soy montado como un directorio raíz desde el que se pueden

**[0:02:44]** correr programas cargar un número mínimo de drivers precompiled del kernel el kernel empieza a tener el control porque va teniendo lo que necesita un espacio raíz donde vivir Y a partir de aquí hay dos tipos de inicio el tradicional V init lee la configuración de etc init Tab y ejecuta

**[0:03:03]** sbin bar init con el pid 1 primer proceso del sistema luego se secuencian los directorios de etc barc los Run levels que contienen enlaces a los scripts de inicio de etc init d un directorio por servicio por ejemplo ssh ftp y se ejecuta el Run Level deseado por ejemplo el 5 es entorno gráfico

**[0:03:24]** ahora bien la otra opción los sistemas Linux modernos utilizan System d que es nuestro caso Exacto bro Qué pasa user System d Qué pasa Group sienta tu viejo culo en la silla que ya me ocupo yo de todo todo tuyo Ay soy System d el manager de servicios y a diferencia de SV yo inicio

**[0:03:43]** todos los servicios en paralelo y así no nos entran ganas de dormir mientras se inicia el sistema operativo así como para sisv existen Run levels mi equivalente son los targets siempre inicio primero el default target que por enlace simbólico lleva al verdadero Target como nuestro caso el entorno gráfico graphical punto Target

**[0:04:02]** equivalente al Run Level 5 de sisv estos son todas las unidades que cargo para el target deseado puedes ver la cadena de targets cargados con el tiempo que ha llevado buf eres un servicio bien potente lo sé y lo mejor es que puedes configurarme de muchas maneras tienes

**[0:04:17]** toda una switch de comandos entre ellos System ctl que te permitirán ver y configurar todo lo que desees manejar servicios pararlos arrancarlos esto merece investigación a fondo Pásate un día por etc y hablamos y una vez que está todo cargadito llegamos a la esperada pantalla de login donde

**[0:04:33]** Esperamos que tus deditos ingresen el sistema como usuario humano muy bien Voy a ello pero no mires Eh no no si no he visto nada

