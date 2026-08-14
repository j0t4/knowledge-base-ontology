---
type: raw-transcript
title: "Understand the CHROOT Command Once and For All"
youtube_id: GbbzllDqTQ4
url: https://www.youtube.com/watch?v=GbbzllDqTQ4
slug: understand-the-chroot-command-once-and-for-all
published: "2026-03-12"
duration: "7:40"
fetched_at: 2026-08-07
immutable: true
---

## Transcript

**[0:00:00]** En pocos minutos vas a aprender lo que es el comando ch root en el mundo Linux y por qué se utiliza desde la terminal cuando queremos conseguir algo eminentemente técnico. Instalar Arch Linux, recuperar la contraseña de root de un sistema, arreglar el arranque. Todas ellas tienen algo en común, un

**[0:00:15]** ritual, el ritual de CH root. Puede que hayas llegado a CH root por una emergencia o porque estés instalando una distribución que lo requiere. Pero, ¿qué es CH root realmente? Chi root viene de change root, cambiar la raíz. Es como si le dijeras a tu ordenador, "A partir de

**[0:00:32]** ahora, olvídate de que tu disco principal existe. Tu nuevo universo es esta carpeta." Entonces, ¿podemos hacer ch root a un directorio, nos falla porque está buscando binas? Si nos fijamos en la ayuda de ch root, la forma de utilizarlo es ch root opciones, el directorio raíz, en nuestro caso

**[0:00:51]** anterior era escritorio y una orden. Y aquí abajo dice que si no se proporciona ninguna orden, se ejecuta dólar cell men- i por defecto bin- o en nuestro caso si hacemos un dólar sell pues binas. Por eso nos dice que no está encontrando binas. Entonces nos copiamos Binbass de nuestro sistema a dentro de

**[0:01:12]** escritorio, ¿no? Vale, ahí lo tendríamos. Y ahora volvemos a hacer el ch root y ahora nos da un permiso denegado. ¿Por qué? Tener en cuenta que esto se está ejecutando en escritorio BINBass, BIMBass o la cell como tal, no es un fichero ejecutable completamente individual que no necesite nada más.

**[0:01:40]** Si hacemos esto, vemos que requiere de otras librerías, librerías que además están ubicadas en el sistema operativo, con lo cual le faltan y por eso no funciona. Si nos copiáramos esto a dentro de escritorio en sus localizaciones correctas, Binbass podría llegar a ejecutarse. Pero una carpeta vacía es un lugar solitario y muerto.

**[0:01:59]** ¿Qué íbamos a hacer ahí? Poca cosa. Esto cobra sentido hacerlo en otro sistema que esté creado. Por ejemplo, otro Linux que tengamos instalado en otra partición del disco. Vamos a montar la partición SDA3 en un directorio arbitrario creado por nosotros mismos porque sé que aquí hay un Arch Linux instalado que es

**[0:02:16]** funcional. Vamos a crear el directorio MNT Arch y aquí vamos a hacer un mount de SDA3 a MNT Arch. Vale, ahí está montado. Si hacemos un LS de MNT Arch, pues estamos viendo los directorios principales de un sistema Linux, ¿verdad? Bin boot, dev, fet, home. Si yo quisiera correr comandos como si

**[0:02:38]** estuviera dentro de este arch, no podría así sin más. Es decir, puedo hacer algunas operaciones con archivos o con ficheros. No podría crear o eliminar ficheros a nivel de sistema de ficheros, pero no puedo ejecutar algo que actúe dentro de este sistema operativo así por las buenas, porque sigo estando en

**[0:02:54]** Devian. No podría, por ejemplo, hacer una actualización de paquetes con Pac-Man o ejecutar cualquier otro proceso de ese sistema. Si yo quisiera hacer eso, tengo que teleportarme dentro, es decir, tengo que llevarme una cell a la raíz de este sistema. En resumidas cuentas, tengo que hacer un ch

**[0:03:08]** root. Podemos hacerlo así directamente. C root mnt arch. No hace falta que le especifique el tipo de cell porque me lo va a hacer por defecto. Será biná si estamos correctamente de acuerdo con ello. ¿De acuerdo? Y ahí veis que me ha llevado a otro tipo de cell. Vale, ahora mismo sí

**[0:03:26]** que estoy en arch como tal dentro de una cell dentro de arch. Cualquier cosa que yo ejecute aquí pues va a tener efecto en el sistema Arch, no de que es el original. Y aquí es verdad que nos está poniendo root porque hemos entrado con el usuario root dentro de este sistema y

