---
type: "source"
title: "Gitup"
description: "Gitup es un script de bash que encadena git status, git add, git commit y git push en un solo comando, con mensaje de commit opcional y dos modos de autenticación: token por variable de entorno o credenciales interactivas."
youtube_id: "s4kSvX5hNvk"
url: "https://www.youtube.com/watch?v=s4kSvX5hNvk"
slug: "gitup"
published: "2025-11-27"
duration: "3:32"
recency_rank: 31
raw: "../raw/gitup.md"
tags: [git, bash, script, automatizacion, token]
created: "2026-08-08"
updated: "2026-08-08"
---

# Gitup

Script gitup que automatiza la subida al repositorio: encadena los cuatro comandos de git habituales. Usa set -e para abortar si cualquier comando falla. El primer parámetro es el mensaje de commit opcional; si no se pasa, construye uno por defecto con la fecha y hora actuales mediante sustitución de comandos. Muestra git status -s como información, hace git add ., git commit -m y git push. Para el push hay dos rutas: si existe la variable de entorno GIT_TOKEN, construye la URL remota con el token incluido y hace push contra ella (admitiendo que no es la opción más segura pero mejor que hardcodearlo en el script); si no, un git push simple que pedirá credenciales interactivamente. Se añaden mensajes informativos entre pasos, un alias al script para invocarlo como comando desde el directorio del repo, y un export GIT_TOKEN (persistible en .bashrc).

## Concepts covered

- [set -e (abortar en error)](../concepts/set-e.md)
- [Sustitución de comandos](../concepts/sustitucion-comandos.md)
- [Autenticación de git con token en variable de entorno](../concepts/git-token-auth.md)

## Entities

- [Git](../entities/tools/git.md)

## Key moments

- **[0:00:00]** Los cuatro comandos de git en cadena; uso del script: gitup [mensaje]
- **[0:00:28]** set -e para abortar si falla; mensaje por defecto con fecha/hora
- **[0:01:00]** git status -s, git add ., git commit -m y git push
- **[0:01:31]** Dos formas de autenticar: GIT_TOKEN en variable de entorno o credenciales interactivas
- **[0:02:18]** Mensajes informativos, alias y export GIT_TOKEN; prueba completa

## Transcript

[Raw transcript](../raw/gitup.md)
