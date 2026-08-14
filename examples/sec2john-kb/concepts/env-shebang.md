---
type: "concept"
title: "/usr/bin/env bash y la portabilidad"
description: "Usar /usr/bin/env bash es más portable que /bin/bash porque env encuentra el intérprete por el PATH."
tags: [bash, shebang, env, portabilidad]
videos: [bash-02-shebang]
created: "2026-08-08"
updated: "2026-08-08"
---

# /usr/bin/env bash y la portabilidad

Usar /usr/bin/env bash es más portable que /bin/bash porque env encuentra el intérprete por el PATH.

## Related

- [El shebang (#!)](./shebang.md)

## Sources

- [#! Bash 02 - Shebang!](../sources/bash-02-shebang.md) - "[0:01:00] Por portabilidad es mejor usar user bin env bash que bin bash: y eso es porque env utiliza el path para encontrar programas; técnicamente puedes lanzar un script sin el shebang, eso sí, pueden pasar cosas malas porque cada shell actúa..."
