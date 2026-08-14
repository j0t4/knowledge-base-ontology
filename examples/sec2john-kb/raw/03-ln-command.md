---
type: raw-transcript
title: "03 LN Command"
youtube_id: 7NEPRsNtq_I
url: https://www.youtube.com/watch?v=7NEPRsNtq_I
slug: 03-ln-command
published: "2023-09-03"
duration: "2:51"
fetched_at: 2026-08-08
immutable: true
---

## Transcript

**[0:00:02]** Comando Ln para los que habéis estudiado matemáticas Ln como su propio nombre indica sirve para hacer el logaritmo neperiano de un número pasado por parámetro por consola El Comando Ln crea enlaces o links entre ficheros del sistema Pero para entender lo que es un enlace a un fichero primero

**[0:00:18]** hay que entender lo que es un fichero un fichero en el sistema de ficheros extendidos de unix se representa mediante un inode que es una estructura de datos compuesta por dos partes diferenciadas los metadatos que incluyen el número de linode tamaño en bytes permisos marcas de tiempo etc y el

**[0:00:32]** contenido que es una estructura de punteros en memoria los datos del mismo en su forma básica El Comando Ln crea un enlace con el nombre pasado por parámetro que apunta al mismo y no de cualquier acceso o modificación efectuado a través de uno u otro identificador alterará los datos del

**[0:00:46]** mismo y node tanto metadatos como contenido un fichero puede tener múltiples enlaces para ver el número de enlaces de un fichero concreto usa stat o con ls menos l segunda columna para encontrar Cuáles son los enlaces que tiene un fichero concreto usa find de la siguiente manera eliminar mediante RM

**[0:01:03]** cualquiera de estos identificadores incluido el original no elimina el fichero ya que este sigue referenciado cuando se eliminen todas las referencias el contenido queda huérfano y abandonado en el metaverso del sistema de ficheros donde acabará probablemente sobre escrito a este tipo de enlaces se le conoce por hard link o enlace duro

**[0:01:22]** Pero existe otro tipo de enlaces llamados simbólicos enlace suave o soft link este ya es una mejor se diferencia del anterior en que el objeto apuntado no es el inode sino el identificador del fichero para entendernos el Paz Al fichero original y su funcionamiento es muy similar al acceso directo que

**[0:01:37]** conocemos de Windows cualquier modificación al fichero original como borrado traslado renombrado Deja como consecuencia el enlace simbólico huérfano perdido o roto otro por cierto también se pueden hacer enlaces simbólicos a directorios pero olvídate de un enlace duro están Generalmente más vistos por el sistema operativo os resumo todas las opciones

**[0:01:56]** interesantes usa menos s para crear un enlace simbólico no lo uses para crear un enlace duro menos F para forzar sustitución del archivo destino ojo porque destruye el destino y puedes dejar información sin referencia usa menos B para realizar un backup del fichero destino antes de modificarlo Útil para la opción menos F usa menos si

**[0:02:13]** para realizar una eliminación del destino interactiva usa menos l mayúscula para resolver o de referenciar los destinos si Estos son enlaces simbólicos recuerda did reference es igual a resolver el enlace primero usa menos t para indicar el directorio en el que crear los enlaces usa menos r para crear enlaces relativos

**[0:02:35]** a la localización del propio link y para terminar hacer un hard like o un soft like depende de lo intenso que pulséis vuestra pantalla del móvil tampoco os paséis porque esto me ayuda mucho a seguir creando este tipo de contenido chao

