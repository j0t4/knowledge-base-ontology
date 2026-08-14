---
type: raw-transcript
title: "Linux Links. Most people get confused by this (you won't)"
youtube_id: Fe2I22mv1cE
url: https://www.youtube.com/watch?v=Fe2I22mv1cE
slug: linux-links-most-people-get-confused-by-this-you-wont
published: "2026-07-28"
duration: "12:27"
fetched_at: 2026-08-07
immutable: true
---

## Transcript

**[0:00:00]** Alguna vez todos hemos usado el comando ln- S, lo hemos copiado de internet, lo hemos pegado y no nos hemos parado a pensar qué está pasando por debajo en el sistema de archivos. Y el día que el enlace se rompe o la ruta relativa falla, pues tenemos un problema. Hoy vas

**[0:00:13]** a entender la diferencia entre hard links y soft links, desde la base hasta el uso práctico habitual. Veremos varios casos de uso en acción desde la terminal. Los enlaces son ese tipo de fichero Linux infravalorado con el que la mayoría se lía, pero tú no. Antes de crear cualquier enlace, necesitamos

**[0:00:28]** entender un concepto clave, el inodo o iode o nodo índice. En Linux, el nombre del fichero no es más que una etiqueta vinculada al número del INODo, que es donde realmente residen los metadatos y la ubicación de sus datos en disco. Cuando creamos un fichero como este, vemos sus características, vemos que el

**[0:00:45]** nombre solamente es una etiqueta accesible para el usuario. Simple y ya no es el identificador por el que un usuario humano reconoce este fichero. Y el inodo o el nodo I es el identificador único de la estructura de datos en el sistema de archivos. Es único dentro de

**[0:01:00]** un sistema de archivos o particón. Si tienes dos discos duros, Debsda1 o debsda 2, ambos podrían tener este mismo número asignado a un fichero. Simple y llano es el identificador para que el sistema de ficheros lo use como una referencia. Como veis, el inodo contiene todos los metadatos, el tamaño, el tipo

**[0:01:19]** de archivo, propietario, grupo y el número de enlaces duros. y las marcas de tiempos de acceso, modificación y cambio. Y aunque no aparezca aquí, el inodo conoce los bloques de espacio físico del disco donde está almacenada la información de este fichero. Entonces, dependiendo del tipo de enlace que elijas, estarás apuntando

**[0:01:36]** directamente a la estructura de datos o simplemente a la etiqueta. Un hardlink o un enlace duro es la forma más directa de crear un enlace. Se utiliza el comando ln, el nombre del archivo original y el nuevo enlace. Lo vamos a llamar enlace. y vemos que me lo ha

**[0:01:50]** creado. Si hacemos un ls - i, comprobamos que tienen la misma identidad, es decir, el mismo número de i nodo. Si hacemos un ls - l, veremos que el número de enlaces es dos, es decir, significa que hay dos nombres, dos etiquetas apuntando a este mismo inodo o a este mismo fichero. Ahora, si

**[0:02:08]** yo modifico el contenido desde cualquiera de los dos ficheros, por ejemplo, desde este, veis que el cambio se refleja en ambos. tenemos 29 bytes. Si vuelvo a hacer esto, ha incrementado a 34 en ambos. Lo mismo pasaría si lo hago directamente sobre mi fichero. Ahí lo vemos incrementar. Y por último, son

**[0:02:24]** totalmente independientes al borrado. Es decir, que si elimino uno, el otro permanece. Los datos no se borran, no se eliminan del todo mientras tenga enlaces duros apuntando al fichero. Cuando los enlaces duros llegan a cero, entonces sí el contenido se pierde. Hacemos un RM de enlace y vemos que se ha actualizado,

**[0:02:42]** pero nuestro fichero sigue siendo alcanzable. Ahí lo vemos. Los soft links o enlaces simbólicos son distintos. Son archivos especiales cuyo contenido es simplemente una ruta hacia otro archivo o carpeta. Es el típico shortcut o el atajo a un fichero tal como lo representa Windows. El comando es ln

