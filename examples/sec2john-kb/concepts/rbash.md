---
type: "concept"
title: "rbash (restricted shell)"
description: "Modalidad restringida de bash que limita funciones (cd, PATH, comandos con slash, redirecciones) para usuarios, pero es vulnerable y se combina con jaulas."
tags: [rbash, restricted-shell, bash, seguridad]
videos: [bash-39-rbash-shell-restrictiva-restricted-shell]
created: "2026-08-08"
updated: "2026-08-08"
---

# rbash (restricted shell)

Modalidad restringida de bash que limita funciones (cd, PATH, comandos con slash, redirecciones) para usuarios, pero es vulnerable y se combina con jaulas.

## Related

- [Escape de una shell restringida](./escape-rbash.md)

## Sources

- [#! Bash 39 - RBash, shell restrictiva (restricted shell)](../sources/bash-39-rbash-shell-restrictiva-restricted-shell.md) - "[0:00:53] Está en el directorio home, no me deja hacer cd, restringido cambiar de directorio, pero puedo ejecutar comandos: pw me deja y ls; pero no deja ejecutar comandos que tienen slashes." · "[0:03:57] Los usuarios que acceden a una shell restrictiva tienen limitadas ciertas funciones; por sí sola no constituye un elemento de seguridad suficiente, pero se suele combinar con chroot y otros tipos de jaulas para usuarios."
