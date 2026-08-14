---
type: raw-transcript
title: "Directorio /dev - Linux Explained"
youtube_id: MynfW5mQ4ZY
url: https://www.youtube.com/watch?v=MynfW5mQ4ZY
slug: directorio-dev-linux-explained
published: "2025-02-15"
duration: "3:56"
fetched_at: 2026-08-08
immutable: true
---

## Transcript

**[0:00:00]** directorio dep de Linux explicado sea que no funcionas Hola un usuario del sistema sí te has equivocado para acceder a discos duros USB CD rooms tienes que ir al directorio de al lado mnt no he venido aquí al directorio de dispositivos virtuales de cero de null no particularmente de tiis consolas eh

**[0:00:29]** No soy un usuario nuevo del sistema y Quiero investigar los directorios que hay en el sistema operativo en teoría Aquí están los drivers de todos los dispositivos virtuales y reales del sistema y tengo muchas ganas de conocerlos Oiga oiga está usted ahí no los drivers no están aquí aquí lo que tenemos es la

**[0:00:51]** representación de los dispositivos en forma de fichero es decir las interfaces que enlazan con los drivers del kernel no son archivos regulares a los que puedes estar AC umado a leer y escribir son archivos denominados especiales o archivos de dispositivos Ah de acuerdo veo de todo por aquí me preguntaba si

**[0:01:08]** podría explicarme un poco qué es lo que hay otra vez que se queda sin pilas Hola Ah ah por qué gritas si es usted que que se queda ahí como apagado Ah sí disculpa Es que tengo ausencia sabes cuando ocurre eso es que estoy recibiendo información del kernel aquí

**[0:01:28]** tenemos dos grandes grupos de dispositivos de ficheros dispositivos de caracteres y dispositivos de bloques los de caracteres son todas esas mangueras que ves por ahí están siempre enchufadas y la información va y viene en forma de chorro de bits nonstop Mira prueba no veo que pase nada sí pasa Sí ese que te he dado es el

**[0:01:49]** de la tarjeta de sonido otros ejemplos son puertos paralelos puertos serie ttis para consolas y emuladores y esos que tienen un transformador transformador esto Esto es un bacer esto es porque el otro tipo de dispositivos los de bloes utilizan un caché o un buffer temporal antes de enviar o recibir la información

**[0:02:06]** al dispositivo suelen ser dispositivos de almacenamiento scassi Sata pendrives vale una pregunta Y tú quién eres Yo soy udb un demonio del sistema no no esa clase de demonio estoy en continua comunicación con el kernel que es el que recibe señales físicas externas dispositivos que se conectan o se

**[0:02:24]** desconectan Por ejemplo yo las mapeo a este directorio de y ejecuto las reglas que tengo programadas para ello Mira justo se ha conectado un dispositivo USB creo de aquí el dispositivo de bloques y lo dejo enganchado sdb1 p 32 seguro que viene lleno de virus pero a mí a ver si estamos tranquilitos de una

**[0:02:50]** vez venga enchufar y a desenchufar cosas en el PC me van a volver loco y qué hay detrás de aquella puerta archivos de dispositivos virtuales te los muestro te van a ser más útiles a ti que a mí Anda Quién es el de la foto ese ese es mi

**[0:03:04]** viejo dbfs ya está mayor está obsoleto hasta que yo le sustituí ahora llevo yo negocio familiar Mira este de aquí es cero encantado quieto loco mejor no le toques te llenaría de ceros es lo único que sabe hacer y este de aquí es Random Hola Random 59u 7 z14 pl Qué dice

**[0:03:27]** 699 14 cl 5 q chorradas no ves no se puede hablar con él De nada y este es null es el gran agujero negro lo que cae ahí se pierde para no ser visto nunca más los procesos y usuarios tiran aquí lo que no quieren el punto limpio me viene que ni pintado

**[0:03:47]** Tengo un carro lleno de cosas de las que me quiero deshacer desde hace meses cuidado amigo si caes Ahí se acabó

