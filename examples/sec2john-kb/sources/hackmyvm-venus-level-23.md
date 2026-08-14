---
type: "source"
title: "HackMyVM - Venus - Level 23"
description: "Nivel 23 de HackMyVM Venus: Isabel escondió su contraseña en /etc pero olvidó el nombre del fichero; dict.txt tiene los nombres candidatos y el directorio solo permite atravesar (ejecución sin lectura), así que hay que probar cada nombre para extraer el contenido."
youtube_id: "BFG2-OCon9M"
url: "https://www.youtube.com/watch?v=BFG2-OCon9M"
slug: "hackmyvm-venus-level-23"
published: "2026-01-24"
duration: "3:32"
recency_rank: 27
raw: "../raw/hackmyvm-venus-level-23.md"
tags: [hackmyvm, venus, permisos, find, xargs, ctf]
created: "2026-08-08"
updated: "2026-08-08"
---

# HackMyVM - Venus - Level 23

La usuaria Isabel ha escondido su contraseña en algún fichero dentro de /etc pero no recuerda el nombre; el sistema ofrece un dict.txt con nombres de ficheros candidatos. El directorio tiene permiso de ejecución sin lectura (se puede atravesar pero no listar), por lo que un ls no sirve: hay que probar cada nombre del diccionario. La solución pasa por iterar dict.txt y, para cada nombre candidato, intentar acceder/cortar el fichero (xargs/shreds) hasta localizar el que contiene la contraseña de Isabel y continuar el nivel.

## Concepts covered

- [Directorio de solo ejecución (traversable)](../concepts/permiso-ejecucion-sin-lectura.md)
- [Iterar un diccionario de nombres con xargs](../concepts/iterar-dict-xargs.md)

## Entities

- [HackMyVM](../entities/organizations/hackmyvm.md)

## Key moments

- **[0:00:00]** Objetivo: la password de Isabel escondida en /etc; dict.txt con nombres candidatos
- **[0:00:30]** El directorio es de solo ejecución: se atraviesa pero no se puede listar
- **[0:01:00]** Iterar dict.txt probando cada nombre con xargs
- **[0:02:00]** Cortar los ficheros candidatos hasta dar con el que contiene la contraseña

## Transcript

[Raw transcript](../raw/hackmyvm-venus-level-23.md)
