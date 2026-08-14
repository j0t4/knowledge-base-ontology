---
type: raw-transcript
title: "CmdChallenge 34"
youtube_id: 5rc3yy7cbOg
url: https://www.youtube.com/watch?v=5rc3yy7cbOg
slug: cmdchallenge-34
published: "2024-11-28"
duration: "2:37"
fetched_at: 2026-08-08
immutable: true
---

## Transcript

**[0:00:00]** resolvemos command challenge 34 nivel oso panda Access log 1 y Access log 2 son logs del servidor Http imprime las direcciones IP comunes a los dos archivos una por línea dos ficheros ips en uno y un otro y lo que nos pide el ejercicio es que las comunes las

**[0:00:19]** imprimamos en la pantalla utilizamos Cat de Access log de todos los que hay aquí de los dos esto nos imprime ambos logs concatenado uno detrás del otro esto es equivalente a hacer esto y hacer Esto vale lo voy a dejar así para mayor Claridad ahora vamos a de estas líneas solamente

**[0:00:40]** las ips para eso utilizamos el delimitador espacio y nos quedamos con el campo un que es la ip hasta aquí tenemos las ips ahora ordenamos y ya tenemos los duplicados juntos las ips que se repiten Están juntas esta de aquí esta de aquí y ahora utilizamos El Comando

**[0:01:03]** Unique con el parámetro osd que lo que nos hace es filtrar de este listado las líneas contiguas que se hayan repetido y nos hemos convertido en un pollito saliendo del huevo piu piu pi piu segunda forma awk es casi en sí mismo un bucle que va procesando líneas cada

**[0:01:22]** línea tiene un campo que por defecto va separado con un espacio y esto se lo vamos a hacer a Access log asterisco es decir a los dos vale qué tenemos que hacer ir recorriendo todas las líneas en sí de base awk me va a el primer campo que en

**[0:01:38]** nuestro ejemplo eran las ips y lo que tenemos que hacer es añadirlo a una array al ir añadiéndolo a una ar rray vamos a ir comprobando si esa IP se ha repetido previamente si se ha repetido previamente entonces la imprimimos cómo hacemos eso pues definimos una rey que

**[0:01:53]** se va a llamar array a falta de algo mejor y dentro le incluimos la comparación de la línea que es la línea en la que está es d 1 esa línea por defecto va a el primer campo que es la ip y aquí está comprobando si está dentro de la Ray la consecuencia Es que

**[0:02:11]** imprimamos la la línea pero esto no funciona porque estamos no estamos guardando nada en el Ray de cada pasada la Ray sigue vacío entonces lo que tenemos que hacer es utilizar un incremental para incluir esa línea dentro de la Ray y esto funciona es un poco complejo pero es una forma de

**[0:02:30]** hacerlo con awk y Así estaría estamos en la recta final chicos vamos para adelante Un abrazo chao

