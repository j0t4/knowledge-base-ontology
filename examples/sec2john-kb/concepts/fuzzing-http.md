---
type: "concept"
title: "Fuzzing de rutas con http_code"
description: "Descubrir rutas ocultas del servidor probando un diccionario de rutas (SecLists) y discriminando por el código HTTP devuelto con curl -w '%{http_code}'."
tags: [fuzzing, seclists, curl, http]
videos: [solo-bash-para-hackers-ticos-lotl2-living-off-the-land]
created: "2026-08-08"
updated: "2026-08-08"
---

# Fuzzing de rutas con http_code

Descubrir rutas ocultas del servidor probando un diccionario de rutas (SecLists) y discriminando por el código HTTP devuelto con curl -w '%{http_code}'.

## Related

- [Fuerza bruta al login con while read](./fuerza-bruta-login.md)

## Sources

- [Solo Bash para hackers éticos - LOTL2 - Living off the land](../sources/solo-bash-para-hackers-ticos-lotl2-living-off-the-land.md) - "[1:37:36] Vamos a fijarnos exclusivamente en la respuesta del servidor, pero en el código de respuesta. Sabéis que cuando hacemos un cur un get a un servidor y nos devuelve algo, pues normalmente obtienes un código de estatus tipo 200 o cuando..." · "[1:43:40] ¿Veis? En la oposición 11,889 del diccionario ha dado positivo con un dep test, ¿vale? Que es ahora vamos a comprobar qué hay ahí."
