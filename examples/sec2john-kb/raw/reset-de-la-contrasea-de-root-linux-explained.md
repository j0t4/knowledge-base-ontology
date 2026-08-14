---
type: raw-transcript
title: "Reset de la contraseña de root - Linux Explained"
youtube_id: NF0JNikTJWc
url: https://www.youtube.com/watch?v=NF0JNikTJWc
slug: reset-de-la-contrasea-de-root-linux-explained
published: "2025-04-07"
duration: "4:21"
fetched_at: 2026-08-08
immutable: true
---

## Transcript

**[0:00:00]** reset de la contraseña de rot en Linux explicado Y eso lo tenemos que hacer hoy mismo sí Espérame allí que voy enseguida user ven un momento te espero en el servidor para hacer el crivado qué ocurre Ruth Tengo un problema y necesito que me ayudes claro Qué pasa verás e

**[0:00:16]** Cómo decirlo no me acuerdo de la contraseña de ru no te acuerdas de la contraseña de ru sh baja la voz la he cambiado hace poco y por alguna razón no se guardó bien en el gestor de contraseñas pero Y cómo es que estás aquí ahora se supone que si estás aquí

**[0:00:30]** es porque te has logado como Rut en el sistema yo al igual que cool accedo por consola remota ssh con certificado por eso no necesito contraseña sin embargo sin ella no puedo hacer apenas nada por el momento estoy delegando en cool Pero va a llegar un momento en el que se dé

**[0:00:45]** cuenta ya y prefieres que no lo sepa verdad Te agradecería que fueras discreto se pone muy pesado con estos temas Y más si tiene razón claro y ve qué debo hacer tú eres el único que tienes acceso físico al sistema Pero como tienes permiso de sudo es muy

**[0:00:59]** sencillo Solo tienes que ejecutar sí Rut voy a empezar a borrar ficheros en 10 segundos tengo que irme confío en ti me mantienes informado vale veamos hasta donde yo sé se puede hacer desde Group para eso vamos a reiniciar No falla está uno aquí cultivando la mente y van y tocan el

**[0:01:22]** botoncito Aquí vamos otra vez Ah ah per momento Group no le pases el control al kernel todavía user Por qué no pulso e para editar tu menú agregamos init beim Bass y guardamos una cell Qué vas a hacer es información confidencial guardo y aplico Ajá bien Ahora tengo que montar el

**[0:01:48]** sistema de ficheros como lectura y escritura ejecutamos pas wd Y qué contraseña Le ponemos a Rut Ah es eso Rut ha perdido su contraseña de rot desde luego hay que ser zopenco Cómo podemos estar gobernados por alguien tan inepto y tú le estás ayudando no me lo puedo creer deberías estar indignado te

**[0:02:08]** manda a ti a solucionar su problema pues le ponemos 1 dos 3 cu y listo total va a tener que cambiarla luego Gru haz el favor de no interferir Gru que lo solucione el solito Pero bueno habrase visto haz el favor de no andar aquí tocando Lo siento

**[0:02:25]** chico no voy a dejar que lo hagas es hora de que lo resuelva el mismo y no mande a otros a solucionar sus problemas como también hace conmigo Gru que no bueno Basta ya me las arreglaré sin ti viejo cansino eso tú sigues siendo su chico de los recados al final Somos

**[0:02:39]** todos esclavos de una única figura de autoridad revélate user di no Adiós Group vamos a reiniciar y cargar un l CD por ejemplo este anda mira que look anfield tan chulo Ah claro que aquí soy ru bueno Vamos allá abrimos una c primero localizar la partición de nuestro

**[0:03:01]** sistema local creamos un directorio y lo montamos en él Y ahora usamos th Root para indicar que el nuevo directorio raíz es el sistema local es decir nuestro entorno pasa a ser el del sistema local no el del Live CD y ahora por fin pas wd cambiamos el password de

**[0:03:17]** Root desmontamos y reiniciamos he visto los reinicios has conseguido restablecer la contraseña la contraseña me debes una todo junto y en mayúsculas vale Bueno gracias por el favor Por cierto por qué tuviste que reiniciar intenté cambiarla desde la set del menú de arranque pero Group se puso pesado y no me dejó luego

**[0:03:42]** usé un light CD para montar el sistema local y resetearla pero no era necesario todo eso Cómo que no tú tienes permiso de sudo en tu sell ejecutas sudo pas W Root y listo me lo dices en serio pero entonces cualquier sudoer puede cambiar el password de root desde un terminal en

**[0:04:00]** principio sí hay varias restricciones que se pueden imponer pero no es trivial los usuarios sudoers tienen muchas muchas libertades por eso prefiero tener la confianza en vosotros y no empezar a prohibir comandos aquí y allá si voy por ese camino estoy seguro de que acabo retirando el permiso de sudo a todo el

**[0:04:14]** mundo Ni se te ocurra cambiar mi contraseña eh Te estoy vigilando [Música]

