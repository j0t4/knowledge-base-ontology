---
type: "source"
title: "#! Bash 02 - Shebang!"
description: "El shebang (#!) es la línea especial de la cabecera de un script que indica qué comando del sistema debe interpretarlo: un magic number de dos bytes, normalmente /bin/bash, aunque admite otros lenguajes; /usr/bin/env bash es la opción más portable."
youtube_id: "YJtbQ6mRbAI"
url: "https://www.youtube.com/watch?v=YJtbQ6mRbAI"
slug: "bash-02-shebang"
published: "2024-09-25"
duration: "1:16"
recency_rank: 108
raw: "../raw/bash-02-shebang.md"
tags: [bash, shebang, scripts, portabilidad, env]
created: "2026-08-08"
updated: "2026-08-08"
---

# #! Bash 02 - Shebang!

Lección sobre el shebang en los scripts de bash. Es eso que se escribe lo primero en un script: la almohadilla y la exclamación. Se trata de la línea especial en la cabecera que indica qué comando del sistema debe interpretar el propio script. Viene de sharp y bang: en inglés almohadilla y exclamación. Técnicamente es un magic number: dos bytes al inicio del fichero que ayudan a identificar el tipo del mismo. Va seguido de la ruta al programa deseado, que normalmente es /bin/bash, pero admite otros lenguajes como Python o Perl. Se puede cambiar por la ruta que se quiera: si escribimos /bin/more en lugar de /bin/bash obtenemos un script autopaginable; si indicamos /bin/rm, dará igual lo que escribamos después, porque el script será autodestructivo en cuanto lo ejecutemos: desaparecerá. Técnicamente se puede lanzar un script sin el shebang, pero pueden pasar cosas malas porque cada shell actúa de una manera por defecto. Por portabilidad es mejor usar /usr/bin/env bash que /bin/bash, porque env utiliza el PATH para encontrar programas.

## Concepts covered

- [El shebang (#!)](../concepts/shebang.md)
- [/usr/bin/env bash y la portabilidad](../concepts/env-shebang.md)

## Entities


## Key moments

- **[0:00:12]** El shebang es un magic number de dos bytes que identifica el tipo del fichero
- **[0:00:29]** Admite otros lenguajes y otras rutas: /bin/more da un script autopaginable, /bin/rm autodestructivo
- **[0:00:44]** Sin shebang cada shell actúa de una manera por defecto
- **[0:01:00]** Por portabilidad, /usr/bin/env bash: env usa el PATH para encontrar programas

## Transcript

[Raw transcript](../raw/bash-02-shebang.md)
