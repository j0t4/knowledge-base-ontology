---
type: raw-transcript
title: "Bash Shell: Plantilla para scripts"
youtube_id: gJvcPNdA70c
url: https://www.youtube.com/watch?v=gJvcPNdA70c
slug: bash-shell-plantilla-para-scripts
published: "2025-10-31"
duration: "3:01"
fetched_at: 2026-08-07
immutable: true
---

## Transcript

**[0:00:00]** Como sabéis, hago muchos scripts en bas y siempre repito los mismos pasos. Creo un archivo, creo el Shiban, creo mi script, guardo le añado permisos de ejecución. Voy a crear un comando que al ejecutarlo me haga todos estos pasos de una sola vez y lo vamos a hacer con una

**[0:00:14]** función de la cell que siempre se activa en nuestra sesión de usuario. Empezamos con la palabra reservada function. Lo voy a llamar nsc de new script. Le voy a dar paréntesis abrecierra. Abrimos una llave y ponemos la última llave ahí para que no se nos olvide. Creamos una

**[0:00:29]** variable que sea la obtención del primer parámetro que nos pueda amparar desde fuera. Esto tiene la intención de que se ejecute tal que así. NSC y algo. Vamos a añadir una serie de validaciones. La primera es, ¿qué pasa si el parámetro es nulo? - Z del valor de la variable name

**[0:00:46]** combinarlo con un. Esto quiere decir que si se produce este caso me va a seguir ejecutando lo siguiente. Esto es una agrupación de comandos, podría ser con paréntesis, pero estaríamos en un contexto nuevo fuera del script. Sería una subsell nueva. Queremos que sea aquí porque lo que vamos a ejecutar dentro

**[0:01:02]** tiene que ver con este contexto. Le vamos a dar un mensaje de error. Return 1. Vamos a verificar que el nombre que nos han pasado de fuera tiene extensión, que será extensión sh, pero si no la tiene se la vamos a agregar. Es un pequeño extra. Si name no contiene un

**[0:01:20]** punto, esto tener en cuenta que es una expansión de la cel. Es globing cualquier cosa. Punto cualquier cosa. Eco. Warning sh appended. Name es igual. Ssh. Le hemos añadido la extensión sh. Vamos a crear ese fichero con ese nombre y con un geog añadir todo el contenido que queremos. Para eso hacemos un cut

**[0:01:41]** doble redirección de entrada que es un gear doc. la palabra de final de línea puede ser esta o puede ser cualquiera. Yo voy a utilizar end of file. Esto lo redirigimos a el fichero cuyo nombre va a ser name. Y ahora comenzamos a escribir todo nuestro geardoc hacia

**[0:01:56]** abajo, tal como si fuera el fichero en sí. Esto es como si fuera la plantilla. Le ponemos el Shiban. Escribe tu script aquí y le pongo la marca de final. Entonces, con esta instrucción estamos creando un fichero con nombre name que contenga esto. Hasta aquí. Y por último,

**[0:02:12]** le vamos a agregar los permisos de ejecución, tal que así. Me voy a copiar la función, la incluyo aquí y hago un intro. Entonces, podríamos probarla. NSC. Perfecto. Vemos que nos está dando un error porque no le hemos pasado un nombre para el script. Le pasamos el nombre MyScript sin una extensión. Me da

**[0:02:32]** un warning que no se ha provisto de una extensión, pero el script se lo agrega automáticamente. Ha creado myscript.sh, SH, que además vemos que tiene el permiso de ejecución. ¿Y cuál es el contenido? La plantilla en sí. Ahora, ¿cómo hago persistente esto en la cel? En bases muy

**[0:02:48]** sencillos, simplemente tengo que editar bas rc y añadir la función en algún sitio. En mi caso, la he añadido aquí. Y así hemos hecho una automatización curiosa. Algo de tiempo nos va a ahorrar. M.

