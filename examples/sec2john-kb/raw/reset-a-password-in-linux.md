---
type: raw-transcript
title: "Reset a password in Linux"
youtube_id: zVgcO7mmJOs
url: https://www.youtube.com/watch?v=zVgcO7mmJOs
slug: reset-a-password-in-linux
published: "2025-01-17"
duration: "5:06"
fetched_at: 2026-08-08
immutable: true
---

## Transcript

**[0:00:00]** te doy Tres formas para restablecer la contraseña olvidada en Linux como siempre de menos dificultad a mayor dificultad pongamos el ejemplo de que la contraseña perdida es la de root en tu sistema el usuario root no tiene contraseña bien Esto puede ser así ya que en sistemas Linux modernos como

**[0:00:14]** fedora devian ubuntu el usuario root viene deshabilitado por defecto esto es por diversas razones principalmente seguridad y delega toda la seguridad en el mecanismo o Comando sudo y Aquí vamos con la primera forma si Existe algún usuario que tenga permisos de sudo en el sistema Tan sencillo será utilizar su

**[0:00:31]** cuenta o pedir que la utilice para resetear o para cambiar la contraseña del Root Cómo averiguo si mi usuario actual tiene permisos de sudo comando groups si estoy en el grupo sudo Entonces lo tendré Y cómo averiguo qué usuarios del sistema tienen permisos de sudo buscamos en el archivo etc Group y

**[0:00:46]** miramos el grupo sudo comprobamos el listado de usuarios que hay ahí enumerado una vez verificado el usuario ejecutamos en una cel El Comando sudo pas W Root o la cuenta que queramos restablecer introducimos nuestra contraseña necesaria para sudo y después seguimos los pasos para restablecer la contraseña del usuario ojo puede haber

**[0:01:04]** restricciones establecidas en la configuración del sudoers sin embargo siempre o casi siempre un usuario sudoer va a poder copiarse el binario pas wd y llevárselo a un sitio donde pueda ejecutarlo o bien traérselo incluso de otro sistema operativo con lo cual es muy probable que un usuario con el

**[0:01:19]** permiso de sudo pueda efectuar esta acción en caso de que no tengamos ningún usuario disponible Con permiso de sudo entonces Nos pasamos al Plan B verificamos que nuestro gestor de arranque es Group cosa que que es bastante probable y Desde allí reiniciando primero expander remos una cell si utilizas otro gestor de arranque

**[0:01:35]** averigua Cómo expandir una cell desde el mismo o si no puedes pasar directamente al plan c vale para que esto funcione Se deben dar unos requisitos el primero es que Group sea tu gestor de arranque evidentemente dos que el acceso al menú de Group esté abierto hay veces que

**[0:01:49]** puede estar restringido también mediante contraseña Y por último y no menos importante es el acceso físico al sistema no vas a poder realizar este método a través de una cel remota tipo ssh con lo cual lo primero que hacemos Es reiniciar mediante acceso físico o desde la consola de nuestro usuario

**[0:02:05]** segundo paso dejar pulsado shift para Acceder al menú de Group pulsar la tecla e editar el menú de Group y buscamos la línea que comienza con Linux al final de esta línea agregar init = barbin barbash de esta forma cuatro guardamos presionando control x o f10 de la forma

**[0:02:23]** habitual suele ponerlo De todas formas debajo en el menú tras guardar y reiniciar se accede a una cell como esta aquí tenem Tenemos que montar en modo lectura y escritura la raíz del sistema se hace mediante este Comando Mount - or Mount rw barra y finalmente vemos que

**[0:02:38]** estamos logados como Root lo que realizamos es el comando pass wd y aquí restablecemos de nuevo la nueva contraseña que va a tener nuestro usuario root y con esto Lo tendríamos ahora bien y si ninguna de las anteriores opciones nos vale o nos ha dado algún problema tenemos el el

**[0:02:59]** plan c como veis necesitamos una cell pero para ello lo que vamos a utilizar es un l CD o bien un USB de otra distribución Linux da igual la que sea existen muchas para poder tener esa cell y hacer unos pasos muy parecidos a este último punto Qué requisitos son

**[0:03:13]** necesarios uno disponer de un LD o de un USB con esta distribución de Linux ligera tienes muchas y cualquiera vale necesitamos una que nos permita expandir una cell crear un disco o un pendrive de arranque de este estilo es también muy sencillo hay muchísima información en internet segundo seguimos necesitando

**[0:03:28]** acceso físico a la máquina y tercero acceso al avios para cambiar el orden de arranque Si fuera necesario CD USB antes que el disco duro principal Si fuera necesario cambiar el orden de arranque y hay una contraseña al la abios tendríamos un problema y los pasos son los siguientes reiniciamos con el medio

**[0:03:43]** añadido al sistema viene el pendrive o viene el CD se carga desde este USB o desde el CD esta distribución de Linux en memoria abrimos una cell ahora tenemos que identificar la partición del disco donde se encuentra el sistema Linux local sobre el que queremos recuperar la contraseña de root para eso

**[0:04:00]** ejecutamos un sudo fdk - l una vez encontrado la montamos en modo lectura o escritura primero creamos un directorio por ejemplo este y luego utilizamos El Comando ch Root para cambiar la raíz del sistema al directorio montado Esto indica que esta cell tendrá el contexto del sistema local no el sistema que no nos ha

**[0:04:29]** proporcionado el LCD en memoria sudo ch Root y el directorio que hemos montado si no tenemos problemas que no debería ejecutamos pass wd cambiamos la contraseña de root podemos hacer un exit de la consola hacemos un sudo un Mount mnt Root desmontamos la partición y hacemos un reboot esta vez ya para

**[0:04:50]** Acceder al sistema original Espero que esto te sirva de ayuda déjame un Like si te ha gustado el vídeo ya que a mí me ayuda bastante a seguir creando este tipo de contenido y suscríbete un saludo chao

