---
type: raw-transcript
title: "Gitup"
youtube_id: s4kSvX5hNvk
url: https://www.youtube.com/watch?v=s4kSvX5hNvk
slug: gitup
published: "2025-11-27"
duration: "3:32"
fetched_at: 2026-08-07
immutable: true
---

## Transcript

**[0:00:00]** Git status, git ad, git commit, git push. Esos cuatro comandos de git suelen ir en cadena cuando hacemos una subida a nuestro repositorio. Vamos a elaborar un script en bass que nos permita ejecutar una subida a nuestro repositorio de forma directa utilizando esos cuatro comandos. El script va a tener el

**[0:00:15]** siguiente uso: Git App, a falta de un nombre mejor, y un mensaje opcional, que es el que va a ir con el commit a nuestro repositorio. Voy a indicar la siguiente instrucción, set - e. Con esto estamos indicándole a nuestro script que en caso de que cualquiera de los

**[0:00:28]** comandos que vienen a continuación falle de un estatus de error, pare en ese punto y salga. ¿Por qué? Vamos a utilizar cuatro comandos de git que pueden dar problemas. Vamos a validar el parámetro uno de entrada, que puede ser ese posible mensaje. Vamos a decirle con una sustitución de comandos que evalúe

**[0:00:43]** lo siguiente. Si el parámetro que nos pasan de fuera no está vacío, eco de dólar un. Si no vamos a construir un mensaje por defecto, que sea simplemente la fecha y hora actual sin mensaje. Ahora le hacemos un git status men s con la opción short o corta para que se vean

**[0:01:00]** los cambios actuales que existen. Simplemente información para el usuario. Hacemos un git ad punto. En este caso, el script está suponiendo que esto se está ejecutando en el directorio donde tengo el repositorio. Eso es importante recordarlo. Luego un git commit con men m y le incluimos el comentario que ya

**[0:01:16]** hemos construido previamente. Y finalmente el git push. Pero hay que tener en cuenta una cosa, push nos va a preguntar por unos credenciales para autenticarnos en el servidor y que nos permita hacer la subida. Hay dos formas de hacerlo. Uno, de forma automática proporcionando un token clásico de

**[0:01:31]** desarrollador, que eso se puede crear en la el propio repositorio de git, o simplemente haciendo un git push y preguntándole desde el script al usuario sus credenciales. Vamos a hacer las dos formas para verlo. Si la variable de entorno git token existe, entonces vamos a utilizar la forma automática. Vamos a

**[0:01:48]** crear la URL. En este caso la mía es esta. Estamos incluyendo el token dentro de la URL, tal como nos lo piden. No es la mejor opción de seguridad tenerlo en una variable entorno, pero peor sería tenerlo hardcodeado en el script. Si es para uso local en un entorno muy

**[0:02:02]** controlado, sin compartirlo con otros usuarios, esta opción puede ser aceptable, ¿vale? Y seguidamente hacemos un git push a la URL sin más. Y si no, hacemos un git push sin más, que ya el propio comando nos va a solicitar los credenciales de usuario y contraseña para nuestro repositorio.

**[0:02:18]** Vale, lo que he hecho ahora es añadir una capa de mensajes entre medias para que el usuario esté informado de lo que va haciendo, ¿de acuerdo? Me creo un alias al directorio donde está mi script, ¿vale?, que se va a llamar Gitup, de forma que yo puedo utilizar este comando Gitup desde el

**[0:02:34]** directorio donde tengo mi repositorio. Voy a crear la variable entorno git token. Esto se hace con un export. Git token y que de valor tenga el token de git. Este token lo obtenéis de la configuración de vuestro repositorio en git. Si quisiera hacerlo permanente tendría que incluirlo en mi base src. Me

**[0:02:53]** muevo a mi repositorio. Hacemos un git status. Primero estamos al día en la rama y hay algunos archivos modificados. Voy a hacer un git ahí vemos que ha hecho una subida de los archivos que estaban por subir. Ha hecho el gitad, ha hecho el git commit, ha incluido el mensaje, que es la fecha y

**[0:03:16]** el mensaje que habíamos comentado. Nos dice que el token ha sido encontrado en la variable de entorno, ha hecho un push y aquí está hecho el push con éxito. De hecho, si vamos al repositorio, vamos a ver que este es el commit que acabo de hacer.

