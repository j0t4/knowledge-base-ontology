---
type: "source"
title: "Directorio /usr - Linux Explained"
description: "Sketch que explica /usr (Unix System Resources): el directorio más grande del sistema, con los ejecutables, bibliotecas, datos de solo lectura y manuales; /usr/local para software instalado por el administrador, y en sistemas Debian /bin y /lib son enlaces simbólicos a /usr."
youtube_id: "CnHgglV144U"
url: "https://www.youtube.com/watch?v=CnHgglV144U"
slug: "directorio-usr-linux-explained"
published: "2025-03-19"
duration: "5:44"
recency_rank: 45
raw: "../raw/directorio-usr-linux-explained.md"
tags: [usr, directorios, fhs, bin, lib, man, local]
created: "2026-08-08"
updated: "2026-08-08"
---

# Directorio /usr - Linux Explained

El usuario visita /usr guiado por man. Aclaraciones clave: /usr no significa 'usuario' sino Unix System Resources; es con diferencia el directorio que más ocupa y uno de los más importantes, con ejecutables, binarios, herramientas, utilidades y manuales. En sistemas basados en Debian, /lib y /bin son enlaces simbólicos a /usr/lib y /usr/bin. Todo pertenece a root, es de solo lectura o ejecución, con ficheros estáticos de la distribución; lo variable va a /var. Subdirectorios: /usr/share (datos de solo lectura compartidos, como wordlists, organizados por aplicación), /usr/share/man (páginas del manual, secciones 1-8 por idioma), /usr/local (software instalado por el administrador, con estructura similar a la raíz: etc, lib, bin, sbin, para no interferir con las actualizaciones del software de la distribución), /usr/include (librerías de C), /usr/libexec (binarios internos), /usr/src (código fuente de referencia) y /usr/games.

## Concepts covered

- [/usr: Unix System Resources](../concepts/directorio-usr.md)
- [/usr/local: software del administrador](../concepts/usr-local.md)
- [/usr/share y /usr/share/man](../concepts/usr-share.md)

## Entities

- [man](../entities/tools/man.md)

## Key moments

- **[0:00:23]** /usr: Unix System Resources, no 'usuario'; el directorio que más ocupa
- **[0:00:58]** En Debian, /lib y /bin son enlaces simbólicos a /usr/lib y /usr/bin
- **[0:01:13]** Todo pertenece a root; solo lectura o ejecución; lo variable va a /var
- **[0:02:36]** /usr/share: datos de solo lectura (wordlists); /usr/share/man secciones 1-8
- **[0:03:29]** /usr/local: software del administrador, estructura propia para no interferir con actualizaciones
- **[0:04:06]** Otros: /usr/include, /usr/libexec, /usr/src, /usr/games

## Transcript

[Raw transcript](../raw/directorio-usr-linux-explained.md)
