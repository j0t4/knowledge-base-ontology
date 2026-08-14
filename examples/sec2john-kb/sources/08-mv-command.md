---
type: "source"
title: "08: MV Command"
description: "El comando mv renombra o traslada ficheros y directorios: el origen debe existir siempre y el resultado (renombrado o traslado) depende del tipo del destino; opciones -i, -f, -n, -b y -S."
youtube_id: "C1yx1pmp2so"
url: "https://www.youtube.com/watch?v=C1yx1pmp2so"
slug: "08-mv-command"
published: "2024-09-15"
duration: "1:57"
recency_rank: 114
raw: "../raw/08-mv-command.md"
tags: [mv, mover, renombrar, ficheros, directorios]
created: "2026-08-08"
updated: "2026-08-08"
---

# 08: MV Command

Resumen del comando mv: renombra o traslada ficheros y directorios, es el comando que se usa para cambiar el nombre a un fichero o trasladarlo de un directorio a otro. En su forma más sencilla, mv recoge un origen y un destino: el origen, uno o más argumentos como ficheros o directorios, debe existir siempre, mientras que el destino puede existir o no existir como fichero o directorio; el resultado final de la operación — renombrado o traslado — se ve afectada por esta sustancia. Si el origen es un fichero y el destino es un fichero que no existe, la operación realizada es un renombrado del origen; sin embargo, si este fichero existe, estamos renombrando el origen y perdiendo el contenido del fichero existente: ojo porque nos quedamos sin el fichero destino. Si tanto el origen como el destino son directorios ocurre algo parecido: para un directorio que no existe se renombra el directorio origen, y para uno existente se traslada el directorio origen al interior del directorio destino. De forma parecida, si el origen es un fichero y el destino un directorio existente, el fichero se traslada al interior del directorio; si el origen es un directorio y el destino un fichero existente, obtendremos un error, ya que el pobre mv no sabe muy bien qué hacer con eso. Opciones interesantes: -i realiza sobreescritura de forma interactiva, preguntando primero por confirmación si se da el caso; -f o --force lo contrario, no pregunta en caso de sobreescritura, a las bravas; -n o --no-clobber no sobreescribas un fichero existente; -b o --backup crea un backup por cada archivo destino existente (-b no acepta argumentos mientras que --backup sí); -S cambia el sufijo del backup, que por defecto es la virgulilla.

## Concepts covered

- [El comando mv](../concepts/mv.md)
- [Opciones de mv](../concepts/mv-opciones.md)

## Entities

- [mv](../entities/tools/mv.md)

## Key moments

- **[0:00:18]** mv recoge un origen (debe existir) y un destino (puede o no existir)
- **[0:00:34]** Fichero a fichero inexistente: renombrado; a fichero existente: se pierde el contenido del destino
- **[0:00:51]** Directorios: inexistente se renombra, existente se traslada al interior
- **[0:01:07]** Directorios a fichero existente: error
- **[0:01:22]** Opciones: -i interactivo, -f forzar, -n no sobreescribir, -b backup, -S sufijo

## Transcript

[Raw transcript](../raw/08-mv-command.md)
