---
type: "source"
title: "Bash Shell: Plantilla para scripts"
description: "Crear un comando nsc (new script) como función persistente en .bashrc que automatiza la creación de scripts de bash: valida el nombre, añade la extensión .sh si falta, genera un heredoc con la plantilla y da permisos de ejecución."
youtube_id: "gJvcPNdA70c"
url: "https://www.youtube.com/watch?v=gJvcPNdA70c"
slug: "bash-shell-plantilla-para-scripts"
published: "2025-10-31"
duration: "3:01"
recency_rank: 33
raw: "../raw/bash-shell-plantilla-para-scripts.md"
tags: [bash, funciones, heredoc, bashrc, automatizacion, plantilla]
created: "2026-08-08"
updated: "2026-08-08"
---

# Bash Shell: Plantilla para scripts

Automatización de la rutina de crear scripts: en lugar de repetir crear archivo, shebang, guardar y chmod +x, se define una función nsc (new script) en .bashrc. La función recibe el nombre como primer parámetro, valida que no esté vacío con un if y test -z (devolviendo return 1 con mensaje de error si lo está), comprueba con globbing (if [[ $name != *.* ]]) si el nombre tiene extensión y si no la añade automáticamente con un aviso (warning: sh appended). Crea el fichero usando un heredoc (cat << EOF ... EOF) con la plantilla que contiene el shebang, y termina dándole permisos de ejecución con chmod +x. Se usa una agrupación de comandos con llaves en lugar de paréntesis para no lanzar una subshell y mantener el contexto. Finalmente se añade la función a .bashrc para que esté disponible en cada sesión.

## Concepts covered

- [Funciones de shell](../concepts/funcion-bash.md)
- [Heredoc (cat << EOF)](../concepts/heredoc.md)
- [Agrupación de comandos con llaves](../concepts/agrupacion-comandos.md)
- [.bashrc](../concepts/bashrc.md)

## Entities


## Key moments

- **[0:00:14]** Función nsc con palabra reservada function; primer parámetro como nombre
- **[0:00:46]** Validación: test -z y agrupación de comandos con llaves para no crear subshell
- **[0:01:20]** Añadir extensión .sh automáticamente con globbing si no la tiene
- **[0:01:41]** Heredoc cat << EOF para generar la plantilla con shebang
- **[0:02:12]** chmod +x y persistir la función en .bashrc

## Transcript

[Raw transcript](../raw/bash-shell-plantilla-para-scripts.md)
