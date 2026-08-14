---
type: "concept"
title: "Crawler en bash con cola"
description: "Crawler minimalista: fichero de cola + fichero de URLs únicas; extrae hrefs con grep -oP, procesa con head/sed -i/sort -u y evita duplicados con grep -qx."
tags: [crawler, bash, grep, sed]
videos: [solo-bash-para-hackers-ticos-lotl2-living-off-the-land]
created: "2026-08-08"
updated: "2026-08-08"
---

# Crawler en bash con cola

Crawler minimalista: fichero de cola + fichero de URLs únicas; extrae hrefs con grep -oP, procesa con head/sed -i/sort -u y evita duplicados con grep -qx.

## Related

- [Diccionario de contraseñas desde la web](./diccionario-personalizado.md)
- [Funciones y entorno de bash](./funciones-bash.md)

## Sources

- [Solo Bash para hackers éticos - LOTL2 - Living off the land](../sources/solo-bash-para-hackers-ticos-lotl2-living-off-the-land.md) - "[1:01:45] Realmente este script va a ir procesando un fichero de cola. Al final es una cola, es un fichero y las líneas de ese fichero significan URLs que están a la cola. Y en URLs vamos a almacenar los resultados de URLs que vamos encontrando." · "[1:06:46] Grab aquí nos está actuando - qutet, es decir, no no nos devuelvas salida. Y simplemente compruébame con un X que el link está exactamente en una de las líneas de nuestro fichero de URLs final."