**[0:03:40]** nos está poniendo este host devian que ha quedado aquí por una instalación previa. No debería ser, debería poner arch similar para no confundir. Podemos ratificar que estamos en Arch haciendo un cut de TC os release. Vemos que es un Arch Linux y además si hacemos un ls de

**[0:03:56]** boot, pues estamos viendo pues los típicos ficheros de Arch, ¿no? VM Linux Linux y Init RAM FS Linux IMG. Vale, si fueran de Devian, llevarían toda la coletilla de Devian normalmente. Pero si, por ejemplo, ejecuto el SBLK para ver el mapa de dispositivos de bloques, ya me está dando un error. No se ha

**[0:04:13]** podido acceder al directorio del sistema de ficheros aquí porque no existe el fichero el directorio. ¿Qué me está queriendo decir? Que este directorio SIS, un directorio importante del sistema, no contiene nada. No puedo actuar, es decir, no he hecho el ritual completo. Y esto es porque hemos entrado

**[0:04:30]** al sistema sin más. Es necesario llevarse algunos directorios importantes de nuestro sistema Devian a Arch para que cuando hagamos el CH root podamos utilizar comandos dentro sin que haya carencias o falten cosas. ¿Qué tenemos que hacer? Nos volvemos a Devian. Mediante bindings. Me tengo que llevar los siguientes directorios. Deb, porque

**[0:04:48]** es el lugar donde están los dispositivos mapeados. Dispositivos físicos tipo discos y USBs. Mount B o menos Mind D. el directorio dev en Devian a MNT Arch dev también devpt PTS devpt PTS es el directorio donde están nuestras sedoterminales. Al utilizar la opción menos bine de mount, lo que estamos

**[0:05:12]** haciendo es compartir ambos directorios entre ambas distribuciones, en este caso entre Devian y Arch, ¿vale? Y aquí estamos compartiendo las pseudoterminales o las PTIs, de forma que la misma sesión puede estar en un sitio y en otro. También lo hacemos con el directorio proc, es donde están los

**[0:05:26]** procesos del sistema corriendo. Así sabemos qué programas están vivos ahora mismo. El directorio SIS, otro directorio importante del sistema en el que está la información del hardware y del kernel. Y también nos llevamos RAN, otro directorio que nos da la información de cómo se ha arrancado el sistema generalmente o los datos de

**[0:05:44]** ejecución temporal, ¿vale? Y ahí tendríamos todos los bindings montados. El siguiente paso será hacer un ch root. Sin embargo, esto se puede hacer en un one liner de la siguiente forma. En lugar de ir uno a uno, hacemos lo siguiente. For y in va a tomar todos esos valores que son los directorios

**[0:05:59]** previos. Hacemos un mount menos bind de dol directorio envian a/mnt arch y conamos dói por detrás en arch. Perdón, se me ha olvidado el do y además no lo he terminado. Dan, ¿vale? Y ahí los montaría en un oneeliner. es lo mismo. Y ahora sí hacemos un ch root a

**[0:06:22]** arch y estamos en el sistema. Sin embargo, ahora si hacemos un LS betek efectivamente funciona gracias a eso. Y ahora que estoy en mi sistema Arch, como si estuviera en una cel de mi sistema Arch, hago lo que venía a hacer, a reparar un gestor de arranque, vengo a

**[0:06:37]** ejecutar una descarga de paquetes, a actualizar el sistema, hacer un backup, lo que tenga que hacer aquí, lo arreglo, termino y cuando termino, sencillo, hacemos un exit para salir de la jaula y no se nos olvide hacer un un mount men r recursivamente del directorio que hemos utilizado para montar arch. Así lo que

**[0:06:55]** hacemos es desligar todos los montajes que hicimos en el paso previo. Está ocupado. Creo que con menos F podemoszarlo. Vamos a probar con un menos L. Vale, ahí sí. Y vo. Y ahora si quieres ver el ritual en acción con algo muy real, te dejo estos vídeos y el minuto donde se

**[0:07:14]** ha estado utilizando. Uno para instalar Arch. Se utiliza Arch Root, no ch root. Este primero lo que hace es quitarnos la parte de los bindings, lo hace todo en uno. Otro caso por aquí para reinstalar el gestor de arranque group es de un distro en memoria. Y este otro caso para

**[0:07:28]** recuperar una contraseña de root perdida. Si te ha gustado el vídeo, dale like y suscríbete. Necesito tu apoyo para seguir creando contenido técnico de este estilo. Te veo en el siguiente.

