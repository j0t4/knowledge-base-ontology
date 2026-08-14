---
type: raw-transcript
title: "Ordenar por fecha en nombre del fichero"
youtube_id: Jzy-qbtv-jE
url: https://www.youtube.com/watch?v=Jzy-qbtv-jE
slug: ordenar-por-fecha-en-nombre-del-fichero
published: "2025-06-17"
duration: "3:03"
fetched_at: 2026-08-08
immutable: true
---

## Transcript

**[0:00:00]** ¿Cómo ordenamos del fichero más reciente al menos reciente? Basándonos en el nombre del archivo donde está especificada la fecha y la hora. ¿Vale? En este caso vemos que tenemos día, mes, año, luego hora, minutos y segundos. Queremos ordenar todos los archivos que tenemos aquí utilizando ese criterio. Voy a dejar ahí la estructura para que

**[0:00:20]** sea visible. Le vamos a indicar el S de los archivos que se llamen upname. Le voy a dar un asterisco aquí y vamos a hacer una tubería y le vamos a indicar con sort lo siguiente. Sort es un comando muy útil y también nos sirve para este caso, para ordenaciones en

**[0:00:34]** base al nombre del archivo - t, que es nuestro separador de claves. En este caso vamos a utilizar la barra baja. Y ahora le indicamos las case para ordenar - k. ¿Cómo vamos a ordenar? Pues primero por el año, después por el mes y después por el día. Y en caso necesario

**[0:00:50]** entraríamos en las horas dos. Le estoy diciendo que si esta es la K 1, esta es la K 2 y esta es la K 3, porque separamos por el underscore, nos estamos centrando en este campo, ¿vale? Y le indico que vamos desde la posición cinco, que es desde donde empieza el año

**[0:01:04]** 2024 hasta la última, que es la 8o. Y indico un n de ordenación numérica. Hacemos lo mismo con el mes, desde la 3 a la 4 y ordenación numérica. Y lo mismo para el día 1 2 y ordenación numérica. Nos está ordenando de más antiguo a menos antiguo, empezando por

**[0:01:23]** un fichero del 2022, 2023 y todos los que son del 2024. Pero vemos que lo está haciendo correctamente los de 2024, por ejemplo, el día 1 del 1. Día 1 del 1 a una hora más tardía, a las 101 minuto, 07 segundos. Esta ordenación ya es correcta. enero, enero, enero, enero.

**[0:01:42]** Aquí está febrero y aquí está marzo, que sería el archivo más reciente. El compañero que hizo la pregunta nos ha indicado cómo podemos quitar el más reciente para seguir depulando el resto. Voy a indicarle una variable, por ejemplo, n =ual sustitución de comandos punto y coma. Ya tendríamos el número de

**[0:02:01]** líneas que nos interesan en la variable n. De nuevo, el comando anterior, un head, es decir, vamos a las n - 1 primeras líneas. del listado. Con esto estamos eliminando la última, que era el fichero más reciente. Menos abrimos una expansión aritmética de la cel, que se hace así y dentro

**[0:02:20]** podemos expandir la variable n para utilizarla. En este caso ya vimos que era 13, pero si no lo supiéramos, pues estaría aquí parametrizada y le restamos uno. ¿De acuerdo? Y esto me devuelve el listado sin el último fichero, que era el más reciente. Está en orden ascendente, pero lo queremos al revés.

**[0:02:38]** Simplemente le podemos hacer un tag para darle la vuelta a esto y aquí tendríamos nuestro resultado. Ahora, a partir de aquí podría hacer lo que quisiera con esta lista. Podríamos llevarlo a otro comando para procesar todos los ficheros de alguna forma, hacer un grab porque estamos buscando algo en estos ficheros,

**[0:02:53]** pero lo que es el primer filtrado del listrado ya lo tenemos. Creo que esto responde tu pregunta. Déjame lo que quieras en los comentarios y bueno, a seguir practicando. Un abrazo.

