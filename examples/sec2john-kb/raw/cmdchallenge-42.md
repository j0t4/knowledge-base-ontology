---
type: raw-transcript
title: "CmdChallenge 42"
youtube_id: cMqyw5kRcx8
url: https://www.youtube.com/watch?v=cMqyw5kRcx8
slug: cmdchallenge-42
published: "2024-12-20"
duration: "3:15"
fetched_at: 2026-08-08
immutable: true
---

## Transcript

**[0:00:00]** resolvemos command challenge 42 nivel diente de león Este es el último command challenge de todos vamos a por ello en el directorio actual hay un archivo llamado netstat out imprime todos los puertos de ips versión 4 que estén escuchando ordenados del más alto al más bajo vale vamos a hacer un Cut a esa

**[0:00:22]** salida y vemos que se trata de un fichero con una salida de netstat Nuestro objetivo es encontrar de la columna Loc address todas aquellas que sean IP versión 4 es decir en la columna un sean tcp quitando las tcp 6 que son IP versión 6 y que además estén en un

**[0:00:41]** estado de escucha utilizamos grep le decimos que simplemente distinga de tcp espacio tenemos que distinguir entre aquellas que sean tcp versión 6 y tcp normales sonet stat out tubería hacemos otro grep utilizamos expresiones regulares extendidas le indicamos la palabra Listen y final de línea y de aquí ahora siguiente paso nos

**[0:01:07]** vamos a tener que centrar en la columna 4at para eso Bueno podemos seleccionar la columna 4ro fácilmente con awk decimos que directamente imprima la columna 4atro la comilla simple aquí tendríamos la línea que nos interesa seguimos procesando esta salida de tal forma que podemos hacer un Cut con un

**[0:01:27]** delimitador eh de dos puntos aquí y cogemos el campo dos que es el puerto que nos interesa Vale hasta aquí tendríamos el listado de puertos que es justo lo que nos pide el ejercicio y ahora Simplemente nos queda ordenarlo y eliminar duplicados para eso le hacemos un short menos u de puertos

**[0:01:47]** únicos - n de ordenamiento numérico mayor al menor para eso le hacemos un r de revertido vale con esto lo conseguimos cuatro tuberías cortamos sazonamos parimos a la sartén y a la mesa algo más elaborado pero con awk también se consigue hacemos una awk le indicamos nuestro separador va a

**[0:02:09]** ser el espacio que la columna 6 contenga la palabra Listen y que la columna un contenga la palabra tcp exclusivamente tcp si esto sucede entonces que nos imprima la columna cu grep menos e para expresiones regulares extendidas o para solamente el dos puntos digit le indicamos un más y

**[0:02:33]** esto importante que acabe en final de línea Perdón Tengo que añadirle el fichero met stat out y ahora directamente solamente tenemos que ordenarlos hacemos un short menos u para eliminar duplicados si es que hay alguno orden inverso y ordenamiento numérico y amigos congratulations hemos completado todo el reto bueno fijaros el zoológico que nos

**[0:02:56]** hemos montado aquí eh con esto hemos completado los 42 ejercicios del command challenge los tenéis todos resultos en el canal yo os recomiendo mucho que los hagáis porque son básicos pero se van complicando son muy recomendables vale muchas gracias por seguirme y espero que hayáis disfrutado la serie un saludo

**[0:03:13]** chao