**[0:03:00]** menos S de simbólico y le indicamos la ruta al destino. En este caso va a ser mi fichero y el enlace se va a llamar SimLink. Ahí está. Incluso nuestro entorno gráfico nos lo representa con ese simbolito de flecha. Si hacemos un ls- vemos que el número del ínodo es

**[0:03:14]** diferente. Otra diferencia es que los enlaces simbólicos sí que pueden cruzar, digamos, barreras de dispositivo. Es decir, podríamos apuntar a un fichero o a una carpeta en otro disco distinto, no como los hardlinks que tienen que estar en el mismo sistema de ficheros, pero tienen un peligro. Como contienen

**[0:03:29]** interiormente una ruta, un fichero real, podemos perder esa ruta si manipulamos el enlace o el destino de alguna manera. ¿Vale? Pero, ¿cuándo se utiliza cada uno en el día a día? Vamos a ver algunos casos habituales. Un caso práctico interesante es la gestión de versiones de un programa. Imaginemos que tenemos

**[0:03:45]** este directorio Ecalc en el que tenemos dos app dos programas autocenidos que son uno versión superior de la del otro. Podríamos tener previamente un enlace simbólico a la versión anterior, ¿verdad? Lo llame calculadora. Ahí lo crearía. Si yo quiero utilizar la calculadora, pues utilizaría la estructura punto barracalculadora y me

**[0:04:04]** abriría la aplicación, ¿vale? una calculadora sencilla. ¿Qué pasa? El día de mañana actualizan. Me descargo la nueva versión que está actualizada y en lugar de actualizar pues el nombre de la aplicación o de la app image, lo que hago es actualizar el enlace. Eso lo hacemos con ln - SF. Forzándolo

**[0:04:22]** apuntamos al nuevo destino, que va a ser la versión 6, y el enlace lo dejamos como está. Y ahora vemos, si hacemos un file al enlace, vemos que está apuntando a la versión 613. La última podríamos eliminar incluso la anterior. Esto nos da la ventaja de que si hay más de un elemento apuntando a

**[0:04:41]** este programa, no solamente este enlace que yo he creado desde aquí, imaginemos que tenemos un enlace en otra carpeta o desde el escritorio, solamente tendríamos que cambiar el apuntador una sola vez. Otra aplicación es si tenemos atajos a directorios muy profundos de nuestro sistema o de un disco externo.

**[0:04:56]** Si tienes una carpeta muy oculta en una jerarquía, como es mi caso, en este caso tengo un dispositivo externo, un disco duro montado y lo que hago es crear un enlace directo, por ejemplo, la carpeta de este vídeo que estamos haciendo ahora mismo. Si yo creo esto, pues tendríamos

**[0:05:09]** el Last YouTube Vídeo, que es este, y nos apunta directamente al enlace. Yo podría hacer un open y me lo abriría aquí. Dentro de tu sistema Linux, los mantenedores o los creadores de librerías los utilizan para mantener versiones en ubicaciones fijas sin duplicar archivos pesados. Por ejemplo, si hacemos un ls de User Bein Python,

**[0:05:30]** buscando todo lo que exista de Python en User Bing, pues fijaros, vemos que hay varios enlaces simbólicos. Por cierto, el guion es archivo regular y la L es de link, así que así se puede detectar también el tipo dentro del comando LS. Entonces, cuando nosotros teclamos Python 3 en la terminal, no estamos

**[0:05:47]** ejecutando el binario con ese nombre. Estamos ejecutando un softlink que apunta a Python 3.10. Este de aquí, a través de la variable path nos lo va a detectar y está ejecutando este. El día de mañana sale la versión 312 de Python. Cuando actualicemos nuestra librería se va a actualizar también este enlace

