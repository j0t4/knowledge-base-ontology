---
type: raw-transcript
title: "¿Es fácil crear un demonio de Linux?"
youtube_id: xrKdOdZuClk
url: https://www.youtube.com/watch?v=xrKdOdZuClk
slug: es-fcil-crear-un-demonio-de-linux
published: "2025-09-18"
duration: "3:00"
fetched_at: 2026-08-07
immutable: true
---

## Transcript

**[0:00:00]** Si ejecuto un script que no termina en background y cierro la terminal, he creado un demonio. No exactamente. Primer punto, ejecutar un script en background desde una consola no lo independiza de esa consola. Yo tengo este script que lo que hace es imprimir un mensaje cada xundos pasados por

**[0:00:16]** parámetros. Si yo lo ejecuto, por ejemplo, cada 2 segundos, pues produce este resultado y es un script infinito. Voy a volver a ejecutarlo desviando la salida dep nul para que no sea molesto y añadiéndole la personan. Vale, ahí se está ejecutando. Voy a copiarme el PID. Si hacemos un PS - LP y

**[0:00:35]** le pasamos el PID, vemos la información de ese proceso. Vemos que se está ejecutando, ¿vale? Existe. Ahora, si yo cierro esta terminal, le hago un exit, me advierte de que hay jobs pendientes, pero yo salgo de todas formas. Y aquí lo que le hago es volver a ejecutarlo y

**[0:00:50]** vemos que el proceso ha muerto. Para evitar esto, lo que hay que hacer es un dison. Voy a volver a ejecutarlo. Copio el PID. Ahí lo vemos ejecutando con Jobs. Vemos que está ejecutando en esta cell por debajo dis own tanto por 101. He desligado este proceso de la consola

**[0:01:08]** que lo controlaba. Sigue ejecutándose, pero ahora nos cargamos la cell que controlaba este proceso. Si volvemos a ejecutarlo, vemos que efectivamente el proceso sigue, solo que ahora el padre ya no es la cel. Este era el PID de la cell anterior. Ahora quien lo controla es el proceso número uno, init. Todos

**[0:01:27]** los procesos que van quedando sin un padre acaban siempre al amparo de Init. Entonces ahora se va pareciendo más a un demonio. Sin embargo, quedan cosas. Según Wikipedia, un demonio, técnicamente hablando, debe cumplir estas características. Voy un poco a los más importantes. Ejecutarse como una tarea de background. Lo hemos hecho.

**[0:01:47]** Luego independizarse de la sesión actual. Hemos disociado de una TTI o de una PST. En este caso lo hemos hecho. Luego el directorio trabajo de ese proceso tiene que ser el directorio raíz. Esto lo podemos ver fácil haciendo un LS del directorio proc. Ya sabéis que en proc se reflejan todos los procesos

**[0:02:04]** que están actualmente corriendo en el kernel y en el espacio de usuario podemos visualizarlos. Aquí hay multitud de información y PS trabaja en este directorio. Pongo el ID del proceso. Vemos que hay mucha información y aquí nos vamos a CWD y vemos que efectivamente se va al directorio en el

**[0:02:19]** que estaba el script, que era este de aquí. Sin embargo, debería ser el directorio raíz y no lo está cumpliendo. Otro punto es que debe redireccionar los file descriptors 01 y 2. Entrada estándar, salida estándar y salida de error de nul. Podemos hacer un LS de dentro del PID del proceso FD. Aquí

**[0:02:38]** estamos viendo los descriptores de fichero. Uno lo redireccioné yo a de nul para evitar molestias en la consola. CER y 2 no están redireccionados a nada, pero originalmente estaban redireccionados al PTS o seduterminal 3, que era la consola que cerramos al principio, y tampoco se está cumpliendo. Entonces, bueno, parece que no es tan

**[0:02:56]** sencillo crear un demonio que tener ciertas cosas en cuenta a nivel técnico.

