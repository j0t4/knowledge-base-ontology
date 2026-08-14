---
type: raw-transcript
title: "Directorio /lib - Linux Explained"
youtube_id: Kl47qL5OYCI
url: https://www.youtube.com/watch?v=Kl47qL5OYCI
slug: directorio-lib-linux-explained
published: "2025-02-19"
duration: "3:53"
fetched_at: 2026-08-08
immutable: true
---

## Transcript

**[0:00:00]** directorio lip de Linux explicado aj [Música] Wow venga Qué haces ahí parado un usuario del sistema Este es el directorio lip No aquí se almacenan las librerías del sistema sino todas no todas Pero así es qué es lo que buscas Explícame por favor qué hay aquí Y por

**[0:00:30]** qué es útil a ver chaval Me encantaría darte un tour turístico pero aquí tenemos más trabajo que los registros de una cpu eh pero Quiénes son estos que vienen a sacar un libro son clientes procesos que acaban de ejecutarse son comandos binarios o cualquier cosa que gente como

**[0:00:46]** tú y otros procesos Ejecutan en el sistema Ah y tú eres el bibliotecario qué majadería mi nombre completo es l del Linux so2 aunque se me conoce como LD the loader soy quien se encarga de encontrar las librerías necesarias para que estos clientes puedan ejecutarse correctamente ya que tienen dependencia

**[0:01:03]** de ellas esas librerías son ficheros que están almacenados en este directorio como puedes comprobar sin mí el 90 por de estos clientes no podría ni empezar y qué tipo de librerías tienes por aquí hay dos tipos de librerías diferenciadas librerías estáticas aquellas con extensión punto a que en realidad son

**[0:01:19]** contenedores de objetos con extensión pun o y las librerías dinámicas con extensión soo Deer object las más comunes se cargan en memoria antes de que el proceso haga uso de ellas cuando más de un proceso la requiere Pues ya están en memoria y no hace falta hacer nada más ambos objetos son considerados

**[0:01:37]** elfs elfos No qué elfon y qué gaita elf formato ejecutable executable and linkable format cuando se crea un ejecutable sus dependencias pueden ser estáticas o dinámicas si son estáticas solo hago falta una vez como para este señor me están compilando de forma estática y me han dicho que venga aquí

**[0:01:56]** le hago una fotocopia de las librerías que necesita y se las lleva dentro es autónomo para todo la desventaja es que será un fichero de mayor tamaño y no podrá actualizarse de forma sencilla por el otro lado si son dependencias dinámicas vendrán a buscarlas en el momento en el que se

**[0:02:13]** ejecuten solo en ese preciso momento yo se las enlazo y a funcionar ventajas recurso compartido por varios procesos actualizable en tiempo real desventaja que a mí me matan a trabajar entonces las librerías estáticas se enlazan en tiempo de compilación y las librerías dinámicas en tiempo de ejecución e quila

**[0:02:32]** vamos a hacer una prueba voy a ejecutar pwd adelante mira lo que necesita ya está cargado en la memoria del sistema con lo cual le doy las direcciones de memoria y punto ojo yo creía que estaba en barra lip Por qué me dice que estamos en user lip barra Li está un poquito obsoleto

**[0:02:55]** los sistemas de Linux Modern se enlazan barra le a user le donde podrás encontrar una pletora de librerías de diferentes Fuentes como las provenientes de aplicaciones instaladas por los usuarios vale Y ahora voy a ejecutar Tri Maldito seas ahora tengo que levantarme e ir a buscar lo que me falta

**[0:03:13]** vamos a ver columna c estante 354 Y cómo sabes dónde tienes que buscar en etcl lso.com están los directorios donde puedo buscar Ah pero no están todas las librerías en este directorio no también están user local lif bar lif user l 32 y L 64 para librerías dependientes de la

**[0:03:33]** arquitectura una vez las tengo las Cargo en memoria para este proceso y para cualquier otro que venga después y le doy las direcciones de memoria donde están y a funcionar se viene el resultado alguna cosa más mozo