**[0:06:03]** apuntando a Python 312 en lugar de la 3.10. Y otra ventaja de los hard links, que apenas los hemos comentado, es que ahorran espacio. Por ejemplo, en esta carpeta vamos a crear un fichero muy sencillo que sea de 100 M, ¿de acuerdo? Una especie de vídeo pesado pun mp4 que

**[0:06:20]** no existe realmente, es simplemente un contenedor de 100 meg. Si hacemos un enlace duro, link a vídeo pesado MP4, lo llamamos enlace vídeo, aquí mismo, pues veis que me ha creado dos ficheros, ¿no? Y parece que los dos pesan 100 meg. Claro, si sumamos diríamos, pues esto pesa 104 + 104, 208 meg, pero vemos que

**[0:06:40]** tienen el mismo inodo, con lo cual son un enlace duro al mismo fichero. Si sumamos la cantidad de espacio que se ocupa en este directorio con estos dos ficheros, nos sale que es 101, no 200. ¿De acuerdo? Esto es porque el hardlink está apuntando al inodo, no directamente

**[0:06:54]** ha duplicado los datos. Hay cuatro detalles que debes tener siempre en cuenta para dominar bien este concepto. Cuando creamos un enlace simbólico a algo que no existe, por ejemplo, utilizando rutas relativas a algo que no existe, ese enlace va a hacer roto. Ahí lo vemos. De hecho, nos lo está

**[0:07:11]** indicando en rojo el terminal para indicar que el enlace está roto. Ahora, yo puedo crear un enlace con una ruta relativa, es decir, desde la posición en la que estoy link es mi fichero. Lo voy a llamar broken link. Vemos que actualmente está apuntando a una ruta válida, pero si lo movemos, vamos a

**[0:07:28]** moverlo al directorio inmediatamente inferior a este Ecalk, hacemos un LS- L de Ecalk Broken Link, vemos que efectivamente está roto. Aquí estaba funcionando correctamente porque la ruta relativa se resolvía bien, pero cuando lo movemos a otro sitio, por ejemplo, a este directorio, pues estamos viendo que ya está roto, es decir, esto no va a

**[0:07:45]** funcionar. Entonces, regla de oro, cuando el enlace vaya a estar en una carpeta distinta a la tuya, usamos rutas absolutas, es decir, desde la raíz del sistema. Con la navegación entre directorios, CD, por ejemplo, vamos a crear aquí una carpeta llamada carpeta real. Vamos a crear un enlace simbólico

**[0:08:00]** a esta carpeta real que se llame enlace directorio. Ahora hacemos un CD a través de este enlace de enlace directorio. Si utilizamos PWD para conocer la ruta en la que estamos ahora mismo dentro del terminal, nos devuelve TMP Links enlace directorio. Es el comportamiento lógico por defecto de PD. Ahora, si hacemos

**[0:08:18]** PWD- P de físico, me está devolviendo el directorio físico real, no el proveniente del enlace. Nuestra terminal va a ir almacenando la ruta por la que vamos navegando siempre de modo lógico, salvo que le indiquemos lo contrario. Esto se traduce en lo siguiente. Si hacemos un CD a nuestra carpeta base y

**[0:08:35]** desde aquí le hacemos un CD - P de físico de nuevo a enlace directorio, es decir, hacemos un CD a través del enlace, pero con el operando - P. Veis que ya me lo está mostrando. Aquí estoy siendo indicado que la carpeta real o la carpeta física es el camino que he

**[0:08:50]** seguido hasta aquí. Es decir, con la opción - P forzamos a CD a resolver cualquier enlace que haya de por medio. Cuando copiamos ficheros con CP, imaginaros que creamos ese fichero tmpinks original.txt y creamos un enlace simbólico a ese fichero llamado enlace.txt. Ahora realizamos una copia y lo llamamos copiade punttxt. ¿Qué es lo

