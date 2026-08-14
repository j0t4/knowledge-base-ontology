---
type: "source"
title: "#! Bash 39 - RBash, shell restrictiva (restricted shell)"
description: "Ejercicio de escape de una shell restringida (rbash): analizar las restricciones (cd, comandos con slashes, PATH inalterable, redirecciones) y encontrar un camino de salida — finalmente vía un editor de texto con escape al shell; rbash no es una frontera de seguridad por sí sola y se combina con chroot y jaulas."
youtube_id: "N_fkhgSdh1A"
url: "https://www.youtube.com/watch?v=N_fkhgSdh1A"
slug: "bash-39-rbash-shell-restrictiva-restricted-shell"
published: "2025-02-24"
duration: "4:13"
recency_rank: 53
raw: "../raw/bash-39-rbash-shell-restrictiva-restricted-shell.md"
tags: [bash, rbash, restricted-shell, seguridad, escape, chroot]
created: "2026-08-08"
updated: "2026-08-08"
---

# #! Bash 39 - RBash, shell restrictiva (restricted shell)

El profesor encierra a Junior en una shell restringida (rbash, r = restricted) y debe escapar por sí mismo. Restricciones que se comprueban: no se puede hacer cd (cambiar de directorio); no se dejan ejecutar comandos que tengan slashes (así no se puede ejecutar nada que no sea un comando integrado de la shell); no se permite ejecutar el comando . (source) con un parámetro con slashes; las variables de entorno PATH, SHELL, HISTFILE y otras no pueden alterarse; no se permite redirigir ni entrada ni salida. Intentos: crear enlaces simbólicos (restringido), history con expansión (restringido), enable (activar/desactivar builtins), exec reemplazando la shell por /bin/bash (restringido), hash o command para añadir /bin/bash a la tabla de hashes, command -b — el profesor indica los builtins restringidos. La solución final: usar un editor de texto (vi) que permite salir al shell con el comando de escape :! — así se escapa. Conclusión: rbash es una característica de bash que limita ciertas funciones de los usuarios, pero por sí sola no constituye un elemento de seguridad suficiente; se suele combinar con chroot y otros tipos de jaulas para usuarios.

## Concepts covered

- [rbash (restricted shell)](../concepts/rbash.md)
- [Escape de una shell restringida](../concepts/escape-rbash.md)
- [chroot y jaulas para usuarios](../concepts/chroot-jaula.md)

## Entities

- [Bash](../entities/tools/bash.md)

## Key moments

- **[0:00:26]** Contexto: shell restringida rbash; hay que escapar
- **[0:00:53]** Restricciones: no cd, no comandos con slashes, no . con parámetro con slash
- **[0:01:44]** PATH, SHELL, HISTFILE no alterables; redirecciones prohibidas
- **[0:02:05]** Intentos fallidos: history, enable, exec, hash, command
- **[0:03:13]** Escape final: editor de texto vi con :! para lanzar una shell
- **[0:03:57]** rbash no es seguridad suficiente por sí sola; se combina con chroot y jaulas

## Transcript

[Raw transcript](../raw/bash-39-rbash-shell-restrictiva-restricted-shell.md)
