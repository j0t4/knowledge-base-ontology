---
type: "source"
title: "07: PWD Command"
description: "El comando pwd imprime el directorio de trabajo actual: -L (lógico) imprime los enlaces simbólicos tal cual y -P (físico) los resuelve; puede haber diferencias entre el builtin de la shell y el programa pwd."
youtube_id: "cLPj487tluA"
url: "https://www.youtube.com/watch?v=cLPj487tluA"
slug: "07-pwd-command"
published: "2024-06-18"
duration: "1:33"
recency_rank: 116
raw: "../raw/07-pwd-command.md"
tags: [pwd, directorio-trabajo, enlaces-simbolicos, builtin]
created: "2026-08-08"
updated: "2026-08-08"
---

# 07: PWD Command

Resumen del comando pwd: imprime el nombre o el path del directorio de trabajo actual. Generalmente tu sistema mantiene la variable PWD con el valor del directorio actual dentro del contexto de trabajo de tu shell, y se actualiza con el uso de comandos como cd, que alteran precisamente el directorio de trabajo. pwd es útil para: (a) saber dónde estamos, y (b) trabajar desde un script. En su forma más sencilla, pwd imprime el path absoluto del directorio en el que actualmente te encuentras, pero existen algunas opciones relacionadas con enlaces simbólicos: -L o lógico — si la variable de entorno PWD contiene enlaces simbólicos, los imprimirá tal cual, es decir, sin resolver el path del enlace simbólico; -P o físico — imprime el path con enlaces simbólicos resueltos, es decir, el path real sin redirector de por medio. Ojo: al igual que otros comandos como echo, puedes estar usando la versión builtin o integrada de la shell en lugar del programa pwd, y ambos pueden diferir en el comportamiento, sobre todo en lo relacionado con la resolución de enlaces simbólicos.

## Concepts covered

- [El comando pwd](../concepts/pwd.md)
- [pwd -L y -P con enlaces simbólicos](../concepts/pwd-enlaces.md)

## Entities

- [pwd](../entities/tools/pwd.md)

## Key moments

- **[0:00:17]** La variable PWD se mantiene con el directorio actual y se actualiza con cd
- **[0:00:33]** -L lógico: enlaces simbólicos tal cual; -P físico: resueltos
- **[0:00:52]** El builtin de la shell y el programa pwd pueden diferir

## Transcript

[Raw transcript](../raw/07-pwd-command.md)
