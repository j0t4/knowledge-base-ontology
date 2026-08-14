---
type: "concept"
title: "Reconocimiento con robots.txt"
description: "Los Disallow de robots.txt son un mapa de recursos ocultos para el atacante; se filtran y se comprueban uno a uno con curl."
tags: [robots.txt, reconocimiento, curl, web]
videos: [bash-only-for-ethical-hackers-using-the-system-against-itself]
created: "2026-08-08"
updated: "2026-08-08"
---

# Reconocimiento con robots.txt

Los Disallow de robots.txt son un mapa de recursos ocultos para el atacante; se filtran y se comprueban uno a uno con curl.

## Related

- [Parsear con grep, cut, awk y sed](./parsing-bash.md)
- [curl como herramienta de recon](./curl-bash.md)

## Sources

- [Bash only for ethical hackers: using the system against itself](../sources/bash-only-for-ethical-hackers-using-the-system-against-itself.md) - "[0:25:24] Para un atacante robots.txt es información muy valiosa: las rutas que el administrador no quiere que se indexen son justo las que queremos investigar." · "[0:26:18] Vamos a crear un script en bash que itere por todos estos paths, tire un curl contra ese path y nos devuelva el código de salida; si es interesante, nos lo filtra."
