---
type: "source"
title: "Bash only for ethical hackers: using the system against itself"
description: "Directo de ethical hacking: con solo bash en una máquina Linux restringida (sin nmap, sin telnet, sin herramientas de red), se construye un escáner de puertos artesanal que escanea la subred, descubre un servidor web, filtra robots.txt y encuentra recursos expuestos."
youtube_id: "4TZLbhAFbIg"
url: "https://www.youtube.com/watch?v=4TZLbhAFbIg"
slug: "bash-only-for-ethical-hackers-using-the-system-against-itself"
published: "2026-02-02"
duration: "43:53"
recency_rank: 26
raw: "../raw/bash-only-for-ethical-hackers-using-the-system-against-itself.md"
tags: [bash, ethical-hacking, living-off-the-land, escaneo, dev-tcp, curl, ctf]
created: "2026-08-08"
updated: "2026-08-08"
---

# Bash only for ethical hackers: using the system against itself

Escenario: el atacante (guest) entra por SSH a una máquina Linux muy capada — no hay nmap, ni telnet, ni ping, solo herramientas base (grep, awk, sed, curl/wget). Objetivo: escanear la subred interna 192.168.56.0/24 buscando hosts explotables. Con /dev/tcp/IP/puerto desde bash se abre un socket TCP artesanal para comprobar si el puerto 22 responde; primero en un for secuencial (lento), luego con subshells en background (&) y wait para paralelizar 254 IPs. Se añade timeout por host, se amplía a más puertos (21, 22, 23, 25, 53, 80, 443, 3306, 8080) en dos fases, y se hace el escaneo menos ruidoso con sleep aleatorio (RANDOM % 5) para evitar patrones detectables. Encontrado el host 192.168.56.96 con el puerto 80 abierto: curl -I revela Python web server y un mensaje tipo robots.txt. Con una cadena grep + cut + awk + sed se extraen los 203 paths de robots.txt a un wordlist, y un script while read + curl -o /dev/null -w '%{http_code}' filtra los paths con códigos interesantes (200, 301, 400, 500). Resultado: /backup (index of con db.sql y users.txt), /hidden (flag), y /cgi-bin/status con un parámetro cmd que ejecuta comandos (id, whoami) como root — quedando la inyección de comandos como material para otro directo.

## Concepts covered

- [/dev/tcp: sockets TCP desde bash](../concepts/dev-tcp.md)
- [Escáner de puertos artesanal en bash](../concepts/escaneo-puertos-bash.md)
- [Paralelismo con subshells en background](../concepts/paralelismo-bash.md)
- [bash -c y variables de bash](../concepts/bash-c.md)
- [Reconocimiento con robots.txt](../concepts/robots-txt-recon.md)
- [Parsear con grep, cut, awk y sed](../concepts/parsing-bash.md)
- [curl como herramienta de recon](../concepts/curl-bash.md)
- [Expansión de llaves](../concepts/expansion-llaves.md)

## Entities

- [Bash](../entities/tools/bash.md)
- [curl](../entities/tools/curl.md)
- [Nmap](../entities/tools/nmap.md)

## Key moments

- **[0:00:00]** Contexto: máquina Linux restringida, sin herramientas; living off the land con bash
- **[0:04:20]** Crear scan.sh con shebang /usr/bin/env bash y función usage
- **[0:10:00]** /dev/tcp: abrir socket TCP con bash para comprobar puertos
- **[0:12:40]** For con expansión de llaves {1..254} para barrer la subred
- **[0:16:20]** Paralelizar con subshells en background (&) y wait
- **[0:18:10]** Ampliar a más puertos (21, 22, 23, 25, 53, 80, 443, 3306, 8080) en dos fases
- **[0:21:50]** Evitar detección: sleep aleatorio con RANDOM para romper patrones
- **[0:24:00]** Descubierto el puerto 80 en .96; curl -I: Python web server y pista de robots.txt
- **[0:26:00]** Extraer paths de robots.txt con grep, cut, awk y sed a un wordlist
- **[0:31:20]** url.sh: while read + curl -w '%{http_code}' para filtrar paths interesantes
- **[0:38:16]** /backup indexado con db.sql y users.txt; /hidden con la flag
- **[0:40:20]** /cgi-bin/status con parámetro cmd ejecutando comandos como root

## Transcript

[Raw transcript](../raw/bash-only-for-ethical-hackers-using-the-system-against-itself.md)