**[0:09:13]** que habrá hecho? ¿Habrá copiado el enlace o habrá copiado a lo que apunta el enlace? Vemos que los ínodos son distintos, original txt y la copia. Es decir, lo que ha hecho es seguir el enlace para copiar el destino. Pero, ¿qué pasa si queremos copiar enlaces? Lo que tenemos que hacer es utilizar otro

**[0:09:28]** parámetro del comando CP. Y ahora sí vemos que copia enlace txt enlace, es un link al original.txt. Otro caso es con el cambio de permisos o propietarios. Imaginaros que creamos este fichero documento.txt. Creamos un enlace simbólico que se llame enlaced.txt. Si hacemos un cambio al usuario root de

**[0:09:48]** este fichero, está afectando al archivo real. Es un caso similar a CP. Sin embargo, el enlace simbólico sigue perteneciendo al usuario original. Aquí lo vemos. De nuevo, si lo que queremos es cambiar los permisos del enlace, no del destino, tenemos que indicárselo de forma explícita a ch con un h. Y ahí sí

**[0:10:06]** lo vemos. Vemos que acaba de cambiar. Y lo mismo con rm, eliminar. Si hacemos un RM del enlace, me va a eliminar el enlace o el fichero apuntado por el enlace. Pues en este caso vemos que se ha eliminado el enlace. Si lo que queremos es eliminar el documento o el

**[0:10:20]** fichero apuntado por el enlace, no hay una forma fácil. RM. Tenemos que resolver primero el enlace y eso me lleva al siguiente punto. Hacemos un read link menos f para que me lo devuelva en ruta absoluta de, por ejemplo, enlace doc txt que es nuestro enlace. ¿De acuerdo? Y ahí veis que me

**[0:10:37]** lo ha resuelto. Utilizamos el comando read link para resolver el enlace. Entonces, si quisiéramos eliminarlo, utilizaríamos RM, usaríamos una sustitución de comandos, haríamos, veis que hemos eliminado el fichero original. Podemos utilizar Real Path. Imaginaros que un enlace apunta un enlace a otro enlace. Con Real Path vamos a obtener el

**[0:10:55]** destino final de toda la cadena resuelta. Vemos que enlace uno apunta a enlace dos y enlace dos a fichero final. Si utiliza un real path de enlace uno, me tiene que resolver toda la cadena. Y ahí la vemos. El sistema operativo está ignorando completamente estos permisos en los enlaces simbólicos. Lo que

**[0:11:12]** realmente tiene en cuenta tu Linux no son los permisos del enlace simbólico, es los permisos del directorio en el que se encuentra el fichero destino y los permisos que tiene el fichero destino. Así que esto no es indicativo de permisos del fichero final. Y ahora un resumen en esta tabla comparativa. ¿A

**[0:11:27]** qué apunta un hard link? Al inodo o a los datos reales. ¿A qué apunta el soft link? a la ruta o nombre del archivo. Número del nodo es idéntico al original en los enlaces duros. En los enlaces SIM link es nuevo o es diferente. Los hardlinks no soportan directorios como

**[0:11:43]** destino. Sin embargo, los soft links sí. Los hardlinks no nos permiten enlazar a ficheros de otros discos o otras particiones. Sin embargo, los soft links sí. Y con los hardlinks, si borras el original, el archivo sigue accesible. En el soft link, si borras el original, el enlace se rompe. Tenemos un Broken link

**[0:12:01]** o un Danglin link. En resumen, si necesitas un nombre secundario para un archivo en el mismo disco que resista el borrado del original, utiliza un hardlink. Si necesitas un atajo a una carpeta, a otro disco, a una ruta flexible, utiliza un Soft Link. Espero que te haya ayudado. Déjame un like y

**[0:12:15]** suscríbete para estar al tanto de más vídeos de ayuda técnica como este y vente por las comunidades. Te echamos una mano con los problemas y dudas sobre Linux que puedas tener. Un saludo, cuidaros. Nos vemos en el próximo vídeo.

