---
type: "source"
title: "Directorio /tmp - Linux Explained"
description: "Sketch que explica /tmp: la cloaca del sistema donde acaba la basura de usuarios y procesos, un directorio con apenas limitaciones de permisos que se limpia en cada reinicio, por lo que nadie quiere dejar allí nada valioso."
youtube_id: "ZS5tczbBePA"
url: "https://www.youtube.com/watch?v=ZS5tczbBePA"
slug: "directorio-tmp-linux-explained"
published: "2025-02-10"
duration: "3:06"
recency_rank: 59
raw: "../raw/directorio-tmp-linux-explained.md"
tags: [tmp, directorios, permisos, temporal]
created: "2026-08-08"
updated: "2026-08-08"
---

# Directorio /tmp - Linux Explained

El usuario visita /tmp, el directorio donde te encuentras todo tipo de cosas: en general es la cloaca donde acaba toda la basura del sistema — archivos abandonados por usuarios o procesos que vinieron, trabajaron y nunca más regresaron. ¿Por qué ocurre? Los permisos del directorio: apenas hay limitaciones (es escribible por todos), así que es un sitio atractivo para usuarios del sistema, pero también un lugar inseguro. La clave: en cada reinicio del sistema se limpia todo; los ficheros que viven allí dependen de los usuarios para todo, sobre todo para salir. En la trama, un fichero de limpieza intenta que el usuario se lo lleve; se menciona que preparar un reinicio dará 'otro chispazo' y que los ficheros de /tmp no quieren quedarse porque saben que tras el reinicio se van a perder.

## Concepts covered

- [/tmp](../concepts/directorio-tmp.md)
- [La limpieza en cada reinicio](../concepts/reinicio-limpieza.md)

## Entities


## Key moments

- **[0:00:51]** /tmp: la cloaca del sistema, archivos abandonados por usuarios y procesos
- **[0:01:09]** Permisos del directorio: apenas hay limitaciones; atractivo para todos
- **[0:02:25]** El reinicio lo limpia todo: los ficheros de /tmp no quieren quedarse

## Transcript

[Raw transcript](../raw/directorio-tmp-linux-explained.md)
