---
type: "source"
title: "09: Comando LS"
description: "El comando ls lista ficheros y directorios con decenas de opciones combinables: qué ficheros listar (-a, -A, -B, -d, -L, --hide, -R), qué información (-l, -g, -h, -i, -s) y cómo ordenar (-c, -f, -r, -S, -t, -u, -U, -X)."
youtube_id: "-koyGujsJeI"
url: "https://www.youtube.com/watch?v=-koyGujsJeI"
slug: "09-comando-ls"
published: "2024-09-29"
duration: "4:15"
recency_rank: 106
raw: "../raw/09-comando-ls.md"
tags: [ls, listado, opciones, coreutils]
created: "2026-08-08"
updated: "2026-08-08"
---

# 09: Comando LS

Análisis en detalle del comando ls, uno de los más utilizados en Linux. ls lista información sobre ficheros y directorios: por defecto lista el contenido del directorio pasado por parámetro o el directorio local, de forma no recursiva y excluyendo ficheros ocultos; muestra solamente el nombre del fichero, en orden alfabético, y si la salida es al terminal, en una o varias columnas. Las opciones se dividen según el propósito general. Grupo 1, qué ficheros son listados: -a o --all lista todos los archivos incluyendo los ocultos que empiezan por punto; -A o --almost-all, casi todos, igual que -a pero ignora los apuntadores punto y punto punto; -B o --ignore-backups ignora archivos que finalizan con el carácter de virgulilla (algunos comandos generan archivos de backup, como mv); -d o --directory lista el nombre de los directorios como con el resto de ficheros, no su contenido; -L o --dereference: por defecto, si se le pasa un enlace simbólico a un directorio, muestra la información asociada al enlace y no al directorio referenciado, y esta opción resuelve el enlace primero; --hide=patrón ignora ficheros que cumplen un patrón (útil para alias), y en la shell es más útil --ignore=patrón; -R mayúscula lista el contenido de todos los subdirectorios de forma recursiva. Grupo 2, qué información: -l, el mítico formato largo: a cada nombre se le añade el tipo, los permisos, número de links duros, propietario, grupo, tamaño y timestamp; --full-time muestra el tiempo completo; -g o --no-group no muestra el grupo; -h o human-readable muestra los tamaños en unidades comprensibles, potencias de 1024; -i o inode muestra el número del inode; -s solamente el tamaño del fichero a la izquierda del nombre, en bloques de memoria. Grupo 3, ordenar el resultado: -c por ctime o change time; -f salida desordenada y mostrando todo sin colores; -r reverse, al contrario del orden actual (por defecto alfabético); -S por tamaño, más grandes primero; -t por mtime o tiempo de modificación, los más nuevos primero; -u por atime o tiempo de acceso; -U sin orden, por el orden en el que se almacenan en el directorio (útil cuando hay mucho archivo); -X por extensión de fichero alfabéticamente, los sin extensión van primero. Hay dos grupos más, sobre formateo general y de nombres de fichero, que no se tratan.

## Concepts covered

- [El comando ls](../concepts/ls.md)
- [Opciones: qué ficheros lista ls](../concepts/ls-que-listar.md)
- [Opciones: qué información muestra ls](../concepts/ls-que-informacion.md)
- [Opciones: cómo ordena ls](../concepts/ls-ordenar.md)

## Entities

- [ls](../entities/tools/ls.md)

## Key moments

- **[0:00:13]** ls lista el contenido del directorio, no recursivo, sin ocultos, en orden alfabético
- **[0:00:45]** Grupo 1, qué listar: -a, -A, -B, -d, -L, --hide, --ignore, -R
- **[0:02:11]** Grupo 2, qué información: -l formato largo, -g, -h, -i inode, -s tamaño
- **[0:02:50]** Grupo 3, ordenar: -c, -f, -r, -S, -t, -u, -U, -X

## Transcript

[Raw transcript](../raw/09-comando-ls.md)
