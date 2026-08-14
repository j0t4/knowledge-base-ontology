---
type: "source"
title: "#! Bash 29 - Shell Functions"
description: "Las funciones de shell agrupan comandos bajo un nombre y se ejecutan en el contexto de la shell: sintaxis de creación, variables locales con shadowing, listado con declare, y cuándo usar función frente a script."
youtube_id: "_jNocUeBCtU"
url: "https://www.youtube.com/watch?v=_jNocUeBCtU"
slug: "bash-29-shell-functions"
published: "2025-01-30"
duration: "3:38"
recency_rank: 62
raw: "../raw/bash-29-shell-functions.md"
tags: [bash, funciones, shell-functions, local, declare, script-vs-funcion]
created: "2026-08-08"
updated: "2026-08-08"
---

# #! Bash 29 - Shell Functions

Lección sobre shell functions: una agrupación de comandos reunidos bajo un mismo nombre, que se invocan por ese nombre y se ejecutan en lista como un comando regular. Sintaxis: nombre arbitrario seguido de paréntesis (con la palabra reservada function opcional; si se usa, los paréntesis son opcionales), y la lista de comandos normalmente entre llaves, aunque puede ser cualquier comando compuesto (loop, condicional). El nombre no puede solapar con los comandos integrados especiales (break, eval, exec...). Los parámetros se manejan de igual forma que en un script: posicionales ($1, $2...) y valores especiales ($#, $@, $*). Variables locales: se crean con la palabra reservada local, solo con ámbito dentro de la función y sucesivas llamadas a otras; existe el concepto de shadowing: una definición nueva ensombrece a la anterior y desde ese punto predomina. Ver todas las shell functions definidas: declare -F (nombres) o declare -f (definiciones completas). Función vs script: un script puede ser ejecutado por varios usuarios o procesos, se lanza desde un fichero y no necesita estar cargado todo el rato en memoria; una función reside en memoria, se ejecuta exclusivamente en el contexto de una shell, lo que limita su uso a unos pocos, y su frecuencia de uso debería ser más alta.

## Concepts covered

- [Funciones de shell](../concepts/funcion-bash.md)
- [Variables locales y shadowing](../concepts/variable-local.md)
- [Función frente a script](../concepts/funcion-vs-script.md)

## Entities


## Key moments

- **[0:00:13]** Qué es una shell function; sintaxis de creación (nombre() { ... })
- **[0:00:48]** El nombre no puede solapar con comandos integrados especiales (break, eval, exec)
- **[0:01:22]** Parámetros posicionales como en un script ($#, $@, $*)
- **[0:01:51]** Variables locales con local y shadowing entre funciones
- **[0:02:50]** Ver funciones: declare -F (nombres) y declare -f (definiciones)
- **[0:03:04]** Cuándo usar función (memoria, contexto de shell) frente a script (múltiples usuarios, fichero)

## Transcript

[Raw transcript](../raw/bash-29-shell-functions.md)
