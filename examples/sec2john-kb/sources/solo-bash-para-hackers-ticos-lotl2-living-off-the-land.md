---
type: "source"
title: "Solo Bash para hackers éticos - LOTL2 - Living off the land"
description: "Stream (LOTL2) que demuestra ataque 'living off the land' a una máquina 'páramo' sin herramientas (solo bash y comandos base): descubrimiento de red, crawling, diccionario personalizado, fuerza bruta y fuzzing para capturar tres flags."
youtube_id: "NjQ_ldajU6c"
url: "https://www.youtube.com/watch?v=NjQ_ldajU6c"
slug: "solo-bash-para-hackers-ticos-lotl2-living-off-the-land"
published: "2026-04-12"
duration: "2:04:20"
recency_rank: 14
raw: "../raw/solo-bash-para-hackers-ticos-lotl2-living-off-the-land.md"
tags: [bash, living-off-the-land, hacking-etica, fuzzing, crawler, curl]
created: "2026-08-08"
updated: "2026-08-08"
---

# Solo Bash para hackers éticos - LOTL2 - Living off the land

Directo colaborativo (sec2john + PantaSec) con un laboratorio automatizado con Vagrant de dos máquinas VirtualBox, donde la máquina atacante es un 'páramo' sin herramientas (571 binarios en /usr/bin vs >1000 normal; sin nmap, nc, python, hydra). Objetivo: tres flags en un servidor web intranet de Acero Corp. Técnicas solo-bash: (1) descubrimiento del objetivo mediante tabla ARP (ip neigh), grep -R de la subred por el sistema excluyendo /sys /proc /dev /run, hallazgo del script check_intranet con IP y puerto, y escáner de puertos con /dev/tcp y un for con timeout; (2) parsing de HTML con sed, funciones en bash (w_raw, w_clean) con export -f y .bashrc, expansión de variables; (3) enumeración de usuarios registrados iterando el registro (regcheck) con curl POST y colores ANSI; (4) crawler propio con cola y fichero de URLs (head, sed -i, sort -u, grep -qx); (5) generación de diccionario con sed/tr, limpieza de signos de puntuación con regex (^...$), fuerza bruta al login con while read; (6) fuzzing con SecLists raft-small-words (43k rutas) discriminando por curl -w '%{http_code}' y encontrando /deptest; (7) contraseña de admin oculta en un comentario HTML que el diccionario no capturó. Captura las tres flags: Elena (galeón2026), DevOps (shadowdebt2026) y admin (calle 23 st. madrid). Cierra con reflexiones: sed no es infalible, paralelización con &, y la IA para scripting.

## Concepts covered

- [Living off the land](../concepts/living-off-the-land.md)
- [Descubrimiento del objetivo con grep -R](../concepts/discovery-con-grep.md)
- [Escáner de puertos con /dev/tcp](../concepts/escaneo-devtcp.md)
- [Funciones y entorno de bash](../concepts/funciones-bash.md)
- [Crawler en bash con cola](../concepts/crawler-propio.md)
- [Diccionario de contraseñas desde la web](../concepts/diccionario-personalizado.md)
- [Fuerza bruta al login con while read](../concepts/fuerza-bruta-login.md)
- [Fuzzing de rutas con http_code](../concepts/fuzzing-http.md)
- [Comentarios HTML como información oculta](../concepts/comentarios-html.md)

## Entities

- [curl](../entities/tools/curl.md)
- [sed (stream editor)](../entities/tools/sed.md)
- [SecLists](../entities/tools/seclists.md)
- [Vagrant](../entities/tools/vagrant.md)
- [VirtualBox](../entities/tools/virtualbox.md)
- [Gobuster](../entities/tools/gobuster.md)
- [PantaSec](../entities/people/pantasec.md)

## Key moments

- **[0:04:11]** El páramo: máquina sin herramientas; living off the land; laboratorio con Vagrant
- **[0:08:56]** Welcome script: witch confirma que no hay nmap, nc, python ni hydra; solo 571 binarios en /usr/bin
- **[0:10:18]** Descubrir el objetivo: ip neigh (tabla ARP) y grep -R de la subred excluyendo /sys /proc /dev /run
- **[0:13:30]** Hallazgo del script check_intranet con IP y puerto del servidor web
- **[0:16:22]** Escáner de puertos con /dev/tcp y for secuencial con timeout
- **[0:25:11]** curl al servidor: web corporativa Acero Corp; sed para limpiar HTML; funciones w_raw y w_clean con export -f
- **[0:43:10]** Enumeración de usuarios: login y registro; iterar regcheck para ver quién está dado de alta
- **[0:48:07]** Script regusers.sh: expansion de comandos $( ), for, if con colores ANSI; 3 usuarios con password
- **[0:57:09]** Crawler propio: cola + fichero de URLs únicas (grep -oP 'href="\K[^"]*', head, sed -i, sort -u)
- **[1:19:29]** Diccionario personalizado con sed y tr, limpieza con regex de inicio/fin de string
- **[1:27:43]** Fuerza bruta al login con while read + brace expansion; FLAG 1: Elena (galeón2026)
- **[1:34:15]** Fuzzing con SecLists raft-small-words discriminando por http_code; encuentra /deptest; FLAG 2: DevOps (shadowdebt2026)
- **[1:47:22]** La contraseña de admin estaba en un comentario HTML que el diccionario no procesó; FLAG 3

## Transcript

[Raw transcript](../raw/solo-bash-para-hackers-ticos-lotl2-living-off-the-land.md)
