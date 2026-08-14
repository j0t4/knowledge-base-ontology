---
type: raw-transcript
title: "Directorio /run - Linux Explained"
youtube_id: wZ6dTniKQgA
url: https://www.youtube.com/watch?v=wZ6dTniKQgA
slug: directorio-run-linux-explained
published: "2025-03-16"
duration: "3:29"
fetched_at: 2026-08-08
immutable: true
---

## Transcript

**[0:00:00]** directorio ram de Linux explicado vosotros dos Qué pasa que estáis en todas partes o qué Linux es solo vuestro no no pero somos agentes importantes del sistema y con mucho estilo a ver tan importantes que sois explicarme Qué es este directorio rank y por qué es necesario rank contiene la

**[0:00:21]** información que describe el sistema desde que ha sido cargado Y qué tipo de información es esa información generada en tiempo de ejecución desde hace algunos años los programas que se inician muy al principio del arranque como sistem de o yo necesitamos un sitio donde escribir algunas cosas pero en ese

**[0:00:36]** punto del arranque no está montado todo el árbol de directorios para escritura solo unos pocos directorios y no existe un lugar adecuado donde guardar información del Run Time del sistema de modo que cada uno se las apañaba donde podía te acuerdas sis andábamos utilizando barra dep y metiendo los

**[0:00:50]** datos en cajones ocultos por allí por donde se podía con el caos del cableado que tienes allí era una auténtica locura otro lugar empleado ha sido bar Ram pero por las mismas puede estar disponible tarde en el arranque ya que puede estar montado en un sistema de ficheros

**[0:01:04]** diferente de hecho ubuntu montaba barra bar rank como sistema de ficheros temporal antes que bar devian sin embargo montaba lip init rw en resumidas cuentas cada uno lo hacía de una manera con chapuco de tres pares de narices y por eso se creó ran como directorio de primer nivel correcto ran ahora es un

**[0:01:24]** sistema de ficheros temporal que almacena información en tiempo de ejecución que puede o no puede ser necesario sal arla pronto en el proceso de arranque Qué es un sistema de ficheros temporal un sistema de ficheros residente en memoria virtual en lugar de guardarse ficheros en el disco duro de

**[0:01:39]** la forma en la que estás acostumbrado se guardan en memoria vale Pero qué se guarda aquí exactamente por ejemplo información de programas como Network manager dispositivos un resolve.com muy inicial estado de la red información mía de System de Info journal información automáticamente generada información generada por ud dispositivos del

**[0:01:59]** Hardware del sistema cosillas directorio Run user donde se crea un subdirectorio con el uid del usuario es usado por los diferentes servicios del usuario concreto como decf puls System d etcétera que necesitan un lugar para sus ficheros de lock y sockets hay tantos directorios como usuarios estén logados

**[0:02:16]** en el sistema ficheros con extensión pid que exponen en su contenido el pid del proceso concreto por ejemplo Ram chrom d. pid muestra el pid del demonio crond d Y entonces qué ocurre con los directorios que se usaban antiguamente como bar Run bar Run y barlock siguen existiendo por retrocompatibilidad pero

**[0:02:34]** están desviados mediante enlace simbólico a Barra Run no vas a poder abrir esa puerta por la fuerza antes aquí se podía entrar y había ficheros sí ficheros de lock entre otros que marcan recursos ocupados del sistema si lo han cambiado es por alguna razón Puede que sea la única forma de

**[0:02:55]** salir de este maldito directorio Vale y una cuestión siendo ran un sistema de ficheros temporal qué ocurre cuando hay un reinicio del sistema Pues que se desmonta se va todo al y cuando se inicia de nuevo el sistema tenemos que volver a empezar es lo que hay no existe persistencia Todo

**[0:03:11]** lo que hay aquí es volátil y reside en [Música] [Aplausos] memoria qué demonios

