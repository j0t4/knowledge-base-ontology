---
type: "concept"
title: "curl como herramienta de recon"
description: "curl con -w '%{http_code}', -o /dev/null y -s para consultar recursos y filtrar por código de respuesta en scripts."
tags: [curl, reconocimiento, web]
videos: [bash-only-for-ethical-hackers-using-the-system-against-itself]
created: "2026-08-08"
updated: "2026-08-08"
---

# curl como herramienta de recon

curl con -w '%{http_code}', -o /dev/null y -s para consultar recursos y filtrar por código de respuesta en scripts.

## Related

- [Reconocimiento con robots.txt](./robots-txt-recon.md)

## Sources

- [Bash only for ethical hackers: using the system against itself](../sources/bash-only-for-ethical-hackers-using-the-system-against-itself.md) - "[0:33:29] Con el operando -w de curl obtenemos de la respuesta solo el status code, el 200, el 300, lo que pueda dar ese path, y con -o lo desviamos a /dev/null para no ver la respuesta." · "[0:35:41] Si el código es uno de un subconjunto interesante —200, 301 para redirecciones, 400, el típico 500—, con el igual virgulilla en el corchete doble lo comparamos como substring."
