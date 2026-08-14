---
type: "source"
title: "05: The CD Command"
description: "El comando cd (change directory) cambia el directorio de trabajo: con el tabulador autocompleta, sin argumentos o con ~ va al home, con - al último directorio (variable OLDPWD), con -L sigue enlaces simbólicos y con -P los resuelve; la variable CDPATH permite accesos rápidos desde cualquier lugar."
youtube_id: "xuF1-ldse2c"
url: "https://www.youtube.com/watch?v=xuF1-ldse2c"
slug: "05-the-cd-command"
published: "2023-11-03"
duration: "2:10"
recency_rank: 121
raw: "../raw/05-the-cd-command.md"
tags: [cd, directorio-trabajo, enlaces-simbolicos, oldpwd, cdpath]
created: "2026-08-08"
updated: "2026-08-08"
---

# 05: The CD Command

Resumen del comando cd o change directory, uno de los comandos builtin de las shells más antiguos pero también más utilizados: permite cambiar el actual directorio de trabajo por aquel pasado por parámetro. El árbol de directorios de Linux parte de una raíz y se extiende a medida que se crean directorios anidados unos dentro de otros; cada directorio tiene dos apuntadores en su interior, el punto y el punto punto, que hacen referencia al propio directorio y al directorio padre respectivamente. De este modo, la ruta de un fichero o directorio siempre se puede especificar de forma relativa al directorio de trabajo actual o bien de forma absoluta, o lo que es lo mismo, relativa al directorio raíz. Se usa cd para cambiar de directorio y el tabulador para autocompletar la ruta de destino; cd resuelve la ruta proporcionada antes de cambiar y arroja un error en caso de encontrar problemas. cd sin argumentos o con virgulilla sitúa en el directorio home del actual usuario; cd con guion como argumento sitúa en el directorio en el que se estuvo por última vez: Linux almacena la última ruta empleada por cd en la variable de entorno OLDPWD en base a nuestra navegación. Opciones con respecto a enlaces simbólicos: por defecto cd sigue cualquier enlace simbólico a un directorio que se indique en la ruta destino, equivalente a usar la opción -L; la opción -P indica que no siga los enlaces simbólicos sino que primeramente los resuelva y utilice la estructura física de los directorios. Tip extra: si existen directorios a los que se accede frecuentemente desde diferentes puntos, merece la pena definir la variable de entorno CDPATH, similar a PATH, con rutas absolutas separadas por dos puntos: permitirá que el comando cd busque el destino en esos directorios primero, en lugar de en el directorio de trabajo actual, haciéndolos accesibles desde cualquier lugar.

## Concepts covered

- [El comando cd](../concepts/cd.md)
- [cd con enlaces simbólicos](../concepts/cd-enlaces.md)
- [La variable CDPATH](../concepts/cdpath.md)

## Entities

- [cd](../entities/tools/cd.md)

## Key moments

- **[0:00:25]** El árbol parte de la raíz; cada directorio tiene los apuntadores . y ..
- **[0:00:42]** Rutas relativas y absolutas; el tabulador autocompleta
- **[0:00:57]** cd sin argumentos o con ~ va al home; cd - al último directorio (OLDPWD)
- **[0:01:13]** -L sigue enlaces simbólicos (por defecto); -P los resuelve
- **[0:01:33]** CDPATH: rutas de búsqueda para cd, accesibles desde cualquier lugar

## Transcript

[Raw transcript](../raw/05-the-cd-command.md)
