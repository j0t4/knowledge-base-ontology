---
type: raw-transcript
title: "HackMyVM - Venus - Level 50"
youtube_id: 4bcLyNpL3_s
url: https://www.youtube.com/watch?v=4bcLyNpL3_s
slug: hackmyvm-venus-level-50
published: "2026-02-20"
duration: "3:22"
fetched_at: 2026-08-07
immutable: true
---

## Transcript

**[0:00:00]** Vamos a por el último ejercicio, el número 50. Atentos. El password de María está en algún lugar. Me quedo igual que estoy. Hackma. Bien. Venus ejercicio 50. María. Fin. Bueno, podemos entender que está en algún lugar de la máquina, ¿no? Venus, vamos a hacer un fine desde el directorio raíz

**[0:00:20]** con el patrón, por ejemplo, María. Pueda tener algo por delante y por detrás. Ir desviando la salida de errores a Deul. Vemos temas de María DB, una base de datos. Pero no hay nada que nos indique que pueda haber un fichero con una contraseña. Además, sería bastante fácil. Entonces, vamos a hacer lo

**[0:00:36]** siguiente. Vamos a tomar todos los apuntes. Aquí los tengo. De todos mis apuntes voy a elaborar un diccionario con todas las contraseñas y con todas las cosas que nos han dado hasta ahora, ¿de acuerdo? Vale, para ello me voy a salir de Hack My BM. Ahora estoy en mi

**[0:00:49]** máquina local. Si hago un cat de mis apuntes, esta ruta de aquí en el fondo son apuntes de obsidian. ¿Qué voy a hacer? tomar aquellas eh cosas que nos han dado, por ejemplo, todas las contraseñas. Para eso le podemos hacer un grab, aquellas palabras que tengan 15 caracteres y el fichero al que se lo

**[0:01:06]** vamos a aplicar, esto lo voy a desviar a tmpdictonary.ttxt. Contraseñas. Estos son los ejercicios hechos sin más. Esto también nos lo dieron. guardo y revisando los apuntes veo que no hay nada más que haya sido dado. Ahora lo que vamos a hacer es aplicar SSH pas iterando las palabras de ese

**[0:01:27]** diccionario intentando logarnos por SSH a María, que es el último nivel. Esto lo hacemos fácil, ¿verdad? Utilizamos un bucle while read P de password eco. Voy a dar un mensaje inicial el primer password. Y ahora aplicamos el comando SSH pass. El password lo ponemos entre comillas dobles. Doló P comando SSH

**[0:01:49]** al puerto 5000 usuario María y el host punto y coma y done. Y a esto le inyectamos diconari.txt. Es el mensaje de bienvenida cuando hacemos un intento de conexión por SSH. Está probando las contraseñas una tras de otra. Vamos a esperar un rato a ver si tenemos suerte y alguna de ellas

**[0:02:08]** funciona. ¿Vale? Y después de un rato vemos que a partir de un punto nos devuelve que las dos últimas líneas de nuestro diccionario dan comando no encontrado. Eso es que ha intentado tirar ese comando, que no es un comando, a la máquina del otro lado, con lo cual

**[0:02:21]** hemos tenido un login exitoso. Si revisamos nuestro diccionario de nuevo, pues vemos que la contraseña en teoría es esta, que son esos puntos rayas de morse que vimos en un ejercicio anterior, creo que fue el ejercicio 40. Ahora, si hacemos un SSH a María con esa contraseña, voy a pegársela, pues

**[0:02:40]** efectivamente estamos logados como María. Y finalmente la misión final, no hay misión final. Directamente nos dan las felicitaciones por haber completado Hack My BM, este track de Venus muy interesante. Todas estas señoritas que vemos aquí han sido hackeadas desde el nivel 1 al nivel 50 en una progresión de

**[0:03:00]** retos que cada vez se complicaba un poquito más. Si tienes posibilidad de hacerla, hazla porque es realmente interesante. Vas a volver a afianzar conceptos de bas, conceptos de Linux que quizás tenías un poco más olvidados. Y si quieres las soluciones, las tienes todas en una lista aquí debajo. Espero

**[0:03:15]** que te haya gustado y te veo en la siguiente, si es que hay otra, que aún no lo sé. Un saludo y nos vemos. Co?

