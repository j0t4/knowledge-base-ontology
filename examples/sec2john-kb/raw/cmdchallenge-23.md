---
type: raw-transcript
title: "CmdChallenge 23"
youtube_id: Vc1iBf4uAbs
url: https://www.youtube.com/watch?v=Vc1iBf4uAbs
slug: cmdchallenge-23
published: "2024-10-29"
duration: "2:27"
fetched_at: 2026-08-08
immutable: true
---

## Transcript

**[0:00:00]** resolvemos command challenge 23 nivel zorro en este ejercicio tenemos ficheros de texto con una extensión txt que contienen la frase challenges are difficult elimina esta frase de Todos Los ficheros de texto recursivamente ten en cuenta que algunos ficheros están en subdirectorios Así que tendrás que buscarlos primero hay como dos partes la

**[0:00:20]** primera que es encontrar todos los ficheros txt desde la raíz de un directorio y segundo para aquellos que contengan la frase challenges are difficult eliminar la del fichero de texto evidentemente sin tocar nada de lo demás antes de nada voy a quitar mi cámara de aquí porque se me está llenando todo de

**[0:00:38]** bichos y si no no se ve nada de acuerdo primer paso utilizamos El Comando find en el directorio actual le decimos que nos interesan aquellos que tengan extension.txt con el operando menos name y hasta aquí la primera parte con esto tendríamos todos los ficheros txt que tenemos que procesar segunda parte

**[0:00:56]** necesitamos un comando que nos elimine un String una frase de Todos Los ficheros vamos a utilizar el operando Define menos exec vamos a utilizar el Stream editor o set y le vamos a indicar el operando menos si para hacer el cambio directamente en el fichero una sustitución una s contrabarra que es

**[0:01:16]** challenges are difficult contrabarra lo vamos a cambiar por qué Por nada con lo cual vamos a colocar la contrabarra y G en cuanto a una sustitución general en todas las líneas y Ojo por que el operando exec exige que incluyamos un carácter escape y el punto y coma esto

**[0:01:35]** es sintaxis de exec que hay que conocer vale Y esto en principio funciona y de aquí nos convertimos en un pequeño lindo gatito otra opción interesante nos podemos ahorrar el paso de find utilizando esta expansión de la c que significa básicamente dame todo pero si le indicamos Así vamos a tener todos los

**[0:02:00]** que sean txt desde el directorio actual hacia abajo vale teniendo nuestra expresión set podemos decirle set - y lo mismo transformar esa cadena a la nada para eliminarla y ahora aquí en lugar de utilizar el fine al principio lo que le decimos es que lo haga sobre todos los

**[0:02:15]** archivos desde el directorio actual hacia abajo que tengan extensión txt vale Y también funciona hasta aquí por ahora nos vemos en el número 24 que ya vamos hiper hiper avanzados un abrazo chao

