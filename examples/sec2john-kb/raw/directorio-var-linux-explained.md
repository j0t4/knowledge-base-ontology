---
type: raw-transcript
title: "Directorio /var - Linux Explained"
youtube_id: r8w_pCy77BI
url: https://www.youtube.com/watch?v=r8w_pCy77BI
slug: directorio-var-linux-explained
published: "2025-03-03"
duration: "5:34"
fetched_at: 2026-08-08
immutable: true
---

## Transcript

**[0:00:00]** directorio bar de linus explicado pues hasta aquí Hemos llegado Ay mamá estás bien amigo vamos arriba casi me mato Por qué han puesto una puerta 15 Met de altura los aquí retenidos crecemos verdad chicos por ello en este sistema el administrador ha decidido montar el directorio bar en otra partición para no

**[0:00:33]** tener problemas de espacio Gracias soy user usuario del sistema usuario señor sus órdenes señor eh descanse Bienvenido al directorio bar donde destinan a Los ficheros desgraciados cuyo contenido es variable en concreto estás en el módulo a barlog soy r sislog d soy el demonio que se encarga de recopilar información del

**[0:00:52]** sistema y alimentar a mis chicos ese de ahí es a.log información de seguridad como intentos de login intentos de sudo demmon log traza sobre la actividad de los demonios del sistema W temp registro de cada login kern.log errores y avisos del kernel y sislog el que te ha hecho

**[0:01:09]** de colchón el que almacena todos los mensajes del sistema de forma general Ay Y de dónde sacas datos para toda esta gente estoy conectado a un socket del sistema en dep log en él escriben los procesos en ejecución como aplicaciones o procesos del sistema yo monitoreo ese socket y transfiero la información al

**[0:01:27]** log destino correspondiente ficheros rotación Ah Ah te pasas del tamaño permitido [Música] gordito no no espera no me borres por favor tenemos una cuota que cumplir amigo son órdenes Lo siento Eres otro demonio no soy un proceso ejecutado mediante Chrome mi configuración está en etcl logrotate y solo borras ficheros de este directorio

**[0:02:06]** no también el directorio bar log journal es el otro generador de logs del sistema voy hacia allí de hecho yo me ocupo de pasar por aquí cada cierto tiempo y hacer limpieza voy con usted journal d Llámame jd otro demonio del sistema correcto soy System d journal d un componente de

**[0:02:30]** System d System d Ya decía que te parecías en algo me encargo de recopilar cierta información de log del sistema y agregarla a estos ficheros a ver qué contienes son ficheros en binario No los puedes leer directamente utiliza el comando journal ctl mayo 21 operación sudo usuario user tti 1 a las 2051 Por

**[0:02:54]** aquí todo correcto Volveré la semana que viene Pero entonces hay dos demonios del sistema haciendo lo mismo tú y r sislog por desgracia tenemos que convivir ese Teniente de pacotilla y yo mi información es claramente mejor tiene metadatos está en binario con lo cual es más segura comprime mejor está indexada

**[0:03:10]** y permite búsquedas más rápidas Pruébalo tú mismo mis Fuentes van directamente contra el kernel sislog las de ese otro dependen de un socket en barra de se jacta de que yo no puedo enviar la información por red a un log centralizado no sin razón pero qué más da este sistema es demasiado sencillo no

**[0:03:25]** necesita configurar nada de eso vale e Qué pasa soy un fichero de spool en este directorio se dejan datos para aplicaciones que de alguna forma no requieren un procesamiento inmediato yo por ejemplo soy un archivo spol de impresora contengo datos que se van a imprimir estoy esperando mi turno para

**[0:03:44]** que la impresora más lenta que los procesos del sistema me recupere y me procese y luego pues la verdad que no lo vale ha quedado bastante claro amigo Quién eres tú No mi aplicación me creó durante la primera vez y para evitar perder tiempo en crearme de nuevo me guarda aquí

**[0:04:06]** cuando la aplicación se inicie de nuevo me recuperará ahorrando tiempo y procesamiento y una vez te procese qué ocurre porque el fichero de spool de la celda de al lado tengo algo más de suerte yo en este directorio persisto a un reinicio Ahora si la aplicación decide eliminarme o

**[0:04:21]** sustituir entiendo e amigo te tomas algo anda también hay un directorio tmp en bar qué ocurre con vosotros en caso de reinicio nada en este directorio no se limpian Los ficheros como pasa en barra tmp este local es mucho más seguro y pocos lo conocen ficheros que almacenan el estado

**[0:04:44]** de una aplicación del sistema Exacto yo soy un fichero de Crash del editor emx debio interrumpirse de forma inesperada la edición y aquí quedé estoy escrito a medias luego nadie ha venido a buscarme nunca más buena suerte amigo creo que me he [Música] perdido Chico lleva algo tú qué es eso

**[0:05:10]** que llevas ahí es Mel Por qué no me la dejas un momento aunque te la dejara no podrías usarla es un mando yo primero yo primero quit botar va ser mejor que salga de aquí pero Cómo llego a la puerta ejeca c y desap qué sitio más fatídico

