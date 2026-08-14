---
type: "source"
title: "CmdChallenge #7"
description: "CmdChallenge 7: crear el directorio tmp_files (y el intermedio tmp) con un único comando mkdir -p; las alternativas con && o cd + mkdir van en contra del ejercicio pero funcionan."
youtube_id: "98CZBuTNj0M"
url: "https://www.youtube.com/watch?v=98CZBuTNj0M"
slug: "cmdchallenge-7"
published: "2024-06-16"
duration: "1:36"
recency_rank: 117
raw: "../raw/cmdchallenge-7.md"
tags: [cmdchallenge, mkdir, directorios, p]
created: "2026-08-08"
updated: "2026-08-08"
---

# CmdChallenge #7

Resolución de CmdChallenge 7 (nivel ballena rampante): crear un directorio llamado tmp_files en el directorio actual de trabajo. La pista: el directorio tmp no existe, así que con un único comando hay que crear los dos, tmp y tmp_files. Para crear directorios hay que pensar en mkdir o make dir. mkdir tmp_files directamente da un error porque el directorio tmp no existe; pero con el parámetro -p, que precisamente es lo necesario para este ejercicio, se crea todo el path necesario de directorios padre: mkdir -p tmp_files, y ahí lo tenemos. Segunda opción, que va en contra del ejercicio (no es correcta pero es un one-liner y funciona): mkdir tmp && mkdir tmp/files — dos comandos en uno con el and; la segunda variante es lo mismo pero con cd: mkdir tmp && cd tmp && mkdir files — crear temp, meterse en temp y crear otro directorio files: más largo y más tedioso, pero funciona.

## Concepts covered

- [mkdir -p](../concepts/mkdir-p.md)
- [Alternativas con && y cd](../concepts/mkdir-and.md)

## Entities

- [CmdChallenge](../entities/organizations/cmdchallenge.md)

## Key moments

- **[0:00:20]** mkdir tmp_files da error: el directorio padre tmp no existe
- **[0:00:39]** mkdir -p tmp_files: crea todo el path de directorios padre
- **[0:01:01]** Alternativas con && o cd + mkdir: funcionan pero van en contra del ejercicio

## Transcript

[Raw transcript](../raw/cmdchallenge-7.md)
