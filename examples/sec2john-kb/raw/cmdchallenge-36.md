---
type: raw-transcript
title: "CmdChallenge 36"
youtube_id: W51agtME-wk
url: https://www.youtube.com/watch?v=W51agtME-wk
slug: cmdchallenge-36
published: "2024-12-02"
duration: "1:57"
fetched_at: 2026-08-08
immutable: true
---

## Transcript

**[0:00:00]** resolvemos comand challenge 36 nivel pavo real imprime todos los archivos con una extensión punto Bin en el directorio actual que son diferentes que el archivo llamado base Bin damos un ls aquí y vemos que tenemos varios ficheros punto Bin algún txt Qué quiere decir diferente diferente quiere decir que el contenido

**[0:00:21]** al menos difiera en un carácter para detectar eso utilizamos un comando que es md5 s que me calcula el Hash md5 de un fichero que yo lo hago 5 Sam vemos que este es el Hash del fichero a la derecha todos los que tengan el mismo Hash es que son exactamente el mismo

**[0:00:38]** contenido a poco que difiera el contenido aunque sea solamente un carácter el Hash ya va a ser diferente con lo cual podemos utilizar esto como discriminante Vale entonces podemos decirle m5 Sam recordando que nos interesan solamente los punto Bin y con una tubería utilizamos awk y aquí dentro le decimos lo

**[0:00:58]** siguiente le decimos que si el récord es igual a un es decir línea un entonces lo que hacemos Es capturar una variable que la voy a llamar por ejemplo has has igual a s1 Por qué un porque por defecto awk utiliza separador de campo espacio lo tenemos aquí y este

**[0:01:18]** sería un y este sería dos con lo cual cogemos el primero y se lo asignamos para el resto de líneas lo que vamos a hacer es comparar has es distinto de dó un que en la siguiente iteración será este será este será este Entonces imprimimos el nombre del

**[0:01:39]** archivo que es dó 2 print dó 2 nos hemos convertido en una rana bueno sin saber el tema de los hes hubiera sido más complicado ya vamos a por el número 37 vamos super avanzados seguir ahí un abrazo y pronto lo conseguiremos chao

