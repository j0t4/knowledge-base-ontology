---
type: raw-transcript
title: "HackMyVM - Venus - Level 18"
youtube_id: SZa-Vw6H4BE
url: https://www.youtube.com/watch?v=SZa-Vw6H4BE
slug: hackmyvm-venus-level-18
published: "2026-01-19"
duration: "3:06"
fetched_at: 2026-08-07
immutable: true
---

## Transcript

**[0:00:00]** La password de Frida está en el zip protegido con contraseña. Rockyu.txt puede ayudarte. ¿Conocéis rockyu.txt? Es un diccionario muy famoso que almacena multitud de contraseñas comunes. Hackma BN Venus ejercicio 18 Frida. Existe protected. Podemos intentar encontrar Rockyu en este sistema. Ya os adelanto que existe, pero solamente contiene

**[0:00:21]** cinco contraseñas y de esas ninguna es la que buscamos para nuestro ZIP, con lo cual lo voy a cancelar y vamos a utilizar otra aproximación que va a ser salirnos de Clara, me vengo a mi consola y ahora voy a copiarme por SCP ese fichero comprimido a mi máquina local.

**[0:00:36]** Eso lo podemos hacer con un SCP. Indicamos el puerto 5000, indicamos usuario@ y el host. Y ahora dos puntos y la ruta está SIP. y eso a la carpeta en la que estamos. Ahora mismo me va a solicitar el password. Si hacemos un ls, aquí lo tenemos. Y

**[0:00:53]** ahora utilizaremos la herramienta Zip to. Sí, es un primo mío, por cierto, que nos permite extraer a un fichero que lo voy a llamar has, ese has de ese fichero protected. Ahí lo vemos. Y ahora utilizamos John sobre nuestro fichero has y le pasamos el Wordlist de Rockyu de nuestra máquina

**[0:01:13]** local, rocku.txt. Y aquí vemos que nos arroja un resultado, un anzip 1 2 3 y de nuestro fichero protected.zzip. Si hacemos un cat de bueno, me ha creado todo el directorio de poed clara protected.txt, ahí estaría la contraseña del siguiente nivel Frida. Otra forma ineficiente de hacerlo es utilizar un

**[0:01:35]** while inyectándole el diccionario Rocku. Es decir, va a recorrer línea a línea cada fila de ese diccionario y la va a utilizar como variable para intentar hacer un zip con menos p de ese password. ¿Vale? Esto si lo ejecuto, pues se va a tirar aquí un tiempo muy

**[0:01:50]** prolongado porque estamos haciéndolo de forma secuencial y no estamos utilizando ningún tipo de paralelización, pero podemos utilizar paralels, que es otra utilidad dentro de la sel para hacer paralización. Entonces, vamos a utilizar varios cores para intentar encontrar esa contraseña cuanto antes. Primero hacemos un cut del fichero Rockyu con todas las contraseñas. Luego

**[0:02:09]** utilizamos paralel - J3, que es el número de cores que yo quiero indicarle. Realmente en mi máquina tengo cuatro. Esta máquina está corriendo con cuatro de ellos. Voy a utilizar solamente tres menos halt now access 1 me va a indicar que en cuanto uno de los procesos obtenga un resultado

**[0:02:27]** correcto, entonces vamos a parar todo. Y después con un line buffer le vamos a indicar el comando que es un anzip pasándole el parámetro abrir cierra llave que es esa contraseña en ese momento del diccionario. Y le pasamos el zip que estamos intentando pues abrir. Podemos dar el mensaje que nosotros

**[0:02:45]** queramos. Este, contraseña encontrada, le pasamos el parámetro y salimos. Otra barra. Vale, ahí está trabajando. Bueno, vemos que hay trabajo en varios cores a la vez. Bueno, vemos que me ha devuelto el mensaje. Contraseña encontrada, pas 1 2 3. Y ya estaría que te sientes un poquito más hacker. Te veo en el

**[0:03:04]** siguiente.

