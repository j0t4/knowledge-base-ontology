---
type: raw-transcript
title: "Prueba Linux desde Windows sin instalaciones complejas (4 formas)"
youtube_id: U03uLTjbJWU
url: https://www.youtube.com/watch?v=U03uLTjbJWU
slug: prueba-linux-desde-windows-sin-instalaciones-complejas-4-formas
published: "2024-11-21"
duration: "6:16"
fetched_at: 2026-08-08
immutable: true
---

## Transcript

**[0:00:00]** Quiero probar la consola de Linux pero mi sistema operativo es Windows Qué puedo hacer porque no Quiero instalar un Linux desde cero ni tampoco un Dual Boot entre Windows y Linux con la complejidad que yo acarrea porque lo que quiero es simplemente probar y trastear vemos cuatro formas de hacer esto desde

**[0:00:14]** Windows ordenadas de menos complejidad de instalación a mayor complejidad Windows subsystem for Linux o wsl2 si tienes Windows 10 o Windows 11 Esta es una opción muy buena es una característica de Windows que permite lanzar un Linux sin necesidad de un Dual Boot o una virtual la versión un era una

**[0:00:31]** capa de Windows que sabía interpretar las llamadas de Linux en el kernel de Windows pero la versión 2 es un auténtico kernel de Linux dentro de Windows si tienes Windows 10 te aseguras de que tienes la versión 2004 el build de compilación 19041 o Superior y si tienes Windows 11 debería estar

**[0:00:48]** disponible de base para ello simplemente que ir a configuración sistema acerca d y puedes ver la versión de Windows que tienes la instalación es muy sencilla vamos a inicio buscamos activar activar características de Windows bajamos un poco y hacemos un cheque en subsistema de Linux para Windows puede pedirnos un

**[0:01:07]** reinicio reiniciamos y cuando lo tengamos instalado vamos directamente al Windows Store buscamos Store o Windows Store y vamos a buscar la distribución de Linux que queremos instalar tenemos disponibles varias está Cali Linux para opción de ciberseguridad y también tenemos ubuntu 20 o un debian buscamos directamente instalamos seguimos las

**[0:01:29]** instrucciones nos aparece un wizard que nos pedirá un usuario y una contraseña establecemos una y ya tendríamos disponible una consola de Linux en nuestro entorno de Windows tenemos una celde bas con todos sus comandos integrados un directorio Bin con todas las utilidades básicas que vienen con la distribución que hemos instalado Esta es

**[0:01:48]** una forma muy rápida de tener un Linux dentro de Windows ocupa menos memoria que una virtualización inicia superrápido y también se integra mejor con Windows hay diversas carpetas Dentro de este pequeño Linux que se comparten con el sistema anfitrion o Windows dos servicios online Sí existen páginas que

**[0:02:04]** permiten de algún modo registrarse y te dan un acceso a una consola sin embargo no es tan sencillo necesitamos un programita extra para establecer esa consola que normalmente es por ssh y poder trabajar en remoto una opción muy buena recomendada por la guía de bas guide Bass Academy es sdf entramos

**[0:02:19]** directamente en la página buscamos el botón de Sign up damos de alta una cuenta el login que nosotros queramos y nos enviarán al correo las instrucciones para conectarse lo que decía aquí necesitamos un clientito que permita hacer desde nuestro Windows conexiones en remoto el programa más típico es puy

**[0:02:38]** pero también existen moba xterm o cualquier otro que te permita realizar una configuración de un acceso remoto por ssh Generalmente descargamos primero el programa y lo instalamos como cualquier otro software de Windows nos vamos a la configuración en este caso de puti establecemos los valores que nos han mandado por correo y directamente

**[0:02:55]** veis que nos está conectando con una consola en remoto Esta es una forma muy sencilla de conectar o para hacer alguna operación que requiera privilegios pues probablemente tengamos restricciones de seguridad como es obvio tercera opción virtualización sé que da algo de miedo pero al final se trata de instalar un

**[0:03:11]** software que es capaz de distribuir el Hardware del equipo anfitrión en este caso nuestro sistema operativo Windows entre en máquinas virtuales Linux que necesitarán memoria RAM y otros recursos del sistema esa Capa intermedia se llama hipervisor que es el que maneja precisamente todas las características Hardware que queremos dar a cada máquina

**[0:03:27]** cuando oigo hipervisor me imagino siempre recomendables son dos software muy conocidos de virtualización que son virtual Box y vmware voy a hacer la demostración en vmware realmente los dos funcionan muy bien y se pueden utilizar sin problema una vez está instalado el Software que lo podéis adquirir en la

**[0:03:44]** página oficial del mismo es un descargable un instalador lo instalas y te aparecerá una especie de panel de administración de máquinas virtuales aquí tenemos la opción de crear una nueva máquina virtual vamos a crear una de tipo Linux pero no podemos hacerlo sin más necesitamos un un componente más

**[0:04:00]** descargado de internet que es una ISO una ISO sabéis que es un formato de eh digamos disco creado en formato fichero cuando creamos una nueva máquina virtual nos va a dar la opción de digamos enlazar una ISO que tengamos descargada con el sistema operativo que queramos hay isos de todos los Linux disponibles

**[0:04:18]** de devian ubuntu la distribución que nosotros queramos bajada de la página oficial de la misma la vamos a enlazar a esa máquina virtual cuando la máquina arranca lo va a hacer desde ese disco y vamos a permitir que se cargue el sistema operativo o bien realizar una instalación hay que decir que esta

**[0:04:33]** instalación no se Está realizando en ningún disco duro real nuestro sino un espacio que el gestor que nuestro hipervisor le da a esa máquina virtual con lo cual podéis instalarlo sin problema le un sistema operativo dentro de otro en este caso un Linux dentro de Windows para arrancarla vamos al botón

**[0:05:04]** arrancamos y entramos y aquí ya tendréis acceso a cualquier parte de el Linux que habéis instalado en concreto a la cell Y por último thwing thwing es una colección vasta de utilidades de genu y de software de código abierto De hecho cuando se instala veis que en la carpeta

**[0:05:20]** de Windows se establecen todos los directorios básicos de Linux vin user home le tiene un click propio que se llama minty que interpreta las órdenes que le demos Es cierto que la manera que tenemos de instalar utilidades para zwin es un poco especial quizás no es la experiencia completa de un Linux en

**[0:05:38]** Windows pero es otra opción de tener una consola bastante minimalista dentro de un entorno Windows si tu objetivo es simplemente trastear con la consola de Linux en un entorno Windows necesidad de muchas instalaciones utiliza las dos primeras opciones si vas a necesitar un poco más de profundidad en un sistema

**[0:05:54]** operativo Linux con su interfaz gráfico no solo la parte de la cell es muy recomendable utilizar una opción de de virtualización como las que hemos visto antes que te permitirá no solo manejar una sola distribución sino varias máquinas y probar la que tú quieras y digamos vas a tener la experiencia

**[0:06:08]** completa La más cercana a la realidad en caso de que lo hubieras instalado de forma directa en una máquina Hardware y hasta ahí el vídeo un saludo

