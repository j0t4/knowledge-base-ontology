---
type: raw-transcript
title: "CmdChallenge 30"
youtube_id: 99o6K8U5YfA
url: https://www.youtube.com/watch?v=99o6K8U5YfA
slug: cmdchallenge-30
published: "2024-11-21"
duration: "2:03"
fetched_at: 2026-08-08
immutable: true
---

## Transcript

**[0:00:00]** resolvemos command challenge 30 nivel cerdo imprime la línea número 25 del archivo fais txt veo Tres formas de hacerlo si no conocemos ni set ni awk que son los dos lenguajes así en línea principales que se utilizan para procesar ficheros lo que podemos utilizar es una combinación entre Head y

**[0:00:19]** Tail de la siguiente manera Head -25 del fichero f.txt Esto me va a devolver las 25 primeras líneas del fichero pero lo que nos interesa es solamente la número 25 con lo cual lo combinamos con Tail mediante una tubería y le indicamos que solamente queremos la última he coge

**[0:00:40]** de principio a fin y Tail empieza por abajo y le hemos dicho que coja la última con lo cual coincide con la 25 y eso funciona y nos hemos convertido en un ratón segunda forma utilizando set set le tenemos que indicar - n Por qué Porque set por defecto siempre te va a

**[0:00:58]** imprimir las líneas de un fichero según la va recorriendo Aunque no queramos Y en este caso no queremos le indicamos que no lo haga y luego internamente le indicamos 25 p es decir cuando llegues a la línea 25 me la imprimes sintaxis de set que hay que conocer vamos para adante y tercera y

**[0:01:17]** última awk awk mantiene internamente una variable como si fuera una variable global que es accesible al programador en este caso nosotros que guarda el número de líneas o la línea en la que está Vale Nos podemos aprovechar de esto le decimos que si nr que indica number of Records es igual a 25 que es la línea

**[0:01:36]** que nos interesa nos haga lo siguiente que es simplemente que se la imprima por pantalla realmente no es necesario porque por defecto auug siempre va a ejecutar esta instrucción print Pero bueno se la ponemos por mayor Claridad le indicamos el archivo que es y Pumba Ahí estamos chavales vamos por el número

**[0:01:54]** 30 nos quedan aproximadamente 11 ejercicios o 12 Para ser pros nos vemos en el sigiente un abrazo [Aplausos]

