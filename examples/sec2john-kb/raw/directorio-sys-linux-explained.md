---
type: raw-transcript
title: "Directorio /sys- Linux Explained"
youtube_id: tcabny2S4Qg
url: https://www.youtube.com/watch?v=tcabny2S4Qg
slug: directorio-sys-linux-explained
published: "2025-02-28"
duration: "5:08"
fetched_at: 2026-08-08
immutable: true
---

## Transcript

**[0:00:00]** directorio sis de Linux explicado Hola Oh Hola Me llamo sis soy el sistema de ficheros virtual que habita este directorio y tú quién eres Hola sis soy user nuevo usuario del sistema Oh un nuevo usuario del sistema que grata sorpresa y dime qué necesitas de mí user Estoy visitando los

**[0:00:27]** directorios de la raíz del sistema operativo con la intención de aprender todo lo posible y hoy me tocaba este barra sis qué mono y dime qué quieres que te cuente de este directorio pues por ejemplo Quién eres tú y cuál es tu propósito has dicho que eres un sistema

**[0:00:41]** de ficheros virtual correcto mi nombre completo es sis fs estoy directamente conectada con el kme y mi propósito Es exponer información de dispositivos Hardware sus controladores al espacio de usuario esto lo consigo a través del modelo de dispositivos que ofrece el kernel Pero por qué eres un sistema de

**[0:00:57]** ficheros virtual Yo estoy aquí y lo veo como un sistema ficheros convencional Aunque este es bastante futurista la verdad Ahí está la gracia como interfaz entre el espacio de usuarios y el kernel debo resultar atractiva quiero decir debo parecer habitual para alguien como tú realmente yo controlo este espacio

**[0:01:15]** puedo hacer que parezca cualquier [Música] cosa cómo es esto posible recuerda Soy virtual y resido enteramente en memoria vale del otro lado está El kernel que expone información de Hardware a este lado pero quién consume esta información aquí procesos aplicaciones demonios gente como tú Aunque venís a verme muy

**[0:01:42]** poco udb es uno de los más frecuentes Cómo estás mi reina Hola ud user de visita por aquí ya ves aprendiendo al máximo Y tú a qué vienes pues aparte de visitar a mi pastelito virtual Necesito información del Hardware para crear lo necesario en el directorio de directorio que ya

**[0:02:01]** conoces y vengo a este directorio a buscar la información sobre ese nuevo dispositivo que nos da el kernel para poder crear todo lo necesario en barra de de acuerdo a mis reglas ahí tienes el fichero que buscas Qué rápida eres cuando te lo propones pero siendo virtual y en memoria Cómo es que existes

**[0:02:17]** en la raí del sistema que normalmente se encuentra en un disco duro bueno a ver cómo lo digo como cualquier sistema de ficheros se me puede montar durante el Boot me montan aquí en barra sis tal como indica el fichero etc F stap Pero bueno técnicamente tú como

**[0:02:33]** usuario del sistema podrías montarme en cualquier lugar llevo viniendo a este directorio desde que nos instalaron y jamás me ha dicho una cosa así no sé no ha dicho nada raro Ah otro disco duro externo os dejo que tengo trabajo tortolitos sis y puedes enseñarme tu estructura Uh qué sofoco veamos el

**[0:02:56]** kernel dispone de un modelo de uno objetos dos atributos de esos objetos y tres relaciones entre esos objetos aquí eso se representa en directorios archivos regulares y enlaces simbólicos respectivamente directorio block contiene enlaces simbólicos a cada dispositivo de bloes descubierto en sistema en devices que lo veremos luego

**[0:03:14]** Ah ahí están los Loop donde se montan ficheros que contienen sistemas de ficheros como una ISO para acceder a Su contenido sda es el disco duro y src El lector de CDs correcto directorio Bush contiene sus directorios para cada tipo de Bush registrado en el kernel en nuestro sistema siendo un pc vemos USB

**[0:03:32]** Puerto serie yid pci es casi lo que ofrece la placa madre todos tienen dos directorios devices dispositivos conectados de este tipo con enlace simbólico drivers subdirectorios con los drivers que se han encontrado para cada dispositivo registrado con el tipo de bus aquí hay parámetros de Driver en forma de fichero que pueden ser

**[0:03:48]** alterados puedo escribir en ellos podrías sí mm Class Presenta una categorización de los dispositivos en forma de subdirectorios por ejemplo aquí verás dispositivos de gráficos input impresoras temperatura la mayoría contienen un enlace al dispositivo como vimos antes directorio devices importante aquí se mapean todos los dispositivos físicos descubiertos en los

**[0:04:09]** diferentes tipos de bus del sistema se representan como subordinados como componentes eléctricos físicamente hablando y hay dos excepciones dispositivos de plataforma que son periféricos inherentes a la plataforma particular como aquellos conectados por Puerto serie los antiguos floy y dispositivos del sistema que no son periféricos pero sí componentes

**[0:04:28]** esenciales considerados por el el kernel como objeto por ejemplo la cpu directorio module contiene subdirectorios de cada módulo cargado en el kernel palabras mayores y directorio Power que contiene la información del sistema de alimentación Los ficheros disc y State indican qué estados son soportados por el sistema hay más

**[0:04:46]** directorios pero estos son los esenciales increíble Qué cantidad de información eres un sistema de ficheros super completo Gracias y ahora que te he enseñado yo mi estructura me preguntaba si tú podrías enseñar [Música] tuya no sé muy bien Qué es lo que acaba de pasar

