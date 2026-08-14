---
type: "concept"
title: "OOM Killer"
description: "El 'sicario' del kernel que mata procesos cuando el sistema se queda sin memoria RAM, mirando su oom_score."
tags: [kernel, memoria]
videos: [i-detonate-a-suspicious-binary-in-a-native-linux-container, what-the-proc-directory-hides-in-linux-and-why-you-should-know]
created: "2026-08-08"
updated: "2026-08-08"
---

# OOM Killer

El 'sicario' del kernel que mata procesos cuando el sistema se queda sin memoria RAM, mirando su oom_score.

## Related

- [Cgroups (control groups)](./cgroups.md)
- [/proc/PID: el expediente de cada proceso](./proc-process-dirs.md)

## Sources

- [I detonate a suspicious binary in a native Linux container](../sources/i-detonate-a-suspicious-binary-in-a-native-linux-container.md) - "[0:08:59] nuestro asesino de procesos, el OM Killer, lo va a matar, va a matar el proceso dentro de esa jaula inmediatamente."
- [What the /proc directory hides in Linux (and why you should know)](../sources/what-the-proc-directory-hides-in-linux-and-why-you-should-know.md) - "[0:10:00] El kernel tiene, digamos, un sicario, un proceso que se encarga de vigilar que ningún proceso se pasa de la raya. Si el sistema se queda sin memoria RAM, el kernel vendrá aquí, mirará este número y si es muy alto, pues se cargará..." · "[0:10:15] OM score ADJ, que es donde nosotros como administradores podremos modificar y podremos añadirle un score distinto, es decir, podríamos incluso bajarle la puntuación para que fuera intocable."
