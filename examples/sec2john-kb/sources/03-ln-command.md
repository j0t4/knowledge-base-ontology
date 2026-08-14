---
type: "source"
title: "03 LN Command"
description: "El comando ln crea enlaces entre ficheros: el enlace duro (hard link) apunta al mismo inode y el enlace suave (soft link o symlink) apunta al path; un fichero solo se borra cuando desaparecen todas sus referencias, y las opciones son -s, -f, -b, -i, -L, -t y -r."
youtube_id: "7NEPRsNtq_I"
url: "https://www.youtube.com/watch?v=7NEPRsNtq_I"
slug: "03-ln-command"
published: "2023-09-03"
duration: "2:51"
recency_rank: 125
raw: "../raw/03-ln-command.md"
tags: [ln, enlaces, inode, hard-link, soft-link, symlink]
created: "2026-08-08"
updated: "2026-08-08"
---

# 03 LN Command

Resumen del comando ln: crea enlaces o links entre ficheros del sistema (no es el logaritmo neperiano). Para entender lo que es un enlace primero hay que entender lo que es un fichero: en el sistema de ficheros extendidos de Unix, un fichero se representa mediante un inode, una estructura de datos compuesta por dos partes diferenciadas: los metadatos (número de inode, tamaño en bytes, permisos, marcas de tiempo, etc.) y el contenido (una estructura de punteros en memoria con los datos). En su forma básica, ln crea un enlace con el nombre pasado por parámetro que apunta al mismo inode: cualquier acceso o modificación efectuado a través de uno u otro identificador alterará los datos del mismo inode, tanto metadatos como contenido. Un fichero puede tener múltiples enlaces: para ver el número de enlaces se usa stat o ls -l, segunda columna; para encontrar cuáles son los enlaces de un fichero concreto se usa find. Eliminar con rm cualquiera de estos identificadores, incluido el original, no elimina el fichero, ya que este sigue referenciado; cuando se eliminen todas las referencias, el contenido queda huérfano y abandonado, donde acabará probablemente sobreescrito. A este tipo de enlaces se les conoce como hard link o enlace duro. Pero existe otro tipo: los simbólicos, enlace suave o soft link: el objeto apuntado no es el inode sino el identificador del fichero, para entendernos, el path al fichero original; su funcionamiento es muy similar al acceso directo de Windows. Cualquier modificación al fichero original, como borrado, traslado o renombrado, deja como consecuencia el enlace simbólico huérfano, perdido o roto. También se pueden hacer enlaces simbólicos a directorios, pero olvídate de un enlace duro a directorios, están generalmente vetados por el sistema operativo. Opciones: -s crea un enlace simbólico; -f fuerza la sustitución del archivo destino, ojo porque destruye el destino y puedes dejar información sin referencia; -b realiza un backup del fichero destino antes de modificarlo, útil para la opción -f; -i realiza una eliminación del destino interactiva; -L mayúscula resuelve o dereferencia los destinos si estos son enlaces simbólicos (dereference es igual a resolver el enlace primero); -t indica el directorio en el que crear los enlaces; -r crea enlaces relativos a la localización del propio link.

## Concepts covered

- [El inode](../concepts/inode.md)
- [Enlace duro (hard link)](../concepts/hard-link.md)
- [Enlace simbólico (soft link)](../concepts/soft-link.md)

## Entities

- [ln](../entities/tools/ln.md)

## Key moments

- **[0:00:18]** Un fichero es un inode: metadatos + contenido (punteros)
- **[0:00:46]** Múltiples enlaces al mismo inode; ver con stat o ls -l; rm no borra hasta eliminar todas las referencias
- **[0:01:22]** Hard link vs soft link: el suave apunta al path y se rompe con borrado/traslado/renombrado
- **[0:01:37]** Symlinks a directorios sí; hard links a directorios, vetados
- **[0:01:56]** Opciones: -s, -f, -b, -i, -L, -t, -r

## Transcript

[Raw transcript](../raw/03-ln-command.md)
