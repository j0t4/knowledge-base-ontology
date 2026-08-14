---
type: "source"
title: "CmdChallenge 6"
description: "CmdChallenge 6: crear un fichero vacío llamado Take_the_command_challenge, con touch (la opción natural) o con alternativas como ':', 'true', una redirección vacía, echo -n o cp /dev/null."
youtube_id: "UEQVdao3R08"
url: "https://www.youtube.com/watch?v=UEQVdao3R08"
slug: "cmdchallenge-6"
published: "2023-11-09"
duration: "1:24"
recency_rank: 118
raw: "../raw/cmdchallenge-6.md"
tags: [cmdchallenge, touch, redireccion, fichero-vacio]
created: "2026-08-08"
updated: "2026-08-08"
---

# CmdChallenge 6

Resolución de CmdChallenge 6 (nivel ballena): crear un fichero vacío llamado Take_the_command_challenge en el directorio actual. Primera opción con touch: touch sirve para cambiar los timestamps de un fichero, pero si el archivo no existe crea ese fichero vacío: touch Take_the_command_challenge. Segunda opción: los dos puntos ':': significan no hacer nada, es el comando vacío de bash, y con redirección ': > fichero' también funciona. Más opciones: la palabra 'true' también funciona directamente con redirección; una redirección sin indicarle nada por delante y el nombre del fichero vacío también funciona; podemos utilizar echo -n para quitar el final de línea — recordemos que no queremos que contenga nada el fichero — y redirigir al fichero; y por último cp /dev/null fichero también debería funcionar. Todas estas últimas opciones se vieron en un vídeo reciente.

## Concepts covered

- [Crear un fichero vacío con touch](../concepts/touch-vacio.md)
- [Redirecciones para crear ficheros vacíos](../concepts/redireccion-vacia.md)

## Entities

- [CmdChallenge](../entities/organizations/cmdchallenge.md)

## Key moments

- **[0:00:20]** touch: si el archivo no existe, crea el fichero vacío
- **[0:00:49]** ':', 'true' y la redirección vacía crean el fichero vacío
- **[0:01:09]** echo -n con redirección y cp /dev/null también funcionan

## Transcript

[Raw transcript](../raw/cmdchallenge-6.md)
