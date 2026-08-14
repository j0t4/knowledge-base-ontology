---
type: "source"
title: "HackMyVM - Venus - Level 50"
description: "Nivel 50 de HackMyVM Venus: la contraseña de María se obtiene con find desde la raíz, construcción de un diccionario de 15 caracteres desde las notas de Obsidian con grep, y un bucle de fuerza bruta SSH."
youtube_id: "4bcLyNpL3_s"
url: "https://www.youtube.com/watch?v=4bcLyNpL3_s"
slug: "hackmyvm-venus-level-50"
published: "2026-02-20"
duration: "3:22"
recency_rank: 23
raw: "../raw/hackmyvm-venus-level-50.md"
tags: [hackmyvm, venus, find, grep, diccionario, ssh, fuerza-bruta, ctf]
created: "2026-08-08"
updated: "2026-08-08"
---

# HackMyVM - Venus - Level 50

Último nivel de la máquina Venus: el objetivo es obtener la contraseña del usuario María. Primero se usa find desde / en busca de pistas; se encuentra una estructura de notas de Obsidian. El creador de la máquina avisa que las contraseñas suelen tener 15 caracteres, así que se construye un diccionario recopilando cadenas de 15 caracteres de las notas con grep, volcadas a /tmp/dictionary.txt. Después se monta un bucle de fuerza bruta contra el servicio SSH probando las candidatas, hasta dar con la contraseña de María y acceder a la siguiente etapa de la máquina.

## Concepts covered

- [find desde la raíz para descubrir pistas](../concepts/find-raiz.md)
- [Construir un diccionario con grep](../concepts/grep-diccionario.md)
- [Bucle de fuerza bruta SSH con diccionario propio](../concepts/fuerza-bruta-ssh.md)

## Entities

- [HackMyVM](../entities/organizations/hackmyvm.md)
- [Obsidian](../entities/tools/obsidian.md)

## Key moments

- **[0:00:00]** Objetivo: la password de María; pistas con find desde la raíz
- **[0:00:40]** Aparecen notas de Obsidian; aviso de que las contraseñas tienen 15 caracteres
- **[0:01:00]** Construir diccionario con grep de cadenas de 15 caracteres desde las notas
- **[0:01:50]** Volcar candidatas a /tmp/dictionary.txt y montar el bucle de fuerza bruta SSH
- **[0:02:30]** Se encuentra la contraseña de María y se accede

## Transcript

[Raw transcript](../raw/hackmyvm-venus-level-50.md)
