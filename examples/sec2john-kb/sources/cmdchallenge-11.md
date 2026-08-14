---
type: "source"
title: "CmdChallenge 11"
description: "CmdChallenge 11: eliminar todos los archivos incluyendo los ocultos y los subdirectorios, con find -exec rm -rf {} \\;, con find -delete, o con rm -rf * y una expansión adicional para los ficheros ocultos."
youtube_id: "tJgLllfb9hA"
url: "https://www.youtube.com/watch?v=tJgLllfb9hA"
slug: "cmdchallenge-11"
published: "2024-09-17"
duration: "2:02"
recency_rank: 112
raw: "../raw/cmdchallenge-11.md"
tags: [cmdchallenge, find, exec, delete, rm, ocultos]
created: "2026-08-08"
updated: "2026-08-08"
---

# CmdChallenge 11

Resolución de CmdChallenge 11 (nivel pez globo): eliminar todos los archivos en este directorio, incluyendo todos los subdirectorios y sus contenidos. El truco: hay archivos y directorios que empiezan con un punto, es decir, están ocultos, y rm -rf * no funcionará. Solución 1 con find: find recupera todos los ficheros de forma recursiva hacia dentro en el directorio del que partimos, incluyendo archivos ocultos y directorios; una vez teniendo los paths, hay que hacer algo con ellos: con -exec, un operando de find que permite ejecutar otro comando para cada uno de los paths obtenidos — rm -rf y el path que find pasa con las llaves, cerrando con contrabarra punto y coma. Solución 2: igual que find tiene -exec, tiene -delete, bien escrito, y esto va a eliminar todo lo que hay aquí. Solución 3: el ejercicio dice que rm -rf no funciona, pero nunca te fíes de lo que pone un ejercicio: rm -rf borra todo menos los ficheros que empiezan por punto; pero rm permite indicarle otra expansión: rm -rf * .[^.]* — con esto se eliminan también los ocultos, no solo los ficheros normales.

## Concepts covered

- [find -exec rm -rf](../concepts/find-exec-rm.md)
- [find -delete](../concepts/find-delete.md)
- [Borrar también los ocultos con rm](../concepts/rm-ocultos.md)

## Entities

- [CmdChallenge](../entities/organizations/cmdchallenge.md)

## Key moments

- **[0:00:20]** rm -rf * no borra los ficheros ocultos (empiezan por punto)
- **[0:00:51]** find -exec rm -rf {} \;: ejecuta rm para cada path de find
- **[0:01:13]** find -delete: elimina todo sin más
- **[0:01:32]** rm -rf * .[^.]*: la expansión extra borra también los ocultos

## Transcript

[Raw transcript](../raw/cmdchallenge-11.md)
