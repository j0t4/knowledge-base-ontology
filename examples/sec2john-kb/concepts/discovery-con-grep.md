---
type: "concept"
title: "Descubrimiento del objetivo con grep -R"
description: "Buscar la subred escrita en cualquier fichero del sistema con grep -R, excluyendo /sys /proc /dev /run, para encontrar scripts que revelen IP y puerto del objetivo."
tags: [grep, reconocimiento, red]
videos: [solo-bash-para-hackers-ticos-lotl2-living-off-the-land]
created: "2026-08-08"
updated: "2026-08-08"
---

# Descubrimiento del objetivo con grep -R

Buscar la subred escrita en cualquier fichero del sistema con grep -R, excluyendo /sys /proc /dev /run, para encontrar scripts que revelen IP y puerto del objetivo.

## Related

- [Living off the land](./living-off-the-land.md)

## Sources

- [Solo Bash para hackers éticos - LOTL2 - Living off the land](../sources/solo-bash-para-hackers-ticos-lotl2-living-off-the-land.md) - "[0:11:53] Vamos a hacer un Grap - R. Grep es nuestro filtrador y - R es de forma recursiva y vamos a utilizar 192 168.56 que es la subred, así buscando en todo el sistema." · "[0:13:30] Vemos este script que tiene buena pinta. Si hacemos un cut de ese script, pues vemos que ha sido un script escrito, evidentemente, por alguien, un script en bask, en la variable T. Ya tenemos la IP y el puerto."
