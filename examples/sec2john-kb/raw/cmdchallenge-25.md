---
type: raw-transcript
title: "CmdChallenge 25"
youtube_id: MUH3icPvXrU
url: https://www.youtube.com/watch?v=MUH3icPvXrU
slug: cmdchallenge-25
published: "2024-11-05"
duration: "2:31"
fetched_at: 2026-08-08
immutable: true
---

## Transcript

**[0:00:00]** resolvemos command challenge 25 nivel Leona imprime todos los ficheros en el directorio actual recursivamente sin el p o la ruta al mismo si por ejemplo este es uno de nuestros ficheros tenemos que imprimir exclusivamente el nombre del archivo eliminando todo el Paz hasta él para obtener todos los ficheros

**[0:00:19]** recursivamente desde el directorio en el que estamos utilizamos find el directorio actual yo le voy a Añadir un menos type F para indicar solamente ficheros es decir pasamos de los directorios y aquí le podemos hacer varias opciones yo voy a ejecutar un exec y con exec podemos indicarle un

**[0:00:36]** comando que es el que vamos a aplicar a cada uno de ellos en este caso le voy a aplicar base name base name nos procesa cada ruta y nos extrae el nombre que es justo lo que queremos y ahora para terminar le indicamos Abre llave cierra llave que es el fichero que nos ha

**[0:00:50]** pasado fine y cerramos con una contrabarra y punto y coma vale Y eso funciona aquí lo tenemos y nos convertimos en un tigre otra forma muy similar una tubería y utilizamos sharks y podríamos hacer lo mismo sharks de base name sin embargo si lo dejamos así nos va a dar un error Por

**[0:01:11]** qué nos está diciendo que hay un operando extra que es uno de los documentos es decir le estamos pasando todos digamos separados por un espacio para eso lo que tenemos que hacer es habilitar la opción menosa de bas name que te permite incluir una línea de parámetros en lugar de solo uno y con

**[0:01:28]** esto ya funciona podemos hacerlo de una tercera forma un poquito más elaborada en la que utilizamos la primera parte de nuestro Comando find pero lo que tenemos que hacer ahora es de cada línea suprimir la parte inicial hasta la primera barra para eso podemos utilizar set que es el

**[0:01:45]** Stream editor le voy a indicar que utilizamos expresiones extendidas Pero porque yo estoy acostumbrado a ellas existe una versión no extendida equivalente que también valdría y ahora lo que vamos a hacer es sustituir precisamente esta primera parte por la nada vale para eso primero tenemos que detectarla qué podemos decirle que

**[0:02:02]** queremos escapo El punto es este de aquí para que lo detecte de forma literal y después puede haber cualquier carácter o cualquier carácteres hasta la última barra tengo que indicarlo con contrabarras para que no las interprete de acuerdo una interrogación le estoy diciendo que este punto puede estar o puede no estar y que

**[0:02:22]** lo sustituya también vale Y ahora sí ha funcionado venga venga que me quedo frío vamos muy avanzados hasta la siguiente chao than

