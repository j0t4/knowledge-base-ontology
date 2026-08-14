---
type: raw-transcript
title: "Directorio /proc - Linux Explained"
youtube_id: oFg_1FFA3-M
url: https://www.youtube.com/watch?v=oFg_1FFA3-M
slug: directorio-proc-linux-explained
published: "2025-03-08"
duration: "7:10"
fetched_at: 2026-08-08
immutable: true
---

## Transcript

**[0:00:00]** directorio Proc de Linux explicado Eh ya empezamos con cositas todo el mundo tranquilo entendido no quiero ni caídas ni amenazas ni sorpresas soy un usuario del sistema y vengo a entender el motivo de este directorio nada más [Música] entrar en mis dominios con semejante insolencia y apuntando con un

**[0:00:34]** arma mucho gusto No vas a bajar es quién eres criatura Y qué haces aquí Oh un usuario del sistema no me apuntes por favor soy un simple morador de este directorio Haré todo lo que me pidas eso es y ahora Respóndeme quién eres Y qué haces nadie amenaza en mi propio

**[0:00:55]** directorio ni siquiera tú usuario del sistema bar Proc el sistema de ficheros dominado por mi Proc fs tu poder aquí es muy limitado vale creo que no hemos empezado con buen pie estoy recorriendo los directorios del sistema para aprender todo lo posible de ellos hoy Quiero aprender de este por eso señor

**[0:01:16]** Proc fs estaría muy complacido si usted pudiera ilustrarme por favor Este es un directorio virtual que expone información sobre procesos y otros recursos del kernel para aplicaciones y gente como tú sin embargo user con la entrada fuera del lugar que has hecho y lo ofendido que me siento no

**[0:01:34]** me queda más remedio que desarmarte y transformarte en un fichero de pocos kilb que dejaremos por algún Rincón de la sala olvidado para siempre qué me dices Estoy de broma se te ha quedado cara de Hasta aquí Hemos llegado tío Entonces no me vas a convertir en fichero vamos ni siquiera podría hacerlo

**[0:01:56]** No hay motivo para serte es Cortés ven pasa por aquí eres tema de ficheros virtual con lo cual resides en memoria y Los ficheros y directorios son un mapeo de objetos que se encuentran en el kernel de modo que yo y otros procesos del espacio de usuario podemos consultar

**[0:02:09]** de la forma convencional muy bien veo que conoces la teoría dónde la aprendiste mejor no preguntes Proc puedo llamarte Proc verdad tú eres hombre o mujer soy un sistema de ficheros no poseo un género definido Qué sistema de ficheros tendría un género Si yo te contara he tenido otras experiencias

**[0:02:26]** anteriores eres un proceso un tanto extraño diría yo toma cógete un café que vamos al dío aquí hay dos grandes grupos el primero procesos corriendo actualmente en el kernel todos los procesos actualmente corriendo tienen un directorio aquí cuyo nombre es el ID del proceso pid cada directorio tiene la

**[0:02:44]** misma estructura con mucha información del proceso atento que se viene los más importantes att provea información para módulos de seguridad se creó originalmente para dar soporte a c Linux pero contiene información válida para cualquier módulo c Group control Group al que pertenece el proceso Group es una agrupación virtual que hace el kernel de

**[0:03:02]** los procesos sobre los que limita los recursos cmd Line la línea completa del Comando que desencadenó el proceso con sus argumentos cw SIM link al directorio de trabajo actual del proceso en byon el entorno original que fue creado cuando se ejecutó el proceso exe SIM link conteniendo la ruta del Comando

**[0:03:19]** ejecutado fd subdirectorio con enlaces simbólicos a los descriptores del fichero o sockets que actualmente tiene abierto es el proceso Maps archivo conteniendo las zonas de memoria actualmente mapeadas y sus permisos de acceso mem permite el acceso a las páginas de memoria empleadas por el proceso rot no te equivoques link al

**[0:03:35]** directorio raíz de este proceso task directorio cuyos subdirectorios son hilos del proceso Maps archivo que contiene las regiones de memoria actualmente mapeadas por el proceso stat información de estado del proceso usado por el comando PS que te sonará estatus mucha más información de estado en formato legible por humanos te resultará

**[0:03:54]** de lo más interesante porque constituye un resumen de muchos datos vistos hasta ahora un resumen perfecto segundo grupo información útil del carnel Dale caña a tope user Cuántos de esos te has tomado un par Pero sigue por favor no quería interrumpir en la raíz del directorio Proc tenemos Los sintes ficheros que

**[0:04:12]** pueden resultar de utilidad algunos pueden existir o no depende del sistema Linux y de los módulos activados en el kern apm versión de control de energía e información de batería bus subdirectorio con los buses instalados tarjetas PC macía o pci cmd Line ese ya le vimos antes no pero a qu se refiere a los

**[0:04:29]** argumentos pas ados al kernel al inicio del sistema no a un proceso Normalmente se encarga el gestor de arranque Group cripto listado de cifrados soportados por el kernel cpu info ese ese es bueno ese es gordo y jugoso información sobre la cpu número de cores modelo flash s

**[0:04:45]** portadas disk stats estadísticas de operaciones de entrada y salida de cada dispositivo de tipo disco file systems un listado de los sistemas de fichero soportados por el kernel aquellos marcados como no de indica que no requieren un dispositivo de bloques para ser montados estáis is fs sí estás bien kmsg este

**[0:05:04]** fichero se puede leer para recuperar mensajes de lojo del kernel el programa de mes Utiliza este fichero logs listado de bloqueos de ficheros actuales Aunque es legible puedes usar el comando lsx para información mejorada ls lox ls lox lsx ls lox m info Ah ese también me suena

**[0:05:24]** estadísticas sobre el uso de memoria tanto física como Swap El Comando free utiliza la info de este fichero modules módulos cargados por el sistema mejor usar el comando ls Mode mounts listado de puntos de montaje del sistema eso es lo mismo que fstab net contiene varios ficheros y subdirectorios y contienen

**[0:05:40]** información de la capa de red puedes leerlos con cad sin embargo El Comando netstat provee acceso más limpio a estos archivos arp tabla de Art del kernel dep dispositivos de red con estadísticas rw estadísticas en crudo dispositivos de red rot tabla de rutas del kernel snmp información snmp sock stat estadísticas

**[0:05:59]** de sockets ahí Ahí ahí ahí Qué más Qué más tcp udp Wireless un montón de información me estoy mareando self cualquier proceso que acceda a Proc self verá su pid Útil para scrips no sis s es otra ve no pero no es sfs este directorio no es solo una fuente de

**[0:06:19]** información sino que permite cambiar parámetros en el kernen Pero cuidado optimizar el sistema puede llevar a un Crash Crash Solo tienes que hacer un eco del valor deseado dentro del fichero voy Ah ah ah tienes que ser Rut para esto Oh Hay un montón de opciones desde definir máximos de harling hasta control

**[0:06:36]** del comportamiento del kernel panic por poner un ejemplo yo no puedo irme sin hacer alguna cosa Qué haces no andes jugando con esto así lo vas a estropear cuántos cafés te has tomado te has soplado 3 l Tú solito oh Dios estoy poseído no estropeo nada Mira parámetros

**[0:06:57]** del Kel acero Uh y no vuelvas más por aquí ardilla del teclado me has desconfigurado todo lo que tengo que aguantar no tiene nombre Hasta luego un placer largo de aquí

